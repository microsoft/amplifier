# Amplifier download and delivery contract

Approved product direction; implementation is being qualified. Parent: [product vision](../VISION.md). Applies to the consumer
website, installers, native app and installed service.

## Promises

1. **DL1 — Offer a simple front door.** The GitHub Pages site for
   `microsoft/amplifier` leads with a Recommended native download suitable for
   the visitor's platform and an obvious Other downloads choice. Shell/headless
   installation sits below the primary journey and has a direct accessible link.
   The site works without GitHub sign-in or GitHub API access.
2. **DL2 — Be honest about compatibility.** Detection is a convenience. If the
   browser cannot determine the target reliably, offer a universal installer or
   a short explicit choice. The installer verifies actual compatibility before
   changing the device. Unsupported devices retain useful download guidance.
3. **DL3 — Publish one product.** Consumer downloads and branding belong to
   Amplifier. Platform repositories produce signed or clearly identified unsigned
   original artifacts; the main repository publishes the exact selected installers.
   One release owner supplies the catalog and any generated website projection.
   Never replace published artifact bytes or rely on GitHub's latest marker.
   The finished consumer experience uses Amplifier, with no Unified product
   branding, including installed OS entries and command-line help. The approved
   one-time branding transition may require reinstalling owned software and normal
   OS consent for changed registrations or certificates. It preserves chats,
   settings, retained work and channel choice; it is not a data reset. A clean
   transition is preferable to permanent dual-brand runtime paths.
4. **DL4 — Separate promotion from rebuilding.** Experimental, Preview and
   Recommended select released components. Promotion changes catalog selection;
   unchanged installers need no rebuild. Recommended is the consumer default;
   missing availability never silently selects another channel. Setup resolves
   the selected channel into one plan per operation. Repair preserves the existing
   channel. Each layer retains one update owner, with one understandable experience;
   remote computers retain their own preferences.
   Reuse compatible unchanged pieces for focused releases. One visible update
   does not require a monolithic build or multiple owners of the same files.
5. **DL5 — Finish with a usable application.** Native installation creates the
   ordinary application entry and continues into the app or retained work. It
   guides default local computer/browser configuration and required OS consent
   in that same journey; denied optional access leaves a usable, honestly limited
   result. OS pinning or trust consent uses supported user interactions. Existing
   installs keep their identity, data and channel except for the explicit identity
   transition in DL3. Product-controlled defaults
   advance the requested safe task, without a second vague Stop question or
   another generic installation wizard. Shell/headless uses the same lifecycle
   without installing a display or exposing remote control by default.
   Included capabilities follow the [capability contract](capabilities.v1.md):
   select and provision their supported software through this installation,
   rather than requiring a separate tool-shopping or package-installation step.
6. **DL6 — Preserve and recover.** Ordinary install-over and repair preserve chats, identity,
   access and preferences. Recovery is reachable from an update failure and
   independently of the broken app. Verify downloads before execution. Keep required
   downloads prominent and build evidence outside the ordinary consumer asset list.

## How to recognize a failure

Test a detected desktop, an ambiguous browser and an unsupported device, including
without JavaScript. Install, launch, promote unchanged installers, update and repair.
Wrong downloads, compulsory GitHub login, duplicated update owners, lost chats or
an installation with no obvious way to open it violate this agreement.
