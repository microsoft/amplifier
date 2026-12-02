# Workspace

**Approved product direction; implementation is being qualified.**

The Amplifier workspace is a real application window for the same work available
in the browser. People can open conversations on this computer or registered
remote computers, keep several windows available and move between them without
losing orientation or unfinished input.

Each connected host serves the shared web client. Native applications provide
windows and appropriate operating-system integration, not another frontend source
or agent runtime. Compatible web improvements reach the workspace through the
host without requiring a native shell rebuild.

The web workspace fills the window. One themed header combines its navigation,
a compact computer menu and the operating system's normal window controls.
There is no second title or navigation row. Menus and shortcuts keep secondary
commands available, including New Window and Open in default browser.

The workspace shares its [computer list](../../contracts/connections.v1.md) with
Tempo and settings. Each window keeps its own destination and private presentation.
External websites and unsupported browser journeys have a deliberate handoff to
the person's default browser. Embedded content receives no arbitrary native
privileges. Local installation is optional: a remote-only installation remains
a complete way to use Amplifier.

The [workspace contract](contracts/workspace.v1.md) defines navigation and preservation.
