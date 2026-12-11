# Amplifier native experience direction

Approved product direction, December 2, 2026: a native Amplifier application
and a shell/headless installation option. These documents define the intended
product; current release capabilities are
reported separately in the [implementation status](implementation.md).

Start with the [product vision](VISION.md), then review the responsibility of
interest. Common promises have one home; platform extensions add their differences.

| Area | Review document |
| --- | --- |
| Workspace windows and navigation | [Vision](experiences/workspace/VISION.md) and [contract](experiences/workspace/contracts/workspace.v1.md) |
| Tempo | [Vision](experiences/tempo/VISION.md) and [contract](experiences/tempo/contracts/tempo.v1.md) |
| Saved computers and access | [Connections](contracts/connections.v1.md) |
| Notifications and attention | [Attention](contracts/attention.v1.md) |
| Starting, quitting and managing the service | [Lifecycle](contracts/lifecycle.v1.md) |
| Downloads, installation, channels and repair | [Delivery](contracts/delivery.v1.md) |
| Included computer access, Sandbox and future capabilities | [Integrated capabilities](contracts/capabilities.v1.md) |
| One Settings experience, maintenance and capability journeys | [Design and three experience sketches](design/integrated-experience.md) |
| Parallel-proposal synthesis and remaining choices | [Shareable comparison](design/integrated-experience-comparison.md) |
| Platform differences | [macOS](https://github.com/microsoft/amplifier-client-macos), [Windows](https://github.com/bkrabach/amplifier-client-windows), [Ubuntu and WSL](https://github.com/bkrabach/amplifier-client-linux) |
| Remaining choices and existing-contract changes | [Decisions and adoption](decisions.md) |
| Next implementation steps | [Implementation sequence](implementation.md) |

## Repository homes

This directory owns the common product agreements. This repository also owns
the consumer download page and is the intended installer publication home. Native
implementation, installer source and platform extensions remain with their
platform repositories. Broader ecosystem and CLI documentation remain available
through appropriate developer and shell entry points.

| Responsibility | Repository |
| --- | --- |
| Product direction, common contracts, consumer site and downloads | `microsoft/amplifier` |
| macOS implementation and extension | Existing `microsoft/amplifier-client-macos` |
| Windows implementation and extension | Existing `bkrabach/amplifier-client-windows` |
| Ubuntu implementation and extension | `bkrabach/amplifier-client-linux` (being established) |
| Shared web UI | Existing `microsoft/amplifier-client-web` |
| Current service APIs, runtime and integration | Existing `microsoft/amplifier-unified` |
| Computer/browser interaction and its grants | Existing `bkrabach/amplifier-smart-tool-reach` |
| Isolated environment mechanisms and their lifecycle | Existing `bkrabach/amplifier-smart-tool-sandbox` |
| General ecosystem agreements and relationship map | Existing `microsoft/amplifier-constellation` |

All new repositories start under `bkrabach`. Separate Tempo, connection-registry
and generic client repositories are unnecessary for this direction. Shared mechanisms
retain their current authoring owners until a useful independent responsibility
warrants extraction.

The existing shared [experience](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-experience.v1.md),
[state](https://github.com/microsoft/amplifier-unified/blob/main/contracts/client-state.v1.md)
and [desktop](https://github.com/microsoft/amplifier-unified/blob/main/contracts/desktop-client.v1.md)
contracts remain authoritative until deliberate adoption changes land.
They will be linked or relocated, not copied into competing specifications.
