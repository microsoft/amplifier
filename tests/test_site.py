import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_site", ROOT / "scripts/build_site.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


def manifest(overrides=None):
    data = {
        "schema_version": 1,
        "website": "https://microsoft.github.io/amplifier/",
        "downloads": [
            {
                "id": "windows-x64",
                "platform": "windows",
                "computer": "Windows 11, Intel or AMD",
                "label": "Intel or AMD",
                "link_text": "Amplifier Setup",
                "url": "https://github.com/microsoft/amplifier-unified/releases/download/v1.2.3/setup-x64.exe",
                "preview": False,
            },
            {
                "id": "windows-arm64",
                "platform": "windows",
                "computer": "Windows 11, ARM64",
                "label": "ARM64",
                "link_text": "Amplifier Setup",
                "url": None,
                "preview": False,
            },
            {
                "id": "mac-arm64",
                "platform": "mac",
                "computer": "Mac, Apple silicon",
                "label": "Apple silicon",
                "link_text": "Amplifier for Mac (.dmg)",
                "url": "https://github.com/microsoft/amplifier-client-macos/releases/download/v0.1.29/app-arm64.dmg",
                "preview": False,
            },
            {
                "id": "mac-x64",
                "platform": "mac",
                "computer": "Mac, Intel",
                "label": "Intel",
                "link_text": "Amplifier for Mac (.dmg)",
                "url": "https://github.com/microsoft/amplifier-client-macos/releases/download/v0.1.29/app-x64.dmg",
                "preview": True,
            },
            {
                "id": "ubuntu-x64",
                "platform": "ubuntu",
                "computer": "Ubuntu, Intel or AMD",
                "label": "Intel or AMD",
                "link_text": "Ubuntu desktop package (.deb)",
                "url": "https://github.com/microsoft/amplifier-unified/releases/download/v1.2.3/app_amd64.deb",
                "preview": False,
            },
            {
                "id": "ubuntu-arm64",
                "platform": "ubuntu",
                "computer": "Ubuntu, ARM64",
                "label": "ARM64",
                "link_text": "Ubuntu desktop package (.deb)",
                "url": "https://github.com/microsoft/amplifier-unified/releases/download/v1.2.3/app_arm64.deb",
                "preview": False,
            },
        ],
        "script": {
            "url": "https://github.com/microsoft/amplifier-unified/releases/download/v1.2.3/install.sh"
        },
    }
    if overrides:
        overrides(data)
    return json.dumps(data).encode("utf-8")


class DownloadTests(unittest.TestCase):
    def test_preserves_preview_and_unavailable_without_channel_substitution(self):
        rows, script = site.parse_manifest(manifest())
        self.assertEqual(len(rows), 6)
        self.assertFalse(next(r for r in rows if r["id"] == "mac-arm64")["preview"])
        self.assertTrue(next(r for r in rows if r["id"] == "mac-x64")["preview"])
        self.assertIsNone(next(r for r in rows if r["id"] == "windows-arm64")["url"])
        rendered = site.cards(rows)
        self.assertIn("Coming later", rendered)
        self.assertNotIn('id="windows-arm64"', rendered)
        self.assertIn("Signed Mac app (.dmg)", rendered)
        self.assertTrue(script.endswith("/v1.2.3/install.sh"))

    def test_merges_universal_mac_rows_when_both_architectures_share_one_dmg(self):
        universal_url = "https://github.com/microsoft/amplifier-client-macos/releases/download/v0.1.30/Amplifier-macOS-thin.dmg"

        def make_universal(data):
            for row in data["downloads"]:
                if row["platform"] == "mac":
                    row["url"] = universal_url

        rows, _ = site.parse_manifest(manifest(make_universal))
        rendered = site.cards(rows)
        self.assertIn('id="mac-universal"', rendered)
        self.assertIn("Apple silicon &amp; Intel", rendered)
        self.assertIn("Intel (preview)", rendered)
        self.assertNotIn('id="mac-arm64"', rendered)
        self.assertNotIn('id="mac-x64"', rendered)
        self.assertEqual(rendered.count(universal_url), 1)

    def test_rejects_mutable_or_external_download(self):
        for bad_url in (
            "https://github.com/microsoft/amplifier-unified/releases/latest/download/setup-x64.exe",
            "https://github.com/microsoft/amplifier-unified/releases/download/main/setup-x64.exe",
            "https://example.com/microsoft/amplifier-unified/releases/download/v1.2.3/setup-x64.exe",
            "https://github.com/microsoft/amplifier-unified/releases/download/v1.2.3/setup-x64.zip",
        ):
            with self.subTest(bad_url=bad_url), self.assertRaises(ValueError):
                site.parse_manifest(manifest(lambda d: d["downloads"][0].update(url=bad_url)))

    def test_missing_or_duplicate_target_fails_closed(self):
        with self.assertRaises(ValueError):
            site.parse_manifest(manifest(lambda d: d["downloads"].pop()))
        with self.assertRaises(ValueError):
            site.parse_manifest(manifest(lambda d: d["downloads"].append(dict(d["downloads"][0]))))
        with self.assertRaises(ValueError):
            site.parse_manifest(manifest(lambda d: d.update(schema_version=2)))

    def test_build_writes_complete_site_from_local_manifest(self):
        with tempfile.TemporaryDirectory() as folder:
            manifest_path = Path(folder) / "downloads.json"
            manifest_path.write_bytes(manifest())
            out = Path(folder) / "site"
            site.build(out, downloads=manifest_path)
            rendered = (out / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("{{", rendered)
            self.assertIn("amplifier-client-macos/releases/download/v0.1.29/app-arm64.dmg", rendered)
            self.assertTrue((out / "downloads-provenance.json").is_file())
            self.assertTrue((out / "assets/amplifier.png").is_file())

    def test_common_document_links_resolve(self):
        import re

        for path in (ROOT / "docs/product").rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" in link or link.startswith("#"):
                    continue
                with self.subTest(document=path, link=link):
                    self.assertTrue((path.parent / link.split("#")[0]).exists())


if __name__ == "__main__":
    unittest.main()
