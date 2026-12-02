# Implementation sequence

Native workspace implementations and the consumer site are in development.
Accepted contracts and passing source tests are not released capabilities.
Current downloads remain described by the service release owner’s
[installation guide](https://github.com/microsoft/amplifier-unified/blob/main/docs/INSTALL.md).

1. **Adopt the agreements.** Place common product documents in
   `microsoft/amplifier`, move platform extensions to their existing source owners,
   and update old contract links and ecosystem relationships together. Keep one
   authoritative promise per responsibility. New repositories use `bkrabach`.
2. **Prove the native workspace.** In the existing Mac and Windows apps, establish
   one local and one remote workspace using the existing registration owner.
   Check sign-in, separate web sessions, streaming, files, clipboard, accessibility
   and default-browser handoff before committing to a rendering engine. Assess
   Ubuntu independently; a slow platform does not block the others.
3. **Complete one usable native journey.** Connect launch, multiple windows,
   Tempo, notification routing and local service controls through their current
   owners. Preserve existing identities and preferences. Confirm window close,
   explicit Quit, active-work choice, reconnect and remote-only behavior. New users start with Tempo hidden and local service sign-in startup enabled;
   existing users keep their choices.
4. **Prepare the consumer front door in parallel.** Build the simple static Pages
   site with native downloads first and shell/headless below. Generate download
   facts from the release owner, keep manual platform selection, and link existing
   immutable assets while the catalog transition is prepared. Publish only claims
   supported by the actual selected releases.
5. **Deliver independently.** Extend catalog/readers compatibly before selecting
   main-repository assets. Reuse unchanged signed installer bytes. Coordinate one
   publisher per release, qualify affected installed journeys, and keep source
   acceptance, package smoke and real-device results distinct.

The first acceptance milestone is an installed Amplifier app that opens a local
workspace and a remote workspace, reaches either from Tempo, and closes or quits
with the agreed effect on work. It does not require every platform or optional
Dock grouping enhancement to finish at once.
