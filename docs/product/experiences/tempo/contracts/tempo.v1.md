# Tempo — v1

**Approved product direction; implementation is being qualified.** Clause prefix: **TP**.
Parent: [Tempo vision](../VISION.md).

Tempo specializes [DC](https://github.com/microsoft/amplifier-unified/blob/main/contracts/desktop-client.v1.md),
[CX](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-experience.v1.md)
and [CS](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-state.v1.md).
Those contracts retain authority over focus, action meanings and delivery recovery.

## Promises

1. **TP1 — Optional presence.** Showing or hiding Tempo leaves the workspace,
   registered connections, notification choices and accepted work intact. Its
   controls follow the shared [lifecycle](../../../contracts/lifecycle.v1.md).
   Tempo starts hidden for new users, with an accessible Show Tempo action;
   existing visibility preferences remain unchanged. OS notification consent
   remains separate.
   **Broken:** hiding the avatar disconnects a computer or cancels work.

2. **TP2 — Recognizable activity.** Tempo consumes the shared
   [attention](../../../contracts/attention.v1.md) meaning and identifies each
   conversation's computer. Grouping and artwork cannot change priority or imply
   another authority. A conversation can show working and unread states together
   without redundant bubbles for the same update.
   **Broken:** changing an avatar makes required attention look idle.

3. **TP3 — Quiet interaction.** Dragging, scrolling, hovering and expanding preserve
   the previous application's keyboard focus. Opening a conversation, composer
   or settings deliberately accepts focus. Equivalent named keyboard and assistive
   controls remain available; meaning never depends only on motion or color.
   **Broken:** collapsing updates captures the person's next keystrokes.

4. **TP4 — Stable, direct presentation.** Refreshes preserve position, expansion,
   scroll anchor and usable screen bounds. Reversible appearance, grouping and
   visibility choices apply immediately and agree between Tempo and settings.
   **Broken:** an arriving update resets the list being read or restores a hidden surface.

5. **TP5 — The intended destination.** Opening or replying captures the exact
   computer and conversation from the common
   [connection list](../../../contracts/connections.v1.md). Changing a default
   cannot redirect a draft or saved reply. Unavailable destinations retain useful
   context and the existing recovery path.
   **Broken:** a delayed reply reaches the newly selected computer.

6. **TP6 — One route into work.** Quick replies use the existing command and
   recovery owners; opening a conversation uses the workspace navigation owner.
   Tempo adds neither execution authority nor a second history or unread store.
   **Broken:** reconnect automatically repeats an uncertain message.

Qualification exercises these outcomes on each supported platform. Source or
artwork similarity does not establish native focus, accessibility or delivery parity.
