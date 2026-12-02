# Amplifier attention contract

Approved product direction; implementation is being qualified. Parent: [product vision](../VISION.md). Consumers: windows,
Tempo, operating-system notifications and application menus.

## Promises

1. **AT1 — Share meaning.** Consume the service's authoritative attention and
   read state. Required input, unread responses, ongoing work and lost connections
   stay distinguishable. Native presentation adds no second unread authority.
2. **AT2 — Notify once within the app.** Native windows and Tempo use the app's
   common notification coordination. Another window or reconnect does not
   duplicate an already delivered notification. Notification policy and OS
   permission remain explicit; hiding Tempo does not change them. This promise
   does not claim deduplication with unrelated browser or PWA installations.
3. **AT3 — Open or reply to the exact work.** Notification activation targets its
   captured computer and chat. Opening is not a read receipt. Quick replies use
   the shared command identity and recovery rules, including uncertain outcomes.
4. **AT4 — Respect the person.** Passive activity does not steal keyboard focus.
   Status has an accessible description beyond color or motion. Lock-screen
   previews and sensitive content follow the person's OS and app preferences.
5. **AT5 — Show the current outcome.** Successful recovery clears the corresponding
   ordinary warning. Historical evidence stays available in deliberate diagnostic
   views; unrelated current failures remain visible with a useful next action.

## How to recognize a failure

Observe one chat in two windows and Tempo. Trigger one request for input, read
its response and reconnect. Duplicate OS alerts, a permanently stale badge,
focus theft or a reply reaching the current rather than original chat violate
this agreement.

Shared meanings remain governed by
[DC1–4](https://github.com/microsoft/amplifier-unified/blob/main/contracts/desktop-client.v1.md)
and [CX6](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-experience.v1.md).
