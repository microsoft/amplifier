# Implementation sequence

Updated December 9, 2026 for the approved integrated experience and included
Reach/Sandbox direction. Native clients, installers and the consumer site have
existing delivered paths; coverage differs by platform. Current downloads and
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

## Delivery slices

| Slice | Authoring owners and existing integration | Complete user outcome and affected proof |
| --- | --- | --- |
| 1. One Settings entrance | Canonical web client Settings navigation and native-window wire; Mac/Windows/Linux menu and preferences owners | Native menu, keyboard, tray and workspace open the same named destination. Local preferences/recovery work while host is unavailable. Check local, remote, multiple-window and browser-only routes; no target change or credentials in navigation. |
| 2. Remove conflicting surfaces | Native menus and preferences; shared Settings and installation guidance | Remove obsolete Browser profile, embedded Install app instructions and File administration duplicates. Move Tempo/startup preferences into their proper sections; correct notification scope. Verify ordinary menu/keyboard/focus paths and preserve existing preferences. |
| 3. One maintenance presentation | Existing native replacement, host update and installer owners; shared Updates & repair | Local installation reports app/service/included capability outcomes together. Remote targets stay named. Qualify idle/active/background update, offline repair and retained grants/work without introducing another scheduler or operation record. |
| 4. Include current Reach integration | Unified `reach.source.json`, `reach_delivery`, `computers`; Reach's public installation/readiness/enrollment APIs; existing installer composers | Selected software is included, helper is reused or started through its owner, local setup completes in Amplifier. Check denied/partial grants, browser handshake, interactive session and borrowed installation behavior. A separate dashboard is optional troubleshooting. |
| 5. Include Sandbox environment work | Exact Sandbox package selection; a narrow provider adapter through Unified's existing environment resource/admission owner; Sandbox's public library | A supported isolated task can create or reopen an environment, show progress/results and follow its retention policy from chat and Environments. Prove actual platform readiness, retained identities, cancellation, uncertain effects and removal. Existing Docker/Incus environments keep their identity and meaning. |
| 6. Complete supported desktop journeys | Sandbox's existing display interfaces; native viewer adapters and shared environment presentation | Open the correct retained desktop without exposing viewer credentials or claiming control from a display handshake. Save/stop/discard differ by backend. Qualify actual guest/platform paths independently; command-only/headless use remains useful. |

Slice 1 is the first product change. Reach package/API compatibility and Sandbox
provider work can proceed alongside navigation work after explicit source and
resource allocation. No single platform-specific desktop prerequisite blocks
unrelated Settings fixes. Do not equate an MCP connection with a complete
environment/provider integration.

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
