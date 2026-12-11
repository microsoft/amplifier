# Integrated experience: proposal comparison

December 10, 2026. Shareable synthesis of the second pass of **Amplifier native
and headless experience: findings and proposal** and our
[integrated experience design](integrated-experience.md). These are proposed
product arrangements and source findings, not delivered features.

## Shared direction

The proposals now agree on one Amplifier product, two installation modes, six
Settings groups and maintenance per named installation. Updates belongs inside
Settings, with no separate sidebar section. Native menus, the browser and shell
expose the same intents through existing owners. Reach and Sandbox are included
capabilities, not products the person must assemble.

Their second pass adopts scope labels within the six groups, service-independent
native preferences/recovery, the distinction between viewed host, controlled
computer and environment, maintenance per installation, borrowed versus owned
Reach, and a Sandbox adapter before any backend merge. Those are settled direction,
not remaining disagreements.

## Adopt from the second pass

| Addition | Treatment |
| --- | --- |
| Explicit naming work | Remove Unified product branding in the first navigation/removal delivery. Brian accepts one reinstall where it avoids permanent compatibility paths; preserve work and use the existing installer transition. |
| Per-platform starting points | The [implementation sequence](../implementation.md#starting-point-by-platform) now identifies actual updater, menus, Settings, service controls and repair gaps. Reuse the transports already present. |
| Existing Settings allowlist | Extend `settingsEntry` using existing built-in page IDs. Native menus use the connected workspace's ordinary links. This removes our earlier proposed native-message extension. |
| Concrete menu order and movement | Adopt the movement table, then shorten the tray further: state, Open, optional quick capture, applicable service controls, Settings, Quit. Computer switching stays in the workspace menu; Check for Updates can remain an app-menu shortcut into Settings. |
| Working command names | Extend `service status --json`; add `update --check`, `update` and `channel [name]` as thin adapters to existing actions. No extra top-level status implementation, host or update controller. |

## Simplify further

**Navigation needs no new authority.** The web entry already reads
`?settings=reset|repair|computers`, waits for the connected identity and uses
ordinary `view.update`. Widen the existing page selection. No extra host ID,
scope token, router or native wire version is necessary. Startup links alone do
not navigate an already mounted window: reuse existing navigation and draft
handling rather than reload away an editor. Native-only preference operations and
offline recovery stay local. The December 11 refinement replaces the separate
native forms with the same shared Settings components, bundled for local use and
calling explicit native operations. It removes the accessory interface rather
than adding another preferences store or general command bridge.

**Naming is not all copy-only.** At Unified `5b4b5258`, the cited Setup prose is
ordinary text, but the Start-menu folder/shortcut and Apps-list name are compared
against installation receipts. The C# Setup reader independently recognizes the
shortcut filename. `windows_tls` uses the cited name in the CA identity, which
`windows_trust` recognizes. Brian has now explicitly accepted a one-time reinstall,
so this is implementation scope, not a reason to retain Unified branding. Change
those owned entries and readers together when needed, preserving data and using
normal OS approval. Prefer one clean installer transition over permanent dual-name
runtime paths. Question redundant display-name identity coupling while doing it.

**One maintenance experience is not a new maintenance system.** Status observes;
check checks; update runs the existing update action. Native, web and CLI must not
each reimplement admission or invent a separate state store. The headless chat
command can create a temporary host when none answers; that fallback is wrong for
maintenance. Local Start/Repair already supplies the unavailable-host route.
Recipe-derived parts and observed installation state provide the inventory; no
second editable bill of materials is needed. Partial outcomes remain honest.

**Use smaller defaults.** Name a shared scope once at the group heading; label
exceptions rather than every row. Recommended is the ordinary channel; channel
selection and component versions belong in Details. No first-run channel question
or target selector beside every setting. Offer Start when stopped, Stop/Restart
when running. Keep native PWA-installation advice out of the embedded workspace.

**Remove historical constraints at their source.** An old failed attempt,
weeks-old chat or enabled background preference is not evidence of executing work.
Only a current dependency on the resource being changed justifies waiting. An
unavailable optional tool does not hold an unrelated update. Diagnostics retain
history without making users clear past warnings. Consolidate repeated checks at
the authoritative operation; delete superseded code, tests and guidance together.
Actual active work, installation identity and OS consent still matter.

**Four complete deliveries replace the six/seven-step plans.** Combine navigation,
Amplifier naming and deletion of duplicates; then maintenance/CLI parity; then Reach;
then Sandbox, with desktop support delivered per supported path. These are useful
outcomes through existing owners, not four monolithic PRs or release gates. The
first does not wait for new recipe fields, signing identities or backend merges.

## Resolve only where the next implementation needs it

- **Reach identity:** keep the current signed identity for integration. A later
  branding change needs a concrete benefit and supported grants transition.
- **Ubuntu app ownership:** use its current package owner. Assess per-user delivery
  only against the actual update journey and migration cost; it does not hold
  Settings or CLI work.
- **Sandbox engines/media:** choose supported platform paths and eligible image
  sources as the adapter ships. Preinstalled software, prepared prerequisites and
  running guests are distinct. Command/file work stays useful without a desktop.
- **Recovery-bearing menu entries:** move genuinely unaccepted messages into the
  workspace/Tempo before retiring their tray entry. That is work recovery, not a
  historical failure acknowledgment queue.

There is no need for another broad design investigation before the first delivery.
The implementation preserves drafts while navigating the existing window, and
keeps local preferences/recovery reachable offline. These are the defaults, not
additional questions for the user or reasons to build another settings store.

## Verified corrections and limits

The common source snapshots are Unified `5b4b5258`, web `f6b4456`, Reach
`1613c25` and Sandbox `de76e9d`; the [platform baseline](../implementation.md#starting-point-by-platform)
adds exact native sources. No installed journey was rerun for this comparison.

- Reach already has a signed/notarized Mac helper. An ordinary signed update is
  different from changing its OS signing identity; integration needs no identity
  rebrand.
- Mac Sparkle is active, but the examined v0.1.23 and current feeds contain an
  `informationalUpdate`, zero enclosures and a paired-installer link. Their matching
  SHA256 is `b575c02fe2802d5b132b898f1771e7a1bdaa332f2cf09a3f4ce326b830216040`.
  It checks/offers; that feed does not automatically replace an app archive.
  Consolidate duplicate policy UI while retaining the actual replacement route.
- December 9 release-channel history confirms experimental-to-all promotion within
  minutes for 0.142.11–0.142.14. The labels do not currently imply a meaningful
  soak period. Do not add release gates just to justify them.
- The corrected restart statement is appropriately limited: some updates settle
  the launcher before a later stage; a general double-restart rule is unproved.
- Smart Tool metadata is inert, not a host integration framework. Use each tool's
  existing public library/CLI, actual readiness and capability-specific facts.
  Unsupported paths are current qualification limits, not permanent impossibilities.

The [full design](integrated-experience.md) and [delivery sequence](../implementation.md)
are ready to exchange. This pass changes design documents only; the
[interactive sketch](integrated-experience-sketch.html) is unchanged. It selects no
package, changes no permission and delivers no runtime integration.
