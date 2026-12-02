import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_site", ROOT / "scripts/build_site.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


def guide():
    lines = ["# Install\n\n## Downloads", "| Computer | Download |", "| --- | --- |"]
    for name, (_, _, _, extension) in site.TARGETS.items():
        value = "Not available yet." if name == "Windows 11, ARM64" else (
            f"[Setup](https://github.com/microsoft/amplifier-unified/releases/download/v1.2.3/setup{extension})")
        lines.append(f"| {name} | {value} |")
    lines += ["The Mac and Windows installers are previews.", "### Windows", "Open it.",
              "[download install.sh](https://github.com/microsoft/amplifier-unified/releases/download/v1.2.3/install.sh)"]
    return "\n".join(lines).encode()


class DownloadTests(unittest.TestCase):
    def test_preserves_preview_and_unavailable_without_channel_substitution(self):
        rows, script = site.parse_guide(guide())
        self.assertEqual(len(rows), 6)
        self.assertTrue(next(r for r in rows if r["id"] == "mac-arm64")["preview"])
        self.assertFalse(next(r for r in rows if r["id"] == "ubuntu-x64")["preview"])
        self.assertIsNone(next(r for r in rows if r["id"] == "windows-arm64")["url"])
        rendered = site.cards(rows)
        self.assertIn("Coming later", rendered)
        self.assertNotIn('id="windows-arm64"', rendered)
        self.assertTrue(script.endswith("/v1.2.3/install.sh"))

    def test_rejects_mutable_or_external_download(self):
        for replacement in (b"/releases/latest/download/", b"/releases/download/main/"):
            with self.subTest(replacement=replacement), self.assertRaises(ValueError):
                site.parse_guide(guide().replace(b"/releases/download/v1.2.3/", replacement))
        with self.assertRaises(ValueError):
            site.parse_guide(guide().replace(b"https://github.com/", b"https://example.com/"))

    def test_changed_qualification_or_missing_rows_fails_closed(self):
        for body in (guide().replace(b"Not available yet.", b"Use x64 emulation."),
                     guide().replace(b"Mac, Intel", b"Mac, all"),
                     guide().replace(b"setup.pkg)", "setup.pkg) — untested.".encode())):
            with self.subTest(body=body), self.assertRaises(ValueError):
                site.parse_guide(body)

    def test_duplicate_target_is_not_silently_selected(self):
        body = guide().replace(b"### Windows", b"| Windows 11, ARM64 | Not available yet. |\n### Windows")
        with self.assertRaises(ValueError):
            site.parse_guide(body)

    def test_source_digest_protects_local_reuse(self):
        body = guide()
        source = dict(repository="microsoft/amplifier-unified", revision="a" * 40,
                      path="docs/INSTALL.md", sha256=hashlib.sha256(body).hexdigest())
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "guide.md"
            path.write_bytes(body)
            self.assertEqual(site.verified_guide(source, path), body)
            path.write_bytes(body + b"changed")
            with self.assertRaises(ValueError):
                site.verified_guide(source, path)

    def test_common_document_links_resolve(self):
        import re
        for path in (ROOT / "docs/product").rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" in link or link.startswith("#"):
                    continue
                with self.subTest(document=path, link=link):
                    self.assertTrue((path.parent / link.split("#")[0]).exists())


if __name__ == "__main__":
    unittest.main()
