# Amplifier application lifecycle contract

Approved product direction; implementation is being qualified. Parent: [product vision](../VISION.md). Applies to the native
application and the local service that this installation owns.

## Promises

1. **LC1 — Make launch understandable.** Explicitly opening Amplifier restores or
   opens a useful workspace. Background startup does not take focus. Start at
   sign-in is enabled by default for the managed local service on new local
   installations and remains a visible preference. Preserve existing choices.
   Remote-only use starts no local service.
2. **LC2 — Separate windows from work.** Closing a workspace leaves the app and
   managed local service running. A window failure does not kill accepted work.
   Menu-bar or tray status shows the local service's actual state; essential
   controls also remain available when the desktop supplies no tray.
3. **LC3 — Make Quit mean quit.** Quit Amplifier ends the app and stops its managed
   local service. If work would be interrupted, offer a clear choice to keep it
   running or quit and stop it. Never silently terminate active work or stop a
   remote or separately owned service. Maintenance must not undo deliberate Quit.
   A failed service check or stop must not trap the person in the app. Offer an
   explicit app-only exit that preserves unsent drafts, explains that local work
   may still be running, and neither claims a stopped service nor repeats an
   uncertain command. Keeping the app open remains available.
   An app-only maintenance relaunch is a different intent: it must not call the
   ordinary Quit-and-stop path or start a deliberately stopped service.
4. **LC4 — Use the existing owner.** Start, Stop and Restart invoke the
   installation's authoritative lifecycle operations. Show their observed result;
   a lost response is not proof of success or a reason to repeat an uncertain
   effect. These controls manage service lifecycle, not chat-turn cancellation.
5. **LC5 — Preserve continuity.** Planned updates and restarts preserve supported
   accepted work, saved chats, preferences and credentials through their owning
   operations. Reconnect and wake reconcile current state without resending old
   input. A deliberate quit does not promise continued local execution.
6. **LC6 — Offer one update with the least interruption.** One in-app update
   action and one Updates & repair location cover this installation's selected
   parts. Under the saved automatic policy, apply changes invisibly when they
   affect no work or presentation. A requested update proceeds without a second
   confirmation when affected work is absent or can continue unchanged. Prepare
   first and restart only the affected processes. A native-only update leaves
   unchanged host work running. Restore the person's windows, destination,
   drafts and reading position; background-only use opens no window.
   When work must be interrupted, offer Cancel, Update when idle, and Suspend
   and update only where every affected owner supports durable continuation.
   Waiting holds new affected work while existing work can finish, survives
   closing the UI, and can be cancelled without cancelling the work. An exact
   verified successor resumes only the work suspended for that maintenance;
   held input, deliberate cancellation and uncertain effects are never replayed.
   A real decision badges the existing app/tray entry; routine background
   maintenance needs no completion notice. Remote targets remain named and
   separately authorized. Headless use has the same intents and observable
   outcomes without requiring a desktop.
7. **LC7 — Keep recovery choices distinct.** Repair restores working software
   through the existing owners and keeps chats, settings, connections and
   identity. It is available even when the installed app cannot start. Reset
   keeps software, names the preferences, connections and local credentials or
   grants it will clear, and keeps chats by default. Uninstall removes this
   installation's app and owned services and keeps data by default; deleting
   owned Amplifier data is a separate explicit choice. Neither recovery nor
   removal deletes arbitrary workspace files, stops a remote host, or revokes
   unrelated grants. Required OS consent stays with the OS. Unknown operations
   are observed under their existing identity, not retried or disguised as a
   fresh operation.

## How to recognize a failure

Close a window during work, reopen it, then quit with work active. Exercise the
same choices in remote-only mode and after a service failure. Work dying on window
close, a misleading Quit, an app that cannot be closed after service failure,
an unintended remote stop or replay on reconnect is a failure.

Also update with idle and active work, cancel an idle wait, and relaunch a native
app while unchanged host work continues. Exercise background-only use, drafts,
denied OS consent, broken-app repair and uninstall with retained data. Lost
continuation, a new background window, competing file owners or data deletion
through Repair violate these promises. Each platform's evidence remains distinct.

This deliberately revises the integrated-installation portion of existing DC5;
connected viewers still do not gain authority over a service merely by viewing it.
