#!/usr/bin/env python3
"""Build the static front door from one pinned, publisher-owned install guide."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "Windows 11, Intel or AMD": ("windows-x64", "windows", "Intel or AMD", ".exe"),
    "Windows 11, ARM64": ("windows-arm64", "windows", "ARM64", ".exe"),
    "Mac, Apple silicon": ("mac-arm64", "mac", "Apple silicon", ".pkg"),
    "Mac, Intel": ("mac-x64", "mac", "Intel", ".pkg"),
    "Ubuntu, Intel or AMD": ("ubuntu-x64", "ubuntu", "Intel or AMD", ".deb"),
    "Ubuntu, ARM64": ("ubuntu-arm64", "ubuntu", "ARM64", ".deb"),
}
LINK = re.compile(r"\[([^\]]+)\]\((https://[^\s)]+)\)")


def release_url(url, suffix):
    parsed = urlsplit(url)
    if (parsed.scheme != "https" or parsed.netloc != "github.com"
            or parsed.query or parsed.fragment
            or not re.fullmatch(r"/microsoft/amplifier(?:-unified)?/releases/download/v[0-9]+\.[0-9]+\.[0-9]+/[A-Za-z0-9_.-]+", parsed.path)
            or not parsed.path.endswith(suffix)):
        raise ValueError("The guide must name an immutable Amplifier release download.")
    return url


def parse_guide(body):
    """Read only the maintained Downloads table; changed format needs review."""
    text = body.decode("utf-8")
    section = text.split("## Downloads\n", 1)[1].split("### ", 1)[0]
    rows = {}
    for line in section.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 2 or cells[0] not in TARGETS:
            continue
        name, value = cells
        if name in rows:
            raise ValueError("Repeated download target")
        key, platform, label, extension = TARGETS[name]
        matches = LINK.findall(value)
        if not matches and value != "Not available yet.":
            raise ValueError("Unrecognized download availability")
        if len(matches) > 1:
            raise ValueError("Ambiguous download target")
        if matches and LINK.sub("", value).strip() not in {"", "— preview."}:
            raise ValueError("Unrecognized download qualification")
        rows[name] = dict(id=key, platform=platform, label=label,
                          url=release_url(matches[0][1], extension) if matches else None,
                          preview="preview" in value.lower() or (
                              platform in {"mac", "windows"}
                              and "The Mac and Windows installers are previews." in section))
    if set(rows) != set(TARGETS):
        raise ValueError("The download table no longer matches the known targets.")
    scripts = [url for label, url in LINK.findall(text) if label == "download install.sh"]
    if len(scripts) != 1:
        raise ValueError("The guide must name one script installer.")
    return list(rows.values()), release_url(scripts[0], ".sh")


def verified_guide(source, local=None):
    if (source.get("repository") != "microsoft/amplifier-unified"
            or source.get("path") != "docs/INSTALL.md"
            or not re.fullmatch(r"[0-9a-f]{40}", source.get("revision", ""))
            or not re.fullmatch(r"[0-9a-f]{64}", source.get("sha256", ""))):
        raise ValueError("Invalid install-guide source selection")
    url = f"https://raw.githubusercontent.com/{source['repository']}/{source['revision']}/{source['path']}"
    if local:
        body = Path(local).read_bytes()
    else:
        with urlopen(url, timeout=30) as response:
            body = response.read(1024 * 1024 + 1)
    if len(body) > 1024 * 1024 or hashlib.sha256(body).hexdigest() != source["sha256"]:
        raise ValueError("The install guide differs from its selected digest.")
    return body


def cards(rows):
    out = []
    titles = {"mac": "Mac", "windows": "Windows 11", "ubuntu": "Ubuntu"}
    for platform in ("mac", "windows", "ubuntu"):
        out.append(f'<article class="download-card"><h3>{titles[platform]}</h3>')
        for row in (r for r in rows if r["platform"] == platform):
            label = html.escape(row["label"])
            if row["url"]:
                preview = ' <span class="tag">Preview</span>' if row["preview"] else ""
                out.append(f'<a id="{row["id"]}" class="download-link" href="{html.escape(row["url"], quote=True)}" '
                           f'data-platform="{platform}" data-preview="{str(row["preview"]).lower()}">'
                           f'<span>{label}{preview}</span><span aria-hidden="true">↓</span></a>')
            else:
                out.append(f'<p class="unavailable">{label}<span>Coming later</span></p>')
        description = {"mac": "Signed Apple installer (.pkg).",
                       "windows": "Setup for Windows 11. No WSL required.",
                       "ubuntu": "Ubuntu packages (.deb). Use inside Ubuntu for WSL 2."}[platform]
        out.append(f'<p class="card-note">{description}</p></article>')
    return "\n".join(out)


def build(output, guide=None):
    source = json.loads((ROOT / "site/downloads.source.json").read_text())
    rows, script = parse_guide(verified_guide(source, guide))
    output.mkdir(parents=True, exist_ok=True)
    template = (ROOT / "site/index.html").read_text()
    page = template.replace("{{DOWNLOAD_CARDS}}", cards(rows)).replace("{{SCRIPT_URL}}", html.escape(script, quote=True))
    if "{{" in page:
        raise ValueError("Unfilled page template")
    (output / "index.html").write_text(page)
    for name in ("styles.css", "app.js"):
        shutil.copyfile(ROOT / "site" / name, output / name)
    assets = output / "assets"
    assets.mkdir(exist_ok=True)
    for source_path, name in (
        ("icons/amplifier-icon-512.png", "amplifier.png"),
        ("favicons/favicon-32.png", "favicon.png"),
        ("favicons/apple-touch-icon.png", "apple-touch-icon.png"),
    ):
        shutil.copyfile(ROOT / "assets/branding" / source_path, assets / name)
    (output / ".nojekyll").touch()
    (output / "downloads-provenance.json").write_text(json.dumps(source, indent=2) + "\n")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/site")
    parser.add_argument("--guide", type=Path, help="Use exact selected guide bytes already on disk")
    args = parser.parse_args()
    build(args.output, args.guide)
    print(f"Built consumer site: {args.output}")
