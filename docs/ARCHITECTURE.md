# Architecture

The [terminology guide](TERMINOLOGY.md) maps biological names to engineering responsibilities. Existing module boundaries and APIs retain their conventional names.

## Target runtime contract

PlasmaCore aims to provide reusable state, time, events, behavior, rules and storage primitives. The central contract is **observe → simulate → decide → act → verify → remember**. These are conceptual capabilities, not a required pipeline for every operation. Domain-specific policy and behavior produce explicit commands; the authoritative runtime validates and applies them, records inputs and exposes outcomes. Runtime primitives must not depend on the demo, GUI, device hardware or a particular AI model.

Only state/history, bounded tags, typed events and factory-specific transition/replay are implemented in Genesis. General rule enforcement, behavior planning, persistence and external integration are future design work. Determinism claims are limited to a pinned initial state, ordered inputs and compatible rule/engine version; query external services only during recorded live execution, never during deterministic replay.

## Current implementation

The package includes the Genesis modules and the PlasmaUI projection and viewer. No browser, network server or external AI model is required.

| Layer | Module | Data and behavior |
| --- | --- | --- |
| History | `plasmacore.timeline` | `Timeline<T>` for copyable state, immutable appended nodes, parent IDs, active selection and configured capacity |
| Events | `plasmacore.events` | `Journal<S,E>` atomically associates a typed input with its resulting state; exposes branch-specific ordered event paths |
| Identity/components | `plasmacore.entities` | `Registry` allocates 0–63 branch-local IDs; `Tags` stores bounded component membership |
| Demo | `plasmacore.factory` | World, factory actions, deterministic transition rules, event dispatch and replay comparator |
| Interface | `plasmacore` (`main.blood`) | Parses interactive commands and prints state or history |
| Presentation | `plasmacore.visualizer` | Pure, read-only schematic based on the factory state |
| Projection | `plasmacore.projection` | Versioned snapshot, validation and atomic publication |
| Desktop | `plasmacore.plasmaui` | Native read-only viewer and connection status |

The timeline, events and entity modules have no dependency on factory behavior, terminal rendering or real I/O.

## State transitions and time

The root node has ID 0. Appending a state produces a new node whose parent is the formerly active node; checkout and rewind change the active selection without editing previous states. Appending after rewind creates a sibling branch. Snapshot IDs are history indices and distinct from world ticks.

Factory actions include production, a one-tick fault, spawning and enabling/disabling. Only production/fault advances the factory clock; modifying an entity creates a snapshot at the same tick. A normal production step adds 10 resources per enabled machine and 5 per enabled robot. These are simplified example rules, not physical economics.

The event journal stores (state, event) together. The root has no event. The ordered event path walks parent IDs back to the root and then reverses the sequence. The factory verifier applies those typed actions to the root and compares the reconstructed state with the selected snapshot. It detects mismatched state in a test; this is not a cryptographic integrity guarantee.

## Invariants and scope

- Checkout and rewind do not erase history.
- Unknown IDs, duplicate no-op enable/disable commands, and full histories do not create partial snapshots.
- Rewind changes selection, not the snapshot contents.
- Capacity is explicit; the terminal currently uses 10,000 snapshots.
- Copyable states are supported; IDs are local to a world branch, not globally unique between forks.
- The entity registry is currently limited to 64 IDs and does not yet implement deletion/reuse, dynamic component storage, or scheduling.
- The current terminal world remains in process memory; restarting discards it. The pure checkpoint codec is not yet wired to durable storage. No real-time physics, persistence, distributed consensus, network protocol or live hardware controller exists yet.

## PlasmaUI boundary

```mermaid
flowchart LR
    Terminal["Terminal command client"]
    UI["Graphical PlasmaUI"]
    Authority["Single PlasmaCore authority"]
    History["Timeline / event history"]
    Domain["Factory and other domains"]
    Terminal -->|"commands"| Authority
    Authority -->|"atomic local snapshot"| UI
    Authority -->|"snapshots / event updates"| Terminal
    Authority --> History
    Authority --> Domain
```

The terminal owns the authoritative journal. It writes a bounded JSON projection atomically in the working directory after changes and selection. The native viewer reads and validates the projection. A writer lock permits one publisher per directory. A separate lock tied to the snapshot's unique session identifies a live publisher without making the viewer contend for the writer lock. Old snapshots cannot establish a connection to a new session. The viewer retains its last displayed state with a disconnected status when the session ends.

Presentation revisions increase on successful changes and selections, including rewinds. The viewer rejects older revisions within a session. Session lock files and the last projection are disposable local files. The working directory must be trusted and support local file locking and atomic replacement.

Interface milestone acceptance:

- One authoritative session with stable node IDs; terminal and UI observe the same state.
- Commands are validated in the engine, not exclusively in the client.
- A versioned snapshot and event format, clear request/result semantics and explicit connection state.
- The viewer can show machines, robots and observed state, and follow rewind, checkout and branching.
- No terminal ASCII schematic required for normal graphical use.
- UI polling/streaming, refresh speed and display animation cannot change the simulation clock or history.
- Local-only by default until authentication, permissions and connectivity decisions are made.

## Future persistence and extensibility

Persistence is the next foundational milestone after the first graphical viewer. A durable format should record schema version, engine/ruleset version, root state, stable node IDs, parent links, typed inputs and active ID. Validate structure and replay before accepting loaded history; reject incompatible or corrupt data, and use atomic saves. This is a design target, not implemented behavior.

A future SDK should expose a small reusable transition, state and event interface after the factory is proven. Validate it with a second independent domain; no factory-specific concepts should leak into the general API. A dynamic component system, spatial solver, task scheduler and third-party plugins will require separate tests and API decisions. External agents and real-world observations must be recorded as inputs; replay must not query a nondeterministic service again.

## Wider platform contract

PlasmaCore must remain host-agnostic. Host-specific storage, clocks, hardware telemetry, presentation and model services are behind explicit effects/adapters. This is the intended boundary from the first hosted implementation onward, not a claim a new kernel is already being developed. See [First Breath](FIRST_BREATH.md) and the [experience vision](EXPERIENCE_VISION.md). Personal memory is a separate permission-controlled service, not the immutable factory history or disposable UI projection.
