# Integrated experience: proposal comparison

December 10, 2026. Shareable working synthesis of
**Amplifier native and headless experience: findings and proposal** (December 9)
and our [integrated experience design](integrated-experience.md).
These are proposed product arrangements and source findings, not delivered features.

## Shared direction

We agree on one Amplifier product, two installation modes, one Settings experience
and coherent maintenance of the named installation. Native menus, the browser and
the shell should expose the same intents and outcomes. Reach computer access and
Sandbox environments should be included capabilities that users and agents can
use without assembling a second product.

Brian's December 10 clarification is explicit: **Updates belongs inside Settings.
There is no separate Updates sidebar section.** Check for Updates in a native menu
and an actionable update notice open Settings → Updates & repair. The revised
[interactive sketch](integrated-experience-sketch.html) follows this arrangement
and keeps Settings in the persistent header.

## Useful additions incorporated into the working design

| Idea from the parallel proposal | Treatment in the revised design |
| --- | --- |
| Complete Settings destinations and discoverability | Every shared group has a declared navigation destination. Settings stays reachable with the sidebar closed. Native-only preferences open from the appropriate group, with local recovery usable offline. |
| Headless maintenance parity | Make this an explicit delivery slice. Extend the existing CLI for installation status, check/update and channel selection, with structured results for native callers and scripts. The inspected CLI already has `service status --json`; ordinary update/channel commands remain missing. |
| Real service state and complete menus | Show observed local service state, and provide Start/Stop/Restart on all native platforms. Keep essential controls reachable without a tray. Add ordinary Help/Repair access when the service is down. Preserve platform menu and keyboard conventions. |
| About and consistent language | Use Amplifier as the visible product name. About summarizes the named installation and places component versions in Details. Label local preferences On this Mac, host settings On Work server, and browser preferences This browser. Bootstrap filenames do not represent the installed release. |
| Recipe-backed installed-parts reporting | Extend the existing release recipe/reader through its supported transition and combine that selection with observed installed state. One Update intent coordinates the existing replacement owners; it does not require a new inventory database or replacement engine. |
| Clear account and connection actions | Sign out ends the displayed account's session and preserves work. Disconnect, Forget, revoke computer access and Stop retain their existing different meanings. Avoid substituting a global all-device sign-out command. |

## Choices we retain

| Our choice | Why it matters |
| --- | --- |
| Six functional Settings groups with explicit scope labels | A mandatory seventh This app group can recreate a separate settings product. Native panes remain a practical route where needed, rather than the permanent organizing principle. |
| Shared maintenance meanings over existing owners | Offline launcher/installer repair must work when the service cannot start. A running service cannot be the compulsory gateway for every native or package-manager operation. The presentation can be unified while each part keeps its replacement authority. |
| Distinct host, controlled computer and environment | The Amplifier being viewed, a Reach target and the location of a sandbox can be three different places. A common picker must not silently move a chat, change a tool target or relocate retained work. |
| Preinstalled software and integrated readiness | Include selected Reach/Sandbox software and agent integration. The normal setup journey handles supported engines, eligible media and OS consent. End supported setup usable; avoid making separate manual tool configuration the default. |
| Owned versus independently installed Reach | Amplifier-owned integration should avoid duplicate dashboards/trays through supported interfaces. An independently installed helper retains its identity, grants and preferences. Blanket removal of its tray, autostart or remote listener would affect work outside Amplifier. |
| A Sandbox adapter before any backend unification | Existing Docker/Incus test environments and interactive Sandbox computers have different lifecycle and persistence semantics. They can share understandable navigation and resource admission without first merging their mechanisms. Backend consolidation is not a prerequisite for delivery. |
| Current outcomes, minimal interruptions | Old attempts belong in diagnostics. One maintenance action updates only applicable parts, preserves work and reports partial outcomes honestly. It does not promise atomic rollback of every independently maintained component. |

## Questions to resolve during implementation

1. **Reach signing and packaging identity.** Consistent visible branding is useful.
   Changing the OS signing identity is a separate migration decision because it
   can invalidate existing grants. Confirm the designated requirements and a
   supported transition before selecting a new identity.
2. **Ubuntu app ownership.** Per-user native delivery could reduce update friction,
   but the current package owner cannot be silently bypassed. Compare the actual
   update journey and migration cost before choosing it; Settings consolidation
   and CLI parity can proceed independently.
3. **Sandbox platform/media delivery.** Select actual supported engines and lawful
   image sources per platform. The tool's current inability to install an engine
   does not prevent Amplifier's setup owner from arranging a supported prerequisite.
   A private captured baseline is not a redistribution artifact; the documents
   establish no blanket prohibition on every guest image.
4. **Tray scope.** Prefer short operational controls and optional quick capture.
   Chat browsing and saved-message management belong in the workspace or Tempo.
   Keep proven useful entry paths until their replacement is usable and accessible.

## Source findings that need precise wording

The compared investigations share the December 9 source snapshots: Unified
`5b4b5258`, web `f6b4456`, Reach `1613c25` and Sandbox `de76e9d`. This comparison
does not refresh live installations or qualify current binaries.

- The Smart Tool manifest is inert selection metadata, not an executable host
  integration protocol. It can declare prerequisites and link installation
  guidance; the public library/CLI owns invocation, setup and permissions.
  Reuse those interfaces rather than introduce a generic built-in framework.
- Ready / Needs setup / Unavailable are useful summaries. Keep capability-specific
  facts underneath: browser access may work while desktop consent is missing.
- Current unsupported platform paths are qualification limits, not permanent
  impossibilities. Guest-image licensing and distribution require an image-specific
  decision, not a universal assumption.
- Claims about every packaged update restarting twice, equal channel behavior or
  the effective Mac updater need verification of the actual selected path. They
  should not determine a new architecture solely from a source inventory.

The [full revised design](integrated-experience.md) is the working proposal to
exchange. The [implementation sequence](../implementation.md) names authoring owners
and complete user outcomes. This comparison changes design documents and the
illustrative sketch only; it does not select packages, change permissions or
deliver the runtime integration.
