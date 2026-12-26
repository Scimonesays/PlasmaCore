# PlasmaCore

An experimental Blood-first foundation for deterministic simulation, reproducible state transitions, and alternate timelines.

## Genesis — v0.0.1 (development prototype)

The first factory experiment uses a small deterministic world. Every step creates an immutable snapshot with a parent node. Rewinding and stepping again creates a different history without deleting the original future.

### Run

Install [Blood](https://blood-lang.org/) (developed against 0.0.24), then run:

```sh
blood check
blood test
blood run
```

### Commands

- `step`: advance one tick with production.
- `fault`: advance one tick without production.
- `rewind`: return to the current snapshot's parent.
- `history`: list all snapshots and their parent IDs.
- Enter a numeric node ID to revisit a snapshot.
- `entities`: list branch-local entity IDs, types, and enabled status.
- `spawn machine` / `spawn robot`: add an entity.
- `disable <id>` / `enable <id>`: change an existing entity's production state.
- `verify`: reconstruct the active branch from its recorded actions and compare it with the stored state.
- `view`: toggle a read-only ASCII factory view; it redraws below world status after stepping, spawning, rewinding and checkout.
- `status`, `help`, `quit`.

Try `step`, `step`, `rewind`, `fault`, `history`, then `2` to return to the original future. Type `view` to toggle the factory schematic.

## Architecture

| File | Responsibility |
| --- | --- |
| `timeline.blood` | Generic append-only history, snapshots, checkout and rewind |
| `visualizer.blood` | Optional read-only factory schematic; no simulation logic |
| `entities.blood` | Stable branch-local identities and reusable tag component sets |
| `events.blood` | Generic typed event journal and branch-specific replay paths |
| `factory.blood` | Factory state and deterministic production rules |
| `main.blood` | Terminal input and output |

The timeline does not depend on the factory, terminal, networking, or graphics. To build another simulation, define a copyable state type and a transition function; append each resulting state to a timeline. The event journal records commands and resulting states together. The prototype supports up to 64 entities per world, with three machines at genesis. Each enabled machine contributes 10 resources per production tick; each enabled robot contributes 5. Spawning and enabling/disabling create snapshots without advancing the tick. Invalid or redundant actions do not create snapshots. IDs are stable within one timeline, not globally unique across forks. Factory replay reconstructs state from genesis and the selected branch's input history. Events and snapshots are still in memory only.

## Scope

This terminal prototype stores up to 10,000 snapshots in memory; exiting discards them. It is not yet an entity-component engine, general-purpose runtime, physics engine, or AI system. Terminal input is intended for short commands entered interactively. The core branch separates the reusable timeline from the factory and terminal. The generic timeline supports copyable state types, with a configurable snapshot limit; the terminal uses 10,000. The Genesis release candidate passed `blood check` and all 23 tests on Apple Silicon macOS with Blood 0.0.24. Live testing verified entity changes, replay of both alternate futures, and factory-view updates after spawning, disabling, stepping and rewinding. Other platforms have not yet been verified. The visualizer shows real entity states, ticks, resources and enabled counts; the layout and links are schematic, not simulated movement or physical conveyors. The identity/tag module is not yet a full dynamic entity-component system.

## License

Mozilla Public License 2.0. See [LICENSE](LICENSE).
