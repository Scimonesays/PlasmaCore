# Roadmap

The [terminology guide](TERMINOLOGY.md) distinguishes adopted names from proposed subsystem names. Naming proposals do not change milestone scope.

Versions are proposed milestones, not scheduled delivery dates or promises of feature availability. Every milestone must remain small enough to validate on the actual Blood toolchain.

| Target | Name | Evidence / acceptance |
| --- | --- | --- |
| 0.0.1 | Genesis | Generic timeline, events, entity tags, terminal and optional schematic. Candidate: 23 tests passed on macOS; merge and recheck before tagging. |
| 0.0.2 | PlasmaUI | Native read-only viewer synchronized with terminal commands through atomic local snapshots. Candidate verified on macOS. |
| 0.0.3 | Continuity | Versioned, durable branching history with validation, atomic save/load and replay after restart. |
| 0.0.4 | Matter | Real positions and deterministic motion; entities cannot visually move independently of state. |
| 0.0.5 | Industry | Resource transport, manufacturing and simulated energy constraints; accounting invariants and deterministic fault injection. |
| 0.0.6 | Mind | Programmable behavior, task scheduling and autonomous decisions with bounded actions; recorded external inputs if used. |
| 0.1.0 | Factory showcase | Reproducible autonomous simulated factory demo with measured objectives, failures and competing strategies. |

Persistence is now prioritized immediately after the separate graphical viewer, before expanding simulated physics and autonomy. Keep the exact version order flexible; do not defer basic reliability or safety boundaries to hit a version number.

## First Breath track

After verified foundation consolidation, prioritize durable Continuity, permission-controlled memory, standalone Presence, replaceable model access, read-only system awareness and a complete independently authorized action. See [First Breath](FIRST_BREATH.md) for acceptance gates and the platform abstraction that enables eventual bootability. Matter and Industry remain the independent Factory track; they do not block the first human-facing demonstration.

## Milestone discipline

- Genesis: consolidate the verified candidate before adding new engine features.
- PlasmaUI: one authoritative runtime and a read-only viewer. Spawn, disable, step, rewind and branch selection are visible in the native window.
- Continuity: save and reopen the same graph, selected node and event paths, validate replay and reject corrupt or incompatible inputs without replacing a valid session.
- Factory: focus on one bounded scenario and one measurable comparison of strategies before expanding to a general simulation platform.
- SDK: document a small stable API after the factory and prove a second independent domain without changing the timeline or event infrastructure to fit it.

Apply a feature filter: does the change make the runtime more reusable, reliable, or capable of demonstrating bounded autonomy? If it simply adds breadth, defer it.

## Work after the first showcase

- Stabilize SDK boundaries and demonstrate a second independent domain.
- Improve entity/component allocation, event schemas, scheduling and performance with measured benchmarks.
- Explore Plasma Mind adapters and Plasma Guard constraint interfaces.
- Choose one independent simulated habitat domain—Plasma Station or Plasma Ocean—to prove reuse. Explore energy, water, communication and maintenance constraints only as model fidelity permits. Defer the other until the second-domain evidence is convincing.
- Evaluate real-world robotics integration only after separate safety, reliability and security review.

## Release gates

- Verify `blood check` and `blood test` on the exact candidate revision.
- Record platform, Blood version, commands, actual test counts and demo results.
- Review deterministic invariants, failure cases, known limits, license notices and docs.
- Do not call a capability verified solely because it compiles; exercise the live path.
- Keep `main` reviewed and buildable; merge feature branches through pull requests.
- Tag and publish a release only after approval and verification of the merged revision.
- Do not claim cross-platform support, performance superiority or production readiness without evidence.

## Out of scope for Genesis

Full ECS, physical simulation, real-time movement, live AI/model calls, persisted history, arbitrary plugins, habitat controls and certification. This list should shrink only as evidence grows.
