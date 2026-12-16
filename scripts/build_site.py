#!/usr/bin/env python3
"""Build the static front door from the canonical Amplifier downloads manifest."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE_URL = (
    "https://raw.githubusercontent.com/microsoft/amplifier-unified/main/docs/downloads.json"
)
EXPECTED_TARGETS = {
    "windows-x64": ("windows", ".exe"),
    "windows-arm64": ("windows", ".exe"),
    "mac-arm64": ("mac", ".dmg"),
    "mac-x64": ("mac", ".dmg"),
    "ubuntu-x64": ("ubuntu", ".deb"),
    "ubuntu-arm64": ("ubuntu", ".deb"),
}
ALLOWED_REPOS = (
    r"microsoft/amplifier(?:-unified|-client-macos|-client-windows|-client-linux)?"
)
RELEASE_PATH_RE = re.compile(
    rf"^/{ALLOWED_REPOS}/releases/download/v[0-9]+\.[0-9]+\.[0-9]+/[A-Za-z0-9_.-]+$"
)


def release_url(url, suffix):
    parsed = urlsplit(url)
    if (
        parsed.scheme != "https"
        or parsed.netloc != "github.com"
        or parsed.query
        or parsed.fragment
        or not RELEASE_PATH_RE.fullmatch(parsed.path)
        or not parsed.path.endswith(suffix)
    ):
        raise ValueError(f"Expected an immutable Amplifier release download ending in {suffix}: {url}")
    return url


def _parse_entry(item, seen):
    target_id = item.get("id")
    if target_id not in EXPECTED_TARGETS:
        raise ValueError(f"Unrecognized download target: {target_id}")
    if target_id in seen:
        raise ValueError(f"Repeated download target: {target_id}")
    seen.add(target_id)
    expected_platform, extension = EXPECTED_TARGETS[target_id]
    if item.get("platform") != expected_platform:
        raise ValueError(f"Mismatched platform for {target_id}")
    label = item.get("label")
    if not isinstance(label, str) or not label.strip():
        raise ValueError(f"Missing label for {target_id}")
    preview = item.get("preview")
    if not isinstance(preview, bool):
        raise ValueError(f"preview must be a boolean for {target_id}")
    url = item.get("url")
    if url is not None:
        if not isinstance(url, str):
            raise ValueError(f"Invalid URL for {target_id}")
        url = release_url(url, extension)
    return dict(id=target_id, platform=expected_platform, label=label.strip(), url=url, preview=preview)


def parse_manifest(body):
    """Validate and normalize the canonical downloads.json payload; fail closed on drift."""
    data = json.loads(body.decode("utf-8"))
    if data.get("schema_version") != 1:
        raise ValueError("Unsupported downloads manifest schema_version.")
    raw_rows = data.get("downloads")
    if not isinstance(raw_rows, list):
        raise ValueError("Downloads manifest must contain a downloads list.")
    seen = set()
    rows = [_parse_entry(item, seen) for item in raw_rows]
    if seen != set(EXPECTED_TARGETS):
        raise ValueError("The downloads manifest no longer matches the known targets.")
    script_url = (data.get("script") or {}).get("url")
    if not isinstance(script_url, str):
        raise ValueError("The downloads manifest must name one script installer.")
    return rows, release_url(script_url, ".sh")


def fetch_manifest(source_url=DEFAULT_SOURCE_URL, local=None):
    if local:
        body = Path(local).read_bytes()
    else:
        req = Request(source_url, headers={"User-Agent": "amplifier-site-builder"})
        with urlopen(req, timeout=30) as response:
            body = response.read(1024 * 1024 + 1)
    if len(body) > 1024 * 1024:
        raise ValueError("Downloads manifest exceeds maximum allowed size.")
    return body


def check_urls(rows, script):
    urls = [row["url"] for row in rows if row["url"]] + [script]
    for url in urls:
        req = Request(url, method="HEAD", headers={"User-Agent": "amplifier-site-builder"})
        with urlopen(req, timeout=30) as response:
            if response.status >= 400:
                raise RuntimeError(f"Download check failed with HTTP {response.status}: {url}")


def cards(rows):
    out = []
    titles = {"mac": "Mac", "windows": "Windows 11", "ubuntu": "Ubuntu"}
    descriptions = {
        "mac": "Signed Mac app (.dmg). Requires macOS 26 or later.",
        "windows": "Installer for Windows 11. No WSL required.",
        "ubuntu": "Desktop package (.deb). For WSL 2, use the shell installer below.",
    }
    for platform in ("mac", "windows", "ubuntu"):
        platform_rows = [r for r in rows if r["platform"] == platform]
        note = descriptions[platform]
        out.append(f'<article class="download-card"><h3>{titles[platform]}</h3>')
        if (
            platform == "mac"
            and len(platform_rows) == 2
            and platform_rows[0]["url"]
            and platform_rows[0]["url"] == platform_rows[1]["url"]
        ):
            universal_url = platform_rows[0]["url"]
            all_preview = all(r["preview"] for r in platform_rows)
            intel_preview = any(r["id"] == "mac-x64" and r["preview"] for r in platform_rows) and not all_preview
            preview = ' <span class="tag">Preview</span>' if all_preview else ""
            out.append(
                f'<a id="mac-universal" class="download-link" href="{html.escape(universal_url, quote=True)}" '
                f'data-platform="mac" data-preview="{str(all_preview).lower()}" data-universal="true">'
                f'<span>Apple silicon &amp; Intel{preview}</span><span aria-hidden="true">↓</span></a>'
            )
            note = (
                "Universal Mac app (.dmg) for Apple silicon &amp; Intel (preview). Requires macOS 26 or later."
                if intel_preview
                else "Universal Mac app (.dmg) for Apple silicon &amp; Intel. Requires macOS 26 or later."
            )
        else:
            for row in platform_rows:
                label = html.escape(row["label"])
                if row["url"]:
                    preview = ' <span class="tag">Preview</span>' if row["preview"] else ""
                    out.append(
                        f'<a id="{row["id"]}" class="download-link" href="{html.escape(row["url"], quote=True)}" '
                        f'data-platform="{platform}" data-preview="{str(row["preview"]).lower()}">'
                        f'<span>{label}{preview}</span><span aria-hidden="true">↓</span></a>'
                    )
                else:
                    out.append(f'<p class="unavailable">{label}<span>Coming later</span></p>')
        out.append(f'<p class="card-note">{note}</p></article>')
    return "\n".join(out)


def build(output, downloads=None, source_url=DEFAULT_SOURCE_URL, verify_urls=False):
    body = fetch_manifest(source_url=source_url, local=downloads)
    rows, script = parse_manifest(body)
    if verify_urls:
        check_urls(rows, script)
    output.mkdir(parents=True, exist_ok=True)
    template = (ROOT / "site/index.html").read_text(encoding="utf-8")
    page = template.replace("{{DOWNLOAD_CARDS}}", cards(rows)).replace(
        "{{SCRIPT_URL}}", html.escape(script, quote=True)
    )
    if "{{" in page:
        raise ValueError("Unfilled page template")
    (output / "index.html").write_text(page, encoding="utf-8")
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
    provenance = {
        "source": str(downloads) if downloads else source_url,
        "sha256": hashlib.sha256(body).hexdigest(),
    }
    (output / "downloads-provenance.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
    )
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/site")
    parser.add_argument("--downloads", type=Path, help="Local downloads.json file")
    parser.add_argument("--source-url", default=DEFAULT_SOURCE_URL, help="Remote downloads.json URL")
    parser.add_argument("--check-urls", action="store_true", help="Verify each download URL returns HTTP 200")
    args = parser.parse_args()
    build(args.output, downloads=args.downloads, source_url=args.source_url, verify_urls=args.check_urls)
    print(f"Built consumer site: {args.output}")
