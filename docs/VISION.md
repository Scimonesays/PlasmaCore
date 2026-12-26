# Vision

## Mission

Build a reusable, Blood-first foundation for systems that can be simulated, understood, tested, coordinated and evolved. The long-term aspiration is trustworthy autonomy wherever people live and work, not universal control of everything out of the box.

A common vocabulary of entities, state, decisions, events, time and rules can serve multiple domains. Each domain owns its own behavior, constraints, data and integrations. PlasmaCore should provide reusable building blocks instead of imposing a factory, game or habitat data model on every application.

## Principles

1. **Blood-first:** use Blood for the engine; use suitable interfaces or integrations when justified.
2. **Reproducibility before magic:** identical initial state and ordered inputs should yield identical results under a pinned engine/rule version.
3. **State is authoritative:** presentation observes or submits commands to one engine; it does not invent simulation outcomes.
4. **Explicit side effects:** simulated transitions are separate from real I/O. External inputs and decisions must be recorded before replay.
5. **Domain neutrality:** separate general infrastructure from application rules. Demonstrate reuse with at least two distinct domains.
6. **Incremental evidence:** prove each capability with tests and reproducible demonstrations before expanding claims.
7. **Human authority:** real-world automation must be bounded, observable and subject to appropriate independent safety mechanisms.

## Product vocabulary (proposed)

| Name | Role |
| --- | --- |
| PlasmaCore | Reusable runtime, state and history foundation |
| Plasma Terminal | Command-line controller and scripting interface |
| PlasmaUI | Dedicated graphical observer/controller; native macOS preferred, local web interface a viable first adapter |
| Plasma Factory | First simulation showcase; eventually an autonomous miniature factory |
| Plasma Mind | Future rules, planning and optional AI adapters |
| Plasma Guard | Future constraint checking and authorization interfaces; not a certified safety controller |
| Plasma SDK | Future public developer APIs and examples |

These names describe directions, not separate products already released. Naming and trademarks have not been cleared.

## Beyond the factory

- **Games:** repeatable simulation, programmable NPCs, evolving worlds and forkable experiments.
- **AI:** controlled environments for comparing model decisions, recording inputs and evaluating outcomes.
- **Robotics:** simulated task coordination, fault injection and testing before physical integration.
- **Automation:** deterministic workflows, event traces and recovery experiments.
- **Habitat simulation:** resource, energy, environmental and maintenance models for orbital stations, ocean habitats and remote colonies.

A future Plasma Habitat/Ocean/Station showcase would regulate simulated resources and expose trade-offs, not control real life support. Real-world use requires domain evidence and independent safeguards; see [safety and reliability](SAFETY.md).

## Success criterion

A developer can build a new domain on the same core without changing its timeline or event infrastructure. A user can reproduce a failure, branch the experiment, compare outcomes and explain what happened. The factory is the first proving ground, not the definition of the engine.
