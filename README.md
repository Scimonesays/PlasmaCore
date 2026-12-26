# PlasmaCore

**A Blood-first foundation for building, simulating and coordinating dependable autonomous systems.**

PlasmaCore is an experimental open-source project that explores a common foundation for deterministic simulations, software, games, AI agents, robotics and automation. It makes state transitions reproducible, preserves alternate timelines and allows recorded decisions to be replayed.

Our first showcase is **Plasma Factory**: an interactive miniature factory that will gradually become autonomous. The long-term vision also includes simulated space stations, underwater habitats and other complex infrastructure.

> **Status:** Genesis v0.0.1 release candidate. Blood 0.0.24; 23 automated tests passed on Apple Silicon macOS. This is early experimental software, not a production-ready autonomy platform or safety-critical controller.

## What works today

- Generic, append-only timeline history with snapshots, rewind and branching.
- Typed event journal and branch-specific command history.
- Deterministic factory replay and verification against saved state.
- Branch-local entity IDs with reusable tag component sets.
- Interactive terminal commands to spawn, enable and disable entities.
- Optional read-only ASCII factory schematic.

The engine does **not** currently simulate physical motion, real conveyors, electricity, AI decision-making, or life support. A standalone graphical PlasmaUI and durable save/load are planned, not implemented.

## Quick start

Install [Blood](https://blood-lang.org/) (the candidate was verified using version 0.0.24). Until PR #1 is merged, the full Genesis candidate is on `feature/visualizer`:

```sh
git clone --branch feature/visualizer https://github.com/Scimonesays/PlasmaCore.git
cd PlasmaCore
blood check && blood test && blood run
```

Once the candidate is merged, use the default branch for new clones. See the [getting started guide](docs/GETTING_STARTED.md) for existing clones and troubleshooting.

Inside Plasma Terminal, try:

```text
spawn robot
disable 0
step
verify
rewind
enable 0
step
history
verify
3
verify
```

The two futures produce different outcomes (125 versus 135 resources), and each can be replayed independently. Use `view` for the temporary text schematic or `quit` to exit. See the [factory showcase guide](docs/FACTORY.md).

## Architecture

```mermaid
flowchart TD
    Terminal["Plasma Terminal (current)"]
    UI["PlasmaUI (planned)"]
    Factory["Factory example / domain rules"]
    Runtime["Reusable PlasmaCore"]
    Blood["Blood language"]
    Terminal --> Factory
    UI -. planned interface .-> Factory
    Factory --> Runtime
    Runtime --> Blood
```

The application and presentation layers must remain independent of the core simulation. The terminal is for commands and output; the planned PlasmaUI will visualize the same authoritative world rather than run a second simulation.

| Module | Responsibility |
| --- | --- |
| `timeline.blood` | Generic immutable snapshot history, checkout, rewind |
| `events.blood` | Typed event journal and branch-specific replay paths |
| `entities.blood` | Bounded entity identities and tag membership |
| `factory.blood` | Factory-specific state, actions, production and replay |
| `main.blood` | Terminal commands and output |
| `visualizer.blood` | Optional, read-only factory schematic |

## Documentation

| Document | Purpose |
| --- | --- |
| [Vision](docs/VISION.md) | Why PlasmaCore exists; applications and product direction |
| [Getting started](docs/GETTING_STARTED.md) | Install, run, test, and troubleshoot |
| [Architecture](docs/ARCHITECTURE.md) | Data model, invariants, module boundaries and future UI |
| [Factory showcase](docs/FACTORY.md) | Interactive milestone, command reference and demo |
| [Roadmap](docs/ROADMAP.md) | Proposed milestones and release gates |
| [Safety and reliability](docs/SAFETY.md) | Experimental limits, verification and habitat boundaries |
| [Verification](docs/VERIFICATION.md) | Observed test evidence and remaining coverage |
| [Contributing](CONTRIBUTING.md) | Development, review and contribution workflow |

## License

[Mozilla Public License 2.0](LICENSE). PlasmaCore is independent of the Blood language project. Separate products and integrations may have their own licensing terms; preserve the relevant notices.

[Repository](https://github.com/Scimonesays/PlasmaCore) · [Genesis release candidate (PR #1)](https://github.com/Scimonesays/PlasmaCore/pull/1)
