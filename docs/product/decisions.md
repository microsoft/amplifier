# Decisions and contract adoption

Product direction and first-run preferences approved December 2, 2026.
Implementation is authorized; existing user preferences remain preserved.

## Agreed direction

- The consumer product is Amplifier. Main-repository releases and a GitHub Pages
  front door lead with native installation; shell/headless sits below that journey.
- Close leaves work running. Quit stops the app and its managed local service,
  with an informed choice when work would be interrupted. Remote services continue.
- The same native app supports remote-only use. Local use remains the default.
- Windows, Tempo, settings and launchers share one registered-computer list.
- Native windows reuse the shared PWA header rather than adding title and
  navigation rows. A compact computer menu and normal OS controls share that
  space. Managing a connection and choosing the default are distinct actions.
- Native support requires Windows 11 and the latest two generally released macOS
  major versions. Ubuntu remains the Linux/WSL direction.
- Default-browser opening is available throughout. Experimental, Preview and
  Recommended remain the release channels; Recommended leads the consumer page.
- New repositories start under `bkrabach`; existing repositories keep their homes.
- Tempo starts hidden for new users, with an accessible Show Tempo action.
- The managed local service starts at sign-in by default for new local installations.
  Remote-only use starts no local service. Existing preferences remain unchanged.

## December 9: one experience with included capabilities

Brian approved proceeding with the integrated native and shell/headless design,
including concrete experience sketches, and asked for Reach, Sandbox and suitable
future experiences to be preinstalled, ready to use and tightly integrated. The
following is accepted direction; the [design](design/integrated-experience.md)
contains proposed screen arrangements and the [implementation sequence](implementation.md)
separates remaining product work from this agreement.

- One Settings experience serves native menu commands, workspace entry points and
  tray/menu-bar shortcuts. Existing shared Settings groups and editors are the
  starting point; local startup, connections and recovery remain usable offline.
- Updates & repair describes the named installation through existing maintenance
  owners. Component versions and historical diagnostics are secondary information.
  LC6 and CX6 continue to own interruption and current-outcome behavior.
- File and related native menus primarily manage work and windows. Repair, Reset
  and removal belong to their Settings destinations and independent recovery entry.
  Tempo is optional; it does not organize the whole app's preferences.
- The connected Amplifier, the computer an agent can operate, and an isolated
  environment are distinct concepts. Present them in one experience with explicit
  relationships, not competing editable connection lists or an ambiguous Computer
  selector. A change of tool target never relocates a chat or its agent implicitly.
- Reach and Sandbox retain their canonical mechanisms, identity, grants and
  lifecycle. Amplifier owns included delivery, agent availability, setup guidance,
  user-facing controls and combined readiness. This consolidation adds no duplicate
  host execution runtime, editable catalog, updater daemon or operation store.
- Preinstalled software does not claim that every OS feature, interactive session,
  image or grant is present. Handle necessary prerequisites in the normal journey;
  only observed, authorized capabilities are presented as ready. Preserve existing
  working installations and approvals instead of creating parallel ones.
- Settings navigation selects a declared destination in the existing connected
  workspace. It does not execute native commands or convey credentials. Source
  inspection on December 10 superseded the initially proposed native navigation
  message: ordinary web Settings links can extend the existing page entry path
  without changing the native wire.

## December 10: Updates belongs in Settings

Brian confirmed that Updates needs no separate sidebar section. Updates & repair
is a section of Settings; any native Check for Updates command opens that section
for the named installation. The sketch now has one persistent Settings entrance.

The [comparison with the parallel proposal](design/integrated-experience-comparison.md)
records recommendations incorporated into the working design and choices still
requiring implementation evidence. The comparison does not authorize replacing
borrowed Reach installations, changing signing identity or package ownership, or
merging distinct environment lifecycles. It adds no runtime implementation.

The second proposal pass adds an explicit naming task, per-platform baselines and
working CLI names. Simplification takes priority over a new integration framework:
reuse existing Settings links and action owners, extend `service status --json`,
and keep `update`/`channel` as thin commands. Native preference panes stay with their
existing offline owner. Reach already has a signed/notarized Mac helper; changing
its identity is not needed for integration. Our earlier conservative branding
recommendation is superseded by Brian's explicit reinstall decision below.

