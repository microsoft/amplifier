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
4. **LC4 — Use the existing owner.** Start, Stop and Restart invoke the
   installation's authoritative lifecycle operations. Show their observed result;
   a lost response is not proof of success or a reason to repeat an uncertain
   effect. These controls manage service lifecycle, not chat-turn cancellation.
5. **LC5 — Preserve continuity.** Planned updates and restarts preserve supported
   accepted work, saved chats, preferences and credentials through their owning
   operations. Reconnect and wake reconcile current state without resending old
   input. A deliberate quit does not promise continued local execution.

## How to recognize a failure

Close a window during work, reopen it, then quit with work active. Exercise the
same choices in remote-only mode and after a service failure. Work dying on window
close, a misleading Quit, an unintended remote stop or replay on reconnect is a
failure.

This deliberately revises the integrated-installation portion of existing DC5;
connected viewers still do not gain authority over a service merely by viewing it.
