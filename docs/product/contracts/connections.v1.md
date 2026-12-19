# Amplifier connections contract

Approved product direction; implementation is being qualified. Parent: [product vision](../VISION.md). Consumers: workspace,
Tempo, settings, notifications and launchers.

## Promises

1. **CN1 — Register once.** One per-user application owner supplies the saved
   computer list to every experience. Add, rename and remove actions use that
   owner. The list remains usable without a running local service. Extend the
   existing native registry rather than synchronize separate editable lists.
2. **CN2 — Keep identity and destination.** A registration identifies a service
   and account independently of its friendly name or address. Commands, replies
   and shortcuts retain their original computer and chat through selection
   changes and reconnects. An unavailable destination never becomes another one.
3. **CN3 — Keep access separate.** Store credentials using the platform's private
   storage and isolate each connection's web sign-in. A viewing connection does
   not grant computer-control authority. Explicitly associated services may share a
   computer presentation; matching names or addresses do not establish identity.
4. **CN4 — Manage connections clearly.** Settings distinguishes app preferences
   from settings of the displayed computer. Disconnect ends the local connection;
   forgetting removes its saved access without deleting remote work or stopping
   its service. Unsent input and uncertain delivery receive a recoverable outcome.
   A problem with one connection does not disable healthy ones.
   Inspecting or managing a registration does not change the default computer;
   that is an explicit choice. Switching one window does not change that default.
5. **CN5 — Synchronize only by choice.** Sharing a list across experiences does
   not imply cross-device synchronization, credential copying or remote enrollment.
   Such capabilities need their own explicit contract.
6. **CN6 — Link a computer in one guided journey.** A single Link computer action
   verifies the peer and brings monitoring, Tempo, workspaces and supported
   computer/browser capabilities through their legitimate approval owners. Keep
   one user-visible linked identity and independent internal grants; a viewing
   connection alone still grants no control. Report unavailable or declined
   capabilities without discarding working ones. Manage access adds or revokes
   capabilities for that same verified computer, not a second competing list.
   Default local setup uses this same connection meaning. Headless operators
   approve supported access explicitly without a hidden graphical prompt.

## How to recognize a failure

Add and rename a remote computer once, then use it through a window, Tempo and
a shortcut. Disconnect while a reply is pending and switch the active window.
It is broken if a second list needs editing, the reply changes destination,
credentials cross accounts, or forgetting the connection stops remote work.
Also decline computer control while completing monitoring, then add control
through Manage access. A second pairing scavenger hunt, fabricated grant or
implicit reverse control is a failure.

General command identity and recovery remain with
[CS1 and CS4](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-state.v1.md).
