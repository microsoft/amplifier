# One Amplifier experience

Revised December 11, 2026. Product direction is approved; the screen arrangements
below are design sketches, not shipped behavior or installed readiness evidence.
[Interactive sketch](integrated-experience-sketch.html).
The [parallel-proposal comparison](integrated-experience-comparison.md) explains
the adopted refinements, retained choices and questions for cross-consideration.
The sketch explores navigation and scope; its styling is not a replacement
appearance direction. Default ready examples represent completed supported setup;
alternate setup/offline states demonstrate recovery without making those states
the ordinary first-run destination.

## Outcome

An ordinary person installs Amplifier, starts work and finds one place to change
settings or maintain that installation. Native menus, the workspace and the
menu bar/tray are entrances to the same destinations. Reach and Sandbox feel like
capabilities of the app and its agents, not products the person must assemble.

There are two installation paths: native app and shell/headless. Both use the
same service, work and maintenance owners. A native app can view remote work
without installing another local service. A browser/PWA is another view of that
work. It is not a third installation architecture.

The [vision](../VISION.md), [capability contract](../contracts/capabilities.v1.md),
[lifecycle](../contracts/lifecycle.v1.md) and
[connections](../contracts/connections.v1.md) own the promises. This design
builds on the existing shared [Settings direction](https://github.com/microsoft/amplifier-unified/blob/main/docs/clients/VISION.md#5-configuration-has-a-place-and-a-time)
and [maintenance direction](https://github.com/microsoft/amplifier-unified/blob/main/docs/UPDATES.md#one-consumer-maintenance-experience).

## Three experience sketches

### Native app using this computer

```text
Amplifier                                      My Mac ▾
Chats · Activity · Computers · Environments       Settings

Chat: Check this change in an isolated environment
  Sandbox · Ubuntu · on Build PC · Preparing
  [View progress]                 (same work, no second launch)

Settings — Amplifier on My Mac
  General                 Start Amplifier at sign-in
  AI & tools              Included tools and agent defaults
  Computers & connections This Mac: browser / desktop access
  Appearance & notifications
                          Workspace, notifications, optional Tempo
  Updates & repair        One status and Update action
  Privacy & data          Access, storage, retention and reset
```

Ordinary local work defaults to this computer. The explicit Build PC example
shows that a sandbox's location is part of its identity; it is never inferred
from the currently visible chat window. Setup includes selected Reach/Sandbox
software. Applicable OS setup stays in this journey. Already approved access is
reused; no second pairing ritual is needed for the same local integration.

With the service stopped, the app still opens local startup, connections and
recovery settings. Opening the managed local workspace starts the service through
its existing owner. Installing an app alone does not start an isolated computer.

### Native app connected to another computer

```text
Amplifier                                         Work server ▾
Chats · Activity · Computers · Environments          Settings

Conversation lives on Work server
  Computer access: My Mac — approved browser access
  Sandbox: Ubuntu on Build PC — retained environment

Settings → Updates & repair
  This Mac: desktop app                 [Check]
  Amplifier on Work server: service & tools  [Check]
```

One computer menu chooses which Amplifier the window displays. A conversation's
computer-use target and sandbox location are separate selections. The existing
verified connection identity may group workspace and control capabilities, while
their grants remain independent. Viewing Work server never grants access to the Mac.

Each named installation has one maintenance action. A remote service update does
not update every linked computer. Device preferences explicitly say On this Mac;
host configuration says On Work server. Switching a window preserves its original
drafts and never changes an in-flight operation's target.

### Browser connected to a shell/headless host

```text
Amplifier on Build PC
Chats · Activity · Computers · Environments          Settings

Computer access: linked targets available to Build PC
Environments: Ubuntu on Build PC — Ready

Settings — Amplifier on Build PC
  Updates & repair       Host and included capabilities
  Appearance             This browser / shared appearance
  Computer access        Link or manage an authorized target
```

The shell installer includes applicable selected integrations and prints the
service address and access instructions. Display-free operation stays useful.
Browser use does not install a helper on the viewing computer or enable remote
control. Headless command parity is required implementation work: the examined
CLI already exposes service lifecycle/status operations, but has no application
update or channel command. Extend that owner to expose the same check, update and
recovery outcomes without requiring a browser. A desktop viewer is offered only
for a supported environment transport; otherwise usable command/file work remains
available with a clear limitation.

## One Settings destination

Use the current shared groups and editors in one presentation. Native preferences
belong inline in those groups. Remove the separate native accessory form, its
duplicated headings and the web modal/backdrop inside a dedicated Settings view.
Keep one navigation column, one content area and the user's chosen appearance.
Native window controls and operating-system permission dialogs remain native.
Native Settings, keyboard shortcuts, the embedded workspace and tray/menu-bar
Settings open the same destination and carry its named computer/scope.
The workspace header keeps Settings reachable when the sidebar is closed. Updates
& repair lives only inside Settings; there is no separate global Updates section.
Native Check for Updates commands and actionable update notices open that section.

| Group | Responsibility |
| --- | --- |
| General | Input, windows, startup and About; clearly distinguish background service availability from showing the native app |
| AI & tools | AI connections, included tool capabilities and agent defaults; third-party tool management remains secondary |
| Computers & connections | Amplifiers to view and explicitly associated browser/desktop access; clear labels for independent relationships |
| Appearance & notifications | Workspace appearance, local OS/browser permissions and optional Tempo; labels match actual storage scope |
| Updates & repair | Current installation status, one maintenance action, channel and repair; versions/diagnostics in Details |
| Privacy & data | Grants, retained work, storage, backup, reset and removal with their existing meanings |

Use the same accessible names across entry points. Workspace/chat overrides stay
beside the workspace/chat they affect. Settings does not become a second
place to select an active chat's tools or model.

Use scope labels at the relevant group or setting: On this Mac for local
preferences, On Work server for the viewed installation, and This browser where
appropriate. A group heading can name a shared scope once; label individual rows
only when their scope differs. Do not add a target selector to every preference.
Avoid calling a remote host This computer. Keep the six functional groups rather
than adding a catch-all This app group that duplicates them. Sensitive credential
entry and OS permissions can open their existing native dialog deliberately from
the relevant control, preserving the Settings destination on return. Ordinary
preferences do not open a second native settings application.

Computers & connections names the workspace and each available capability.
"Chats & work: Running" and "Screen & files: Not set up" describe independent
outcomes; a generic Disconnected summary must not make a working workspace appear
broken. Group capabilities only when their existing identities establish the same
computer. Put address/token editing in connection details and status-sharing links
in advanced options, rather than a competing primary Linked instances tab.

About is a compact view of the named installation's release and observed parts,
reached from General and the native About command. A component version belongs
in Details; a bootstrap filename is not the installed product version. Sign out
names the displayed account/host and ends that session. Forgetting a connection,
revoking computer access and stopping the service retain their separate meanings.

Local preferences and recovery must load without a healthy service. Bundle a local
entry built from the same shared Settings components with the native application;
do not maintain a second offline form or editable copy of service settings.
For web-owned settings, keep existing `settingsEntry`, `settingsPatch` and
`view.update` navigation. The native menu uses its current registered workspace
address; `?settings=updates` selects a page, not a different host or an action.

Extend the [native interface](https://github.com/microsoft/amplifier-client-web/blob/main/docs/native-window.md)
only with the explicit settings metadata and operations the shared controls need.
The native adapter invokes existing preference, connection, credential, service
and update owners. It retains the exact window/registration/frame binding and
operation's target; external pages and subframes acquire no native authority.
Credentials stay with their private owner and never enter shared page state.
This is a concrete replacement for the accessory forms, not a general command
bridge, preferences schema, synchronized store or another update coordinator.

The current link is consumed at document startup. In an already open workspace,
reuse its normal navigation and private-draft handling; indiscriminate reload is
not an acceptable shortcut. Preserve drafts and the selected computer, and restore
focus on return. When the host is unavailable, the same local presentation keeps
preferences and the relevant Start, Reconnect or Repair action reachable. Explain
unavailable host settings in place. Browser/headless use keeps the same groups
and the controls available to its browser and connected host; a browser connection
does not imply native access to the computer displaying it.

## Product naming

The finished experience says **Amplifier**, with no Unified product branding in
app or installer text, menus, OS entries, command help or consumer instructions.
Brian accepts a one-time reinstall, including normal OS approval where necessary,
when that gives a cleaner transition. Carry over chats, settings, work and channel
choice through the existing installer. Remove old/new naming branches rather than
keep them indefinitely. Source repository names and historical published evidence
are factual references, not consumer branding to rewrite.

## Menus and maintenance

| Surface | Intended role |
| --- | --- |
| App menu | About, Settings, Check for Updates and Quit; settings/update commands route to the common destination |
| File | New Chat, New Window, Switch Computer, Open in Browser and Close Window |
| Edit / View / Window | Familiar editing, layout, zoom, native window management and optional Tempo visibility |
| Help | Help, feedback, deliberate diagnostics and a Repair entry usable when the service is down |
| Menu bar / tray | Actual local service state, Open, optional quick message, local Start/Stop/Restart, Settings and Quit |

Repair, Reset and removal leave File. They remain in their Settings destinations
and the independent installer/recovery route. An installed native workspace does
not tell people to install a PWA or keep Python running. Obsolete browser-profile
configuration is removed with its obsolete guidance. Tempo remains an optional
experience under the same app, connections and settings.

Keep native menu access visible on Windows and Linux after the shared header
loads; preserve platform keyboard conventions rather than forcing identical menu
chrome. Keep the tray short. Quick capture remains useful where Tempo supports it;
chat browsing and saved-message management belong in the workspace or Tempo.
The primary installed entry is Amplifier. Retire redundant status/stop launchers
only when their ordinary replacement and accessibility paths are delivered.

Use that short order as the tray starting point. Offer Start when stopped and
Stop/Restart when running, rather than three permanently unavailable choices.
Computer switching stays in the workspace's existing menu; a platform quick
switcher is optional, not another saved-computer owner. Check for Updates may
remain a familiar app-menu shortcut into Settings, with no separate policy toggle
in the tray. Preserve recovery of genuinely unsent messages when moving Saved
messages out of a tray; historical failure acknowledgments are a different concern.

Updates & repair aggregates the named installation's selected app, service and
included capabilities. The application and its web UI remain paired. Distinct
native/runtime/tool versions stay in Details; a viewer-only result cannot claim
that the connected host is current. Use existing replacement owners, channel
selection and operation results. No second scheduler or operation store is needed.
Ordinary use shows the current outcome and a direct Update action. Put channel
selection and component versions in secondary detail, default to Recommended and
do not ask for a channel at first run. The December 9 promotions reached all three
channels within minutes; the labels must not promise an unimplemented soak period.
Keep the existing channel policy for deliberate operator choices.

Derive the installed-parts summary from the existing selected release recipe and
observed installation, extending the schema through its supported transition.
Do not maintain a second editable inventory. A single Update intent coordinates
the applicable existing replacement owners; it does not force replacement of
every part or pretend that rollback is atomic across independently updated parts.
Report the current combined outcome and the specific part needing action. Local
native preferences and installer repair remain reachable when the service fails.

The native app, browser and CLI share maintenance intents and observable results.
This is a common command meaning over existing owners, not a requirement that
every operation pass through a healthy web service. Extend the current launcher
and service command owners for installation status, check/update and channel
selection, with a structured result for native callers and scripts. Command names
and transports must be verified in implementation before appearing in user help.
Browser service controls address the explicitly named, authenticated host; they
do not gain local-machine authority from running in a browser. A restart reports
that same operation after reconnection instead of issuing another one.

Use these intended consumer command names, implemented by thin adapters:

| Command | Existing owner and intended behavior |
| --- | --- |
| `amplifier service status --json` | Keep the existing command and health observation; add the update owner's published state and known installed parts. Status itself does not check for releases, download, prepare or create a host. |
| `amplifier update --check` | Submit the existing `updates.check` intent once. |
| `amplifier update` | Submit the existing `updates.install` intent once and observe that operation's progress/result. |
| `amplifier channel [name]` | Read the existing channel setting, or change it through `settings.update`; preserve its validation and existing operation semantics. |

The examined source exposes service status under `amplifier-unified`; the new
consumer entry is `amplifier`. The older `amplifier-app-cli` also owns that command;
resolve its ownership during the chosen installer transition, not through PATH
ordering, permanent aliases or silent replacement of a separate installation.
Update/channel actions remain proposed. Reuse the existing status implementation
under the new name. Keep accepted versus completed outcomes clear in structured
output. Do not reuse the headless chat command's temporary-host
fallback for maintenance; an unavailable service uses the existing explicit
Start/Repair path. Do not add another health polling loop or maintenance database.

LC6 owns interruption; CX6 owns current feedback. Old attempts stay in diagnostics
and do not create an acknowledgment queue. Current unavailable component upgrades
do not imply that a healthy installation is broken. Close, Quit, Cancel and a
maintenance relaunch retain their distinct meanings.

## Simplify the mechanisms as well as the screens

The first delivery should remove duplicate navigation, policy controls and code,
not put another coordinator in front of them. The existing owners already perform
most actions. A shared product contract describes outcomes; it is not a new runtime
framework to build before the Settings links can work.

Use the current-dependency rule from the update work: an old chat, failed attempt
or saved configuration flag is not executing work. Block a replacement only for a
current dependency on what it will replace. Preserve the few boundaries that keep
active work and the intended installation intact; remove historical gating and
duplicate admission elsewhere. An unavailable optional tool does not block an
unrelated app update. Keep old failures in diagnostics, with no review/dismissal
queue as the price of an otherwise usable installation.

The [delivery sequence and removal list](../implementation.md) names the concrete
starting points. Consolidate a repeated check at its authoritative operation
instead of copying it into the web page, CLI and every native app. Remove a
superseded path and its obsolete tests/guidance in the same implementation; retain
only compatibility needed by an actual installed consumer. Do not add permanent
aliases, inventories or migration services for hypothetical future consumers.

## Reach as computer access

Expose the existing Computers experience as a normal capability. Setup quietly
inspects/reuses an authenticated helper, establishes Amplifier's own integration
link, and guides only missing access. Readiness covers browser, native desktop,
session and profile separately. Normal configuration stays in Amplifier; the
scoped Reach management handoff is secondary troubleshooting.

Use the public installation/readiness/enrollment APIs. Reach remains authoritative
for devices, grants, browser profiles, input, jobs and interruption. Amplifier
continues to own conversation selection and its existing `computers.*` actions.
Managed package delivery replaces the current lazy first-use acquisition for
included supported installations; an independently installed helper is borrowed
through its supported interface, not overwritten or enrolled twice.

OS grants, signed-in desktop availability and browser extension setup cannot be
inferred from installed files. The current browser-profile integration needs an
actual extension handshake. A native integration may start an owned local helper
on demand through its existing owner; it does not silently enable Reach's separate
remote listener or change a borrowed helper's login preference.

## Sandbox as isolated work

Expose Environments for retained computers and a contextual Run in a sandbox
action for suitable work. Agents use the same capability within existing policy;
users need not select VM engines or author tool configuration to perform a task.
Each work card names the environment, its location and current result. Reopening
that card observes the same retained identity.

Include the selected tool, supported user-space dependencies and agent discovery
in normal installation. Prepare platform engines/features and starting images
through supported setup, with clear progress/storage and required OS or licensing
steps. Preinstalled software is distinct from a running guest. A missing engine
or unavailable platform gets one useful scoped explanation; do not claim Ready.

Use a narrow provider adapter to Sandbox's public library through Unified's
existing environment resource/admission owner. Sandbox owns instance and baseline
identity, generation, engine operations, retention and durable task records.
Existing Docker/Incus test environments are not renamed into Sandbox computers.
The public MCP adapter alone does not expose the full desktop/task experience.

Default resource handling should follow the requested task and saved policy:
transient task resources can be cleaned after outputs are retained; named retained
environments remain until removed. Do not ask Keep or Discard after every task.
Expose Save session only for supported paths. Windows Sandbox closing discards
its changes; an environment Stop is not a saved-memory checkpoint. Cancelling an
agent turn is not a request to delete the environment. Uncertain effects are
observed before retrying.

Desktop integration requires its own supported, identity-preserving adapter:
private VNC socket, authenticated local viewer or native Windows connection as
appropriate. Neither the existing MCP App viewer nor Reach observing the host
window establishes guest control. Do not widen generic webview permissions to
make an unqualified desktop transport appear embedded.

## Adding other included experiences

Agent discovery exposes the installed, authorized capabilities with their actual
targets and limitations. The existing Agent Instance decides how to use them;
the integration does not add a parallel task planner. Deterministic operations
need no model. Model-backed tool work uses a supported mapping from existing AI
connections and normal activity/cost reporting, without requiring a second API-key
form or copying credential stores. A provider the tool does not support remains
explicit rather than silently becoming another paid service.

An included experience needs a concrete user outcome, an existing domain owner,
qualified package/platform scope, normal agent discovery, integrated progress and
retained-work navigation, and update/removal behavior. Optional capabilities can
fail independently. Use the same Settings, Canvas and activity mechanisms where
they fit. This is a product selection criterion, not a new plugin framework or
an instruction to bundle every catalog tool.

First-class does not mean a permanent navigation item for every tool. Persistent
computers and environments need a place to return to; one-off capabilities can
appear in chat actions, activity and Canvas results. Keep ordinary chat uncluttered
and expose setup only when it is relevant to the chosen capability.

## Source assessment, not delivery evidence

The December 9 investigation used these immutable inputs. No local helper,
browser profile, VM, credential or live installation was changed or exercised.

| Source | Observed integration boundary |
| --- | --- |
| Unified `5b4b5258b0a7a6871da6008201b637d3f5eede93` / web `f6b4456b664e828403e9ee883eea866c9eba9102` | Shared Settings exists; native and service settings/update surfaces differ. Reach selection is 0.3.0 / `08b65078…`; caller acquisition is lazy. No Sandbox-specific selection was found in the examined authored integration owners. |
| Mac 0.1.23 source `0463582f6361c00d7361318916e3b0c97168411d` | Native Settings focuses on Tempo/connections; File includes recovery/removal. Native informational update feed and host updater remain separate. |
| Reach main `1613c25a58e08b347e901d473bceb14ca3e47214` | Version 0.4.4; public setup/readiness/enrollment APIs. Dashboard is not an MCP App. This is a source assessment, not a new version selection. |
| Sandbox main `de76e9d74084dd14e5dcb87cc9b65f6b57664ae2` | Version 0.21.0; library/manifest match release `f537dd95df576d39e47d41b31efcb6b5e3334fae`. Provider capabilities differ by platform; no packaged graphical/MCP App frontend. |
| Smart Tools catalog `43e78c736bd9788b1c6c90fba31e30fb2c06bfb7` | Reach snapshot 0.4.3 at `8f2905c0fd923276c260d152e02695b0fadfc5cc`, source `main`, root distribution, manifest `common/amplifier_reach/SMART_TOOL.md`, captured `2026-12-09T03:29:05Z`. No listing/category/recommendation; appears under Other. Sandbox is not listed. Catalog facts are not readiness. |

Reach's [public setup guidance](https://github.com/bkrabach/amplifier-smart-tool-reach/blob/1613c25a58e08b347e901d473bceb14ca3e47214/docs/AGENT_SETUP.md)
and Sandbox's [platform matrix](https://github.com/bkrabach/amplifier-smart-tool-sandbox/blob/de76e9d74084dd14e5dcb87cc9b65f6b57664ae2/docs/options.md),
[lifecycle](https://github.com/bkrabach/amplifier-smart-tool-sandbox/blob/de76e9d74084dd14e5dcb87cc9b65f6b57664ae2/docs/contracts/lifecycle.md)
and [maintenance](https://github.com/bkrabach/amplifier-smart-tool-sandbox/blob/de76e9d74084dd14e5dcb87cc9b65f6b57664ae2/docs/maintenance.md)
remain authoritative for their detailed capabilities. In particular, macOS
Apple Silicon/Tart, Linux QEMU/KVM and eligible x64 Windows Sandbox are different
upstream paths. Their records do not qualify every desktop, guest OS or architecture
for Amplifier. Native app, tool package and complete user journey qualification
must remain distinguishable in each delivery slice.
