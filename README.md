# PlasmaCore

**A Blood-first runtime for intelligent, autonomous and reproducible systems.**

**Blood is the language. Plasma is the foundation. Pulse gives it life.**

PlasmaCore is an experimental open-source project building a deterministic runtime for stateful systems. Its purpose is to make decisions observable and reproducible: record inputs, preserve alternate timelines, test possible outcomes and verify what happened. Applications own their domain rules; the core provides reusable state, history and coordination primitives. Genesis implements the first of these primitives, not the full autonomy runtime.

Our first technical showcase is **Plasma Factory**, a game-like simulation of an increasingly autonomous miniature factory. The next independent applications may include **Plasma Station** (orbital habitat simulation) and **Plasma Ocean** (underwater habitat simulation). All are staged experiments, not standalone runtime requirements or real-world control products.

## The Heart of Plasma

**Love is why Plasma exists. Intelligence is how it helps.**

Love is the highest governing principle: human dignity, understanding, compassion, playfulness, boundaries, privacy and sensitivity to suffering constrain every capability. [The Heart of Plasma](docs/HEART.md) is the founding constitution. The initial Heart policy evaluator only permits bounded local simulation, not external effects.

## Design direction

PlasmaCore aims to let a system **observe** its state, **simulate** alternatives, **decide** under defined rules, **act** through explicit authorized interfaces, **verify** outcomes, and **remember** its history. The initial focus is reproducible state transitions and branching replay. Planning, behavior scheduling, integrations and persistent memory remain future work.

PlasmaCore is the portable, domain-neutral runtime, not itself a kernel, LLM, game engine, robotics stack or cloud platform. The wider Plasma ecosystem is intended to evolve from hosted applications into a bootable, intelligence-native computing environment through explicit platform boundaries. Existing components should be reused when they serve that goal. The factory proves the core; the core must not depend on the factory.


> **Status:** Consolidated foundation review candidate (Blood 0.0.24). Heart, identity and pre-Continuity work are integrated. See [Verification](docs/VERIFICATION.md) for measured results and limitations. Not a production-ready autonomy platform, operating system or safety-critical controller.

## What works today

- Generic, append-only timeline history with snapshots, rewind and branching.
- Typed event journal and branch-specific command history.
- Deterministic factory replay and verification against saved state.
- Branch-local entity IDs with reusable tag component sets.
- Interactive terminal commands to spawn, enable and disable entities.
- Optional read-only ASCII factory schematic.
- Native PlasmaUI window showing the live terminal world and selected branch.
- Optional `vitals` and `pulse` aliases for `status` and `step`.

The engine does **not** currently simulate physical motion, real conveyors, electricity, AI decision-making, or life support. A pure factory checkpoint codec can encode and validate a branching factory graph in memory. Durable save/load, personal memory and real-world actions are not released.

## Quick start

Install [Blood](https://blood-lang.org/) (the candidate was verified using version 0.0.24). The consolidated candidate is on `review/plasma-foundation`:

```sh
git clone --branch review/plasma-foundation https://github.com/Scimonesays/PlasmaCore.git
cd PlasmaCore
blood check && blood test && blood run
```

From the same directory, open another terminal and run `blood run plasmacore.plasmaui.main`. The viewer reconnects when the terminal starts. Closing it leaves the simulation running.

![Live PlasmaUI factory schematic with Pulse and Circulation labels](docs/images/plasmaui-identity.png)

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
    UI["PlasmaUI (read-only)"]
    Factory["Factory example / domain rules"]
    Runtime["Reusable deterministic core"]
    Blood["Blood language"]
    Terminal --> Factory
    Terminal -->|"atomic projection"| UI
    Factory --> Runtime
    Runtime --> Blood
```

The application and presentation layers remain independent of the core simulation. The terminal owns the world and publishes a local, read-only projection for PlasmaUI.

| Module | Responsibility |
| --- | --- |
| `timeline.blood` | Generic immutable snapshot history, checkout, rewind |
| `events.blood` | Typed event journal and branch-specific replay paths |
| `entities.blood` | Bounded entity identities and tag membership |
| `factory.blood` | Factory-specific state, actions, production and replay |
| `plasma.heart.blood` | Pure fail-closed policy evaluator for local simulation |
| `continuity_format.blood` | Portable factory checkpoint codec and deterministic restore; no host I/O |
| `terminal_input.blood` | Bounded newline framing for terminal commands |
| `main.blood` | Terminal commands and output |
| `visualizer.blood` | Optional, read-only factory schematic |
| `projection.blood` | Versioned snapshot and validation |
| `plasmaui.blood` | Native viewer and connection status |

## Documentation

| Document | Purpose |
| --- | --- |
| [Vision](docs/VISION.md) | Why PlasmaCore exists; applications and product direction |
| [Heart](docs/HEART.md) | Governing constitution and policy boundary |
| [Experience vision](docs/EXPERIENCE_VISION.md) | The wider Plasma experience and OS evolution |
| [First Breath](docs/FIRST_BREATH.md) | Platform independence and staged human-to-Plasma demonstration |
| [Continuity plan](docs/CONTINUITY_PLAN.md) | Durable storage architecture and acceptance |
| [Foundation review](docs/FOUNDATION_REVIEW.md) | Historical findings and their dispositions |
| [Terminology](docs/TERMINOLOGY.md) | Adopted names, engineering meanings and proposed subsystem names |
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
