# Architecture

## Boundaries

| Module | Responsibility |
| --- | --- |
| `timeline.blood` | Generic append-only snapshots, parent links and checkout |
| `events.blood` | Typed journal and branch specific event paths |
| `entities.blood` | Branch local IDs and bounded component tags |
| `factory.blood` | Factory world, deterministic actions and replay |
| `main.blood` | Plasma Terminal input and output; owns the only live journal |
| `projection.blood` | Versioned read-only view of the selected world and its recent events |
| `plasmaui.blood` | Native viewer, polling, drawing and connection status |
| `visualizer.blood` | Optional ASCII view |

## Native viewer decision

Blood 0.0.24 ships `ui` and `ui.app`. The viewer uses the desktop runner, a recurring shell timer, styled layout and canvas triangles. The pinned package lock records the exact dependencies. Native compilation and live window rendering were verified on Apple Silicon macOS. Other platforms have not been verified.

The terminal holds an exclusive filesystem lock in its working directory and atomically replaces `.plasma-ui.json` after initial state and each successful state selection or change. The viewer probes the lock and reads a bounded, validated snapshot. A released lock marks the retained view disconnected. Each terminal has a session ID; a monotonically increasing presentation revision orders publications within that session even when the selected tick or node decreases. Invalid or older snapshots are rejected.

The file is a disposable projection, not a journal or recovery format. The lock and snapshot paths are relative to the working directory. Run both programs from the same directory on a local filesystem supporting advisory locks and atomic replacement. The terminal continues without sharing if it cannot acquire the lock or publish a snapshot. Closing the viewer has no effect on the terminal.

Rendering and polling never dispatch actions or advance ticks. Entity placement is schematic; the viewer has no physics, movement or production rules. The viewer has no command endpoint or network listener.
