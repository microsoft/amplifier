# Consumer download page

This is the GitHub Pages front door for Amplifier. It uses static HTML, CSS and a
small optional download suggestion. There is no package manager or site service.
The source logo remains in `assets/branding`.

## Build and check

```sh
python3 -m unittest discover -s tests -p test_site.py
node --test tests/site-detection.test.cjs
python3 scripts/build_site.py
python3 -m http.server --directory dist/site 8080
```

The builder reads the exact public guide selected in `downloads.source.json`,
checks its digest and generates all links into the HTML. `--guide PATH` reuses an
already downloaded identical guide. Downloads remain usable without JavaScript;
the browser only suggests a target when it can do so without guessing. Windows
ARM, unknown Linux distributions and mobile browsers retain manual choices.

## One download owner

The service release owner currently publishes installer facts in
[`docs/INSTALL.md`](https://github.com/microsoft/amplifier-unified/blob/main/docs/INSTALL.md).
After its qualified publication, update the source revision and digest here in
one change, inspect generated links/status, and run the checks above. Do not edit
versions into HTML or maintain a second download table. The pinned selection keeps
an unreviewed guide edit from silently changing the website. A changed guide format
fails the build; the last successful site remains available.

This is a transitional projection of the existing owner, not a second channel
catalog. The current channel v1 has no native installer references. Replace the
guide input with the publisher's compatible installer metadata when it is
available; do not add unrecognized fields to live v1. Do not infer availability
from a highest version, GitHub's latest marker, or a tag alone.

Current bootstrap links still point to Unified releases and open the browser
workspace. The page says that explicitly. Integrated native apps and main-repo
installer publication require their own release proof before changing that copy.
Recommended remains the intended consumer default, but an installer preview is
never advertised as a qualified native Recommended experience.

## Publish

`consumer-site.yml` validates PRs and builds the page from accepted main. Deployment
requires this repository's Pages source to be **GitHub Actions** and its normal
environment permissions. Its public address is `https://microsoft.github.io/amplifier/`.
Do not promote that address until deployment and public entry are verified.

Before publishing, check desktop and narrow layouts, keyboard focus, visible
download labels, script/headless entry, JavaScript-off links, platform ambiguity,
and the actual selected public assets. Keep implementation qualification separate
from browser/site checks. No new platform build is required for a website-only edit.
