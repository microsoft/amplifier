# Implementation sequence

Updated December 11, 2026 for the approved integrated experience and included
Reach/Sandbox direction. Native clients, installers and the consumer site have
existing delivered paths. Current downloads and
qualification limits remain with the service release owner's
[installation guide](https://github.com/microsoft/amplifier-unified/blob/main/docs/INSTALL.md).
This sequence describes remaining integration work, not another availability list.

## Current design milestone

The [three sketches and owner map](design/integrated-experience.md) describe local
native use, a native window connected to another computer, and a browser viewing
a headless host. The [capability contract](contracts/capabilities.v1.md) records
the new shared outcome. These documents and the interactive sketch are design
artifacts; no tool version selection or product implementation is included.

Follow [Converge](https://github.com/microsoft/amplifier-converge) by delivering
small complete journeys through existing owners. Keep promises, proposed layout
and actual qualification separate. Do not build an additional settings database,
VM registry, updater or generic native-command bridge.

## Starting point by platform

These are source baselines, not fresh device qualification: Mac
[`0463582`](https://github.com/microsoft/amplifier-client-macos/tree/0463582f6361c00d7361318916e3b0c97168411d),
Windows [`c34afab`](https://github.com/bkrabach/amplifier-client-windows/tree/c34afabe8bec5f422c10ea16b8180cef66d27c8d),
Ubuntu [`455a0f2`](https://github.com/bkrabach/amplifier-client-linux/tree/455a0f21bb3f41813f1dc646851e8cfb9eef6bde).

| Concern | Mac | Windows | Ubuntu |
| --- | --- | --- | --- |
| Native app updates | Sparkle checks/offers; examined feed links the paired installer, with no app archive enclosure | No native app updater in examined source | No native app updater in examined source; package ownership applies |
| Native About | Shows app version | About tab has no actual version | No app-version summary |
| Tray service controls | Counts/Tempo/chat entries; no actual service-state line or Start/Stop/Restart | Counts/Open/Tempo; no actual service-state line or Start/Stop/Restart | Observed state and Start/Stop/Restart already work through the existing owner |
| Existing lifecycle transport | `HostSetupRunner.observeInstalled/service` already supports all three actions | `InstalledLocalService` and `ClientController` support start/stop; extend the existing action allowlist for restart | Reuse `LocalService` and existing observation; Computers also has lifecycle controls |
| Native Settings / menu access | Four panes; app and status menus | Four tabs; workspace command menu needs a visible entrance | Computers window; keep menu reachable after shared-header integration |
| Repair / Reset | File menu or package for repair; Reset opens authenticated web Settings | Setup repair; preference Reset unavailable | Setup or CLI repair; web/CLI Reset |

The common design must not turn these differences into three new maintenance
implementations. Reuse the available transport and add only the missing action or
presentation. Reset is not offline repair, and a menu change does not implement
an absent operation.

## Four complete deliveries

| Slice | Authoring owners and existing integration | Complete user outcome and affected proof |
| --- | --- | --- |
| 1. Find and use Settings | Canonical web Settings links/editors and shared local entry; explicit native preference operations; existing consumer shell and guidance owners | Combine Amplifier naming, navigation and removal of replaced controls. Native menu, keyboard, tray and persistent header open one Settings presentation, with Updates & repair inside it. Bundle the same components for offline local preferences and recovery. Check local/remote, multiple windows, compact/sidebar-closed, drafts and browser-only entry. Replace the native accessory/forms; keep platform operations in their existing owners. |
| 2. Understand and maintain the installation | Existing launcher/CLI, lifecycle, native replacement, host update, recipe and installer owners | One current outcome and Update action per named installation; one About summary and short tray with real service state. Implement the [thin CLI commands](design/integrated-experience.md#menus-and-maintenance), missing service actions and recipe-derived parts. Prove affected active/idle/background update, offline repair and headless outcomes. Remove duplicate policy controls and historical blocking, without another scheduler or operation store. |
| 3. Use computer access without assembling Reach | Unified `reach.source.json`, `reach_delivery`, `computers`; Reach's public installation/readiness/enrollment APIs; existing installer composers | Include selected software, reuse or start the owned helper, complete necessary setup in Amplifier. Check partial/denied grants, browser handshake, interactive session and borrowed installations. Remove the required separate dashboard and duplicate owned tray/login integration once the replacement is usable. |
| 4. Do isolated work inside Amplifier | Selected Sandbox package; narrow adapter through the existing environment owner; Sandbox library and existing display interfaces | Create or reopen supported environments from chat and Environments, show progress/results and follow retention policy. Existing Docker/Incus work keeps its identity. Deliver useful command/file work first; add actual supported desktop paths independently. No backend merge or all-platform viewer prerequisite. |

These are complete outcomes, not four large PRs or successive release gates.
The first delivery includes deleting its replaced paths. It does not wait for
new recipe fields, a tool signing change or a new virtualization backend.
Reach package/API compatibility and Sandbox
provider work can proceed alongside navigation work after explicit source and
resource allocation. No single platform-specific desktop prerequisite blocks
unrelated Settings fixes. Do not equate an MCP connection with a complete
environment/provider integration.

### Naming and removal are implementation work

Remove **Unified** from product branding. The first delivery owns consumer text,
menus, shortcuts, Apps-list entries, OS-facing descriptions and the shell entry
along with navigation. Brian explicitly accepts a one-time reinstall; use that
option when it avoids permanent old/new naming branches.

Windows shortcut paths, Apps-list names and certificate names currently participate
in installation recognition. Update their actual readers together with the new
installer, using the existing installation owner to carry over chats, settings,
work and channel choice and retire the exact owned old entries. Normal OS approval
or re-enrollment may be required once. Simplify presentation/identity coupling as
part of that change instead of building an alias registry or migration service.
Keep legacy recognition only at the supported transition, not throughout ordinary
runtime behavior. Published artifacts and factual source references stay unchanged.

| Current path | Destination / removal |
| --- | --- |
| Three-name Settings URL list and repeated opening logic | Existing built-in page IDs and Settings navigation; no extra router or bridge |
| Mac File Repair, Reset and removal entries | Existing Settings sections; independent Help/installer repair remains available offline |
| Separate native accessory forms and duplicate host controls | Shared Settings components calling the existing owners; the same local entry remains usable without the host |
| Native-embedded PWA installation / keep-Python-running guidance | Browser-only guidance |
| Windows status/stop Start-menu shortcuts | Ordinary app entry and accessible service controls; retire after replacement works |
| Tray chat browser / saved-message management | Workspace or Tempo, preserving any genuinely unaccepted message recovery |
| Historical failure banners, review queues and stale-chat update blockers | Diagnostics; only current dependencies of the changed resources can block an operation |

Delete obsolete code, tests and instructions with each replacement. Several
convenient entrances to one owner are useful; several implementations of its
policy are not. Do not remove OS consent, exact installation targeting or actual
work preservation merely because the current implementation repeats those checks.

The [parallel-proposal comparison](design/integrated-experience-comparison.md)
records why recipe-derived inventory and command parity are included, while
Reach signing-identity changes, a switch of Ubuntu package ownership and merging
different environment backends are not prerequisites. Each needs its own concrete
benefit and compatible transition if later selected.

Existing owners keep authority: product agreements here; web implementation in
`microsoft/amplifier-client-web`; host integration and selected artifacts in
`microsoft/amplifier-unified`; platform source in its native repository; Reach
and Sandbox mechanisms in their own repositories. One integration/release owner
coordinates exact selections. A client/tool merge alone is not delivered Amplifier.

## Qualification and completion

For each slice, inspect affected consumers, run checks that distinguish the change
from its prior failure, and reuse evidence whose relevant inputs are unchanged.
A docs/sketch change does not justify a native build or broad release campaign.
When a shared client selection has unbounded consumers, use the existing lane
owner and source policy rather than creating another gate or duplicate run.

Carry runtime changes through normal publication, installed smoke and every
declared application target under the existing release contract. Reuse compatible
native/runtime/tool artifacts. Keep source acceptance, selected package delivery,
real device results and remaining unsupported paths explicit.

The completed experience must support the three sketches through installation,
ordinary work, Settings, maintenance and recovery. Check that a new person does
not visit a tool catalog or maintain a second configuration dashboard; an agent
discovers the actual authorized capability; reopening work keeps its identity;
and updating or removing Amplifier preserves borrowed tools and retained data.
Current state and active dependencies, not historical failures, determine what
the next operation can do.