The first implementation combines navigation, Amplifier naming and removal of
superseded controls into one complete user journey. It does not wait on a new
recipe schema, signing identity, environment merge or all-platform desktop viewer.

## December 10: Amplifier branding and a clean transition

Brian directed removal of all Unified product branding and accepted a one-time
reinstall if that makes the transition simpler. The finished app, installer,
menus, shortcuts, Apps list, OS-facing descriptions, command help and consumer
instructions say **Amplifier**. The intended shell entry is `amplifier`.

Prefer one clean installer transition over permanent old/new naming branches.
Owned paths, registrations and certificate identities may change where needed;
normal OS approval or re-enrollment can occur once. Keep chats, settings, work and
channel choice through the transition. Do not retain Unified branding solely to
avoid a reinstall, or use reinstall as permission to discard the person's data.
Existing repository references and historical release evidence remain accurate;
this does not rename repositories or rewrite published artifacts.

The two remaining UX implementation questions need no further product decision:
Settings navigates within the current window without reloading away drafts or
changing its computer. When the service is unavailable, the same Settings entry
still reaches local preferences and the applicable Start, Reconnect or Repair
route. Service-owned controls explain their unavailable state until connected;
there is no second offline configuration store or another setup wizard.

## Choices still to settle

1. **Per-computer OS icons.** Same-app shortcuts and exact destinations are included.
   Separate persistent Dock/taskbar groups need platform-specific assessment before
   promising Edge-style behavior everywhere.
2. **Ubuntu coverage.** The first native fit check targets Ubuntu 24.04 LTS.
   Additional LTS releases need separate qualification; WSL normally runs the
   service viewed by the Windows app.

Cross-device connection-list synchronization remains separate future scope;
sharing one app's registry does not require it.

Normal host sign-in is sufficient to open a workspace. Save browser-only
connections in the same registry; companion credentials for Tempo and native
notifications are optional capabilities, not an extra approval merely to view
the web UI. Session isolation stays with that registration. Local lifecycle
authority comes from a validated installation binding, never from a loopback URL.

## Deliberate contract changes

Adoption moves common consumer promises to the product home and updates every
consumer/link. Until then, the current contracts remain in force.

- Revise DC5 for explicit Quit of an integrated installation; ordinary viewer
  detachment still does not stop remote work.
- Promote native workspace windows from planned capability to intended product
  scope. Revise Mac MP5 and its embedded-workspace exclusion accordingly.
- Preserve CS command/draft/access ownership and CX consumer usability. Refer to
  their definitions rather than repeat them in each platform contract.
- Reconcile native and host update presentation while retaining one replacement
  owner per layer; revise Mac MR4 only where its promises change.
- Update product and consumer relationships in the Constellation registry and
  generated maps. Its family-specific installation policy does not automatically
  govern this product's update policy.
- The native presentation adapter is intentionally narrow. Its shared
  [wire contract](https://github.com/microsoft/amplifier-client-web/blob/main/docs/native-window.md)
  carries header geometry and the current computer label, and opens the native
  computer menu. Platform owners validate the bound main document and preserve
  native dragging and window controls. There is no general script-command bridge.

## Delivery transition

The current channel schema and recipe reader do not describe native installer
assets and restrict payload locations to Unified releases. Introduce a compatible
schema/reader transition before moving selected assets to the main repository;
do not append unsupported fields to live v1 or break installed readers. The new
page can link existing immutable downloads during that transition. Generate its
download projection from the release owner's facts, not a separately edited table.

The public page describes delivered capabilities and actual download availability.
The approved direction describes the intended native experience. Public claims
and moved download selections still require actual delivery and compatibility.

## Platform baseline

As of December 2, 2026, the [Apple release list](https://support.apple.com/en-us/109033)
names macOS 27 and 26 as the two current major versions. The native workspace
targets macOS 26 or later. Unsupported devices retain their existing app and
browser access; an update must not strand them. Platform owners record SDK,
architecture and real-device coverage separately.
