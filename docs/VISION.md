# Vision

Blood is the language. Plasma is the foundation. Pulse gives it life. The [terminology guide](TERMINOLOGY.md) connects this identity to conventional engineering terms.

## Mission

Build a Blood-first deterministic runtime for intelligent, autonomous and reproducible systems. The long-term aspiration is trustworthy autonomy wherever people live and work, not universal control of everything out of the box. Our mission is to make a system's state, inputs, decisions and outcomes understandable, testable and reproducible so people can explore alternatives and build better behavior.

A common vocabulary of entities, state, decisions, events, time and rules can serve multiple domains. Each domain owns its own behavior, constraints, data and integrations. PlasmaCore should provide reusable building blocks instead of imposing a factory, game or habitat data model on every application.

## Six defining capabilities

| Capability | Purpose | Genesis status |
| --- | --- | --- |
| Observe | Inspect authoritative state and expose it to clients | Terminal state and history inspection |
| Simulate | Apply deterministic rules, compare alternative futures | Factory transitions and branchable snapshots |
| Decide | Evaluate rules and strategies; optionally integrate external planners | Factory rules only; general planning is planned |
| Act | Execute validated commands, with explicit authority for external effects | Simulated actions only |
| Verify | Reproduce outcomes and check defined constraints | Factory replay equality and bounded tests; general constraint checking planned |
| Remember | Preserve event paths, snapshots and explainable history | In-memory history; durable storage planned |

These capabilities define the target runtime. They are not six finished products or a claim that arbitrary application behavior is deterministic.

## Differentiation and non-goals

Deterministic simulation, digital twins, event sourcing and replay are established ideas. PlasmaCore aims to distinguish itself by making their combination reusable, domain-neutral and approachable through a single authoritative runtime and demonstrations. That differentiation needs evidence from real users and at least two independent domains.

Do not require a new operating system, general-purpose LLM, complete game engine, cloud platform or robotics hardware ecosystem merely to support PlasmaCore. This is a runtime non-goal, not a limit on the wider Plasma ecosystem. The wider [experience vision](EXPERIENCE_VISION.md) explicitly aims toward a bootable Plasma environment, with early platform abstraction and later evidence-driven kernel research. Integrate existing tools where they are appropriate. Do not implement real habitat life-support controls as a showcase. The current milestones are simulations and interfaces.

The [Heart](HEART.md) governs every layer: Love is not a scalar objective to maximize or a reason for a model to bypass human dignity, consent, safety or independent authorization.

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

## Showcase strategy

1. **Plasma Factory:** the first game-like technical laboratory. Prove programmable behaviors, resource management, cooperation, fault recovery and comparison of alternate futures against measurable objectives.
2. **Plasma Station:** a later, simulated orbital habitat. Explore energy, environmental resource models and maintenance scheduling under declared constraints.
3. **Plasma Ocean:** a later, simulated underwater habitat. Explore remote operation, communications interruptions, resource conservation and recovery.

Each is a domain above the engine, not a fork of the engine or a separate product stack. After the factory, select one independent domain as the next reuse proof rather than attempting both at once. No real-life control is implied.

## Success criterion

A developer can build a new domain on the same core without changing its timeline or event infrastructure. A user can reproduce a failure, branch the experiment, compare outcomes and explain what happened. The factory is the first proving ground, not the definition of the engine. Success is measured by the quality of the reproducible demonstration, integration effort for a second domain, reliable APIs, documented constraints, and independent developer adoption—not by claims about size, novelty or the number of possible industries.
