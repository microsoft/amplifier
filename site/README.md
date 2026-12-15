# Consumer download page

This is the GitHub Pages front door for Amplifier (`https://microsoft.github.io/amplifier/`).
It is static HTML, CSS, and a tiny optional browser-detection script—no package
manager, framework, or GitHub API calls. Logo assets live in `assets/branding`.

## One source of truth for downloads

Download links come from [`docs/downloads.json`](https://github.com/microsoft/amplifier-unified/blob/main/docs/downloads.json)
in `microsoft/amplifier-unified`. Do not hardcode release URLs or versions into
HTML here.

- `scripts/build_site.py` fetches that JSON manifest, validates every URL is an
  immutable official GitHub release download matching its expected extension,
  and generates `dist/site/index.html`.
- Any invalid URL, missing platform, or broken HTTP check (`--check-urls`) fails
  the build so the previous working site remains published.
- All download buttons remain usable without JavaScript. Browser detection only
  suggests a specific installer when both platform and architecture are known.

## Build and check locally

```sh
python3 -m unittest discover -s tests -p test_site.py
node --test tests/site-detection.test.cjs
python3 scripts/build_site.py --check-urls
python3 -m http.server --directory dist/site 8080
```

To test against a local checkout of `amplifier-unified`, pass
`--downloads /path/to/amplifier-unified/docs/downloads.json`.

## Publish

`.github/workflows/consumer-site.yml` validates PRs and deploys from `main` to
GitHub Pages. It runs automatically on pushes to `main`, on a 6-hour schedule
(so updates to `docs/downloads.json` publish without a second PR), and on demand
via:

```sh
gh workflow run consumer-site.yml --repo microsoft/amplifier --ref main
```
