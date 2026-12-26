# Roadmap

Versions are proposed milestones, not scheduled delivery dates or promises of feature availability. Every milestone must remain small enough to validate on the actual Blood toolchain.

| Target | Name | Evidence / acceptance |
| --- | --- | --- |
| 0.0.1 | Genesis | Generic timeline, events, entity tags, terminal and optional schematic. Candidate: 23 tests passed on macOS; merge and recheck before tagging. |
| 0.0.2 | PlasmaUI | Separate graphical factory viewer synchronized with terminal commands via one authoritative session. Native UI preferred; local web adapter if justified. |
| 0.0.3 | Matter | Real positions and deterministic motion; entities cannot visually move independently of state. |
| 0.0.4 | Industry | Resource transport, manufacturing and simulated energy constraints; accounting invariants and deterministic fault injection. |
| 0.0.5 | Mind | Programmable behavior, task scheduling and autonomous decisions with bounded actions; recorded external inputs if used. |
| 0.0.6 | Continuity | Versioned, durable branching history with validation, atomic save/load and replay after restart. |
| 0.1.0 | Factory showcase | Reproducible autonomous simulated factory demo with measured objectives, failures and competing strategies. |

Persistence design/testing may be pulled forward when needed by the graphical viewer or reliable experiments. Keep the exact version order flexible; do not defer basic reliability or safety boundaries to hit a version number.

## Work after the first showcase

- Stabilize SDK boundaries and demonstrate a second independent domain.
- Improve entity/component allocation, event schemas, scheduling and performance with measured benchmarks.
- Explore Plasma Mind adapters and Plasma Guard constraint interfaces.
- Build simulated habitat scenarios: energy, water and maintenance; then ocean and orbital settings, only as model fidelity permits.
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

Full ECS, physical simulation, real-time movement, live AI/model calls, persisted history, arbitrary plugins, a native graphical viewer, habitat controls and certification. This list should shrink only as evidence grows.
