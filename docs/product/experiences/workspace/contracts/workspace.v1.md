# Workspace — v1

**Approved product direction; implementation is being qualified.** Clause prefix: **WX**.
Parent: [Workspace vision](../VISION.md).

[CX](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-experience.v1.md),
[CS](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-state.v1.md)
and [DC](https://github.com/microsoft/amplifier-unified/blob/main/contracts/desktop-client.v1.md)
retain common action, state, attention and navigation meanings. This contract
specializes the native workspace without redefining host execution.

## Promises

1. **WX1 — One workspace implementation.** Each host serves the canonical shared
   web client. Native shells add platform integration without a second frontend
   source or conversation runtime. Compatible web-client updates require no shell
   rebuild; unsupported native capabilities remain explicit.
   **Broken:** a routine web fix must be separately reimplemented for each desktop.

2. **WX2 — Independent windows.** People can deliberately open multiple windows.
   Each identifies its computer and conversation and preserves its own selection,
   reading position and private drafts. Switching computers in one window leaves
   others unchanged and keeps unfinished input with its original destination.
   **Broken:** changing the default computer redirects another window's draft.

3. **WX3 — Exact, economical navigation.** Tempo, notifications, menus and shortcuts
   capture the intended computer and conversation through the common
   [connections](../../../contracts/connections.v1.md). Repeated ordinary openings
   reuse the appropriate window without unnecessary reloads. Missing or unavailable
   destinations remain identifiable and recoverable.
   **Broken:** every notification click creates another window or opens the wrong chat.

4. **WX4 — Intentional authentication and capabilities.** Connections retain separate
   authentication and browsing state. Embedded pages gain no arbitrary native
   privileges; native operations require their declared capability and authorized
   target. Navigation cannot copy another host's credentials or enlarge a grant.
   **Broken:** a linked external page acquires local file or desktop access.

5. **WX5 — Useful browser handoff.** Every workspace offers Open in default browser.
   External sites and unsupported browser journeys also use that browser. Handoff preserves the intended
   destination without copying browser credentials or discarding unfinished input.
   **Broken:** a fallback silently loses the composer or claims an unavailable feature worked.

6. **WX6 — Independent work and lifecycle.** Window closing, application Quit and
   local-service controls follow the shared [lifecycle](../../../contracts/lifecycle.v1.md).
   Window presence grants no computer control. Remote-only use requires no local
   host. Reading and notification outcomes follow shared
   [attention](../../../contracts/attention.v1.md), not a window-local unread authority.
   **Broken:** closing a window unexpectedly stops accepted work.

7. **WX7 — One integrated header.** The shared web workspace fills the native
   window with one themed header, one navigation set and a compact computer menu.
   Native close, minimize, maximize, resize, dragging and platform window behavior
   remain usable. Menus and keyboard commands retain secondary actions and
   computer switching when a page is unavailable. Narrow windows, zoom and
   fullscreen preserve accessible controls without covering content.
   Settings remains reachable with the sidebar closed. Updates & repair is inside
   Settings and has no separate workspace/sidebar section; update entry points
   navigate to that section for the intended installation.
   The native adapter exposes bounded window presentation and opening the native
   computer menu. Web-owned Settings navigation reuses declared page links on the
   existing connected workspace, with no new native message protocol required.
   Native-only preferences and offline recovery remain with their local owner.
   Navigation grants no service, credential, filesystem or computer-control access
   and accepts no arbitrary native command or target-host parameter.
   **Broken:** a native toolbar repeats the web navigation or a caption hides a control.
