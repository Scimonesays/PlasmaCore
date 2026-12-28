# Plasma — The Human Experience
## Foundational product and architecture vision
**Working design baseline · December 28, 2026 · Revision 1: The Heart of Plasma**

### North star

**Love is why Plasma exists. Intelligence is how it helps.** The Heart of Plasma constitution below is the highest-order commitment and governs the entire vision.

Plasma is a computing architecture designed for the co-evolution of human and artificial intelligence, providing a shared foundation for understanding, reasoning, simulation, execution and creation.

Plasma should feel alive without pretending to be conscious or taking ownership away from its user. Its intelligent capabilities should be woven through the computing environment, not added as a chat window on top of a conventional operating system. Human understanding, agency, privacy, accessibility and meaningful control remain fundamental.

This document captures the agreed direction and proposed refinements. Component names below are working names rather than frozen implementation contracts.

## 0. The Heart of Plasma

The founding constitution is maintained in [HEART.md](HEART.md). It governs the entire experience below.

## 1. The experience at a glance

The desktop is a personal environment, not a dumping ground for shortcuts. The user can interact with familiar visual controls, natural language, keyboard, touch, or voice without being forced to use one interaction method.

| Working name | Function |
|---|---|
| Presence | Persistent customizable AI companion |
| Canvas | Adaptive desktop and workspace |
| Nexus | Unified system, files, storage, applications, connections, hardware, memory and security explorer |
| Command | Universal search, natural-language commands and actions |
| Orbit | Application library, launcher and activity switching |
| Native applications | First-party software demonstrating common Plasma capabilities |

Desktop composition is flexible: a clean central canvas; a discoverable general-purpose launcher and command entry; a coherent system explorer; an unobtrusive companion in the lower-right corner by default. Users can reposition, resize, hide or disable these elements.

The desktop should be recognizably Plasma: circular application identities, meaningful motion, restrained materials and clear visual hierarchy. Do not reproduce any existing OS interface or entertainment character. Familiar conventions such as double-click, drag and drop, keyboard shortcuts and window resizing are welcome where helpful.

## 2. Presence: a companion, not a chatbot window

The companion is a configurable embodiment of the user's personal intelligence. A person may choose an expressive abstract face, light-based orb, minimal indicator, geometric figure or other original appearance. The name, voice, animation intensity and interaction style are configurable.

The companion's animation communicates real states: available, listening (only if enabled), processing, awaiting approval, completed, disconnected or error. It should not imply sentience; uncertainty is visible. It should never demand attention, monitor secretly or display a false listening state.

Interaction is multimodal:
- Click to open a compact conversation/inspection panel.
- Use an optional user-selected wake phrase, with visible microphone indicators and privacy controls.
- Use keyboard or text commands when speech is inappropriate.
- Minimize, mute or hide Presence completely.
- Inspect what context was used, what action is planned and what happened.

The visual personality is replaceable. The underlying identity, permissions and memory are not tied to a cosmetic skin.

## 3. Canvas: a desktop that earns its space

Canvas is a configurable workspace that supports conventional application icons, live widgets, project groups, documents and contextual work areas.

Widgets are useful and actionable, not decorative clutter. A calendar widget exposes upcoming events and opens the underlying calendar; file, download, hardware and system widgets use common state and controls. Users choose a minimal canvas or a richer view.

Applications use circular identity marks but may display distinctive imagery, color, adaptive status and purposeful animation. Double-click (or a configurable familiar launch gesture), command search and voice all lead to the same application service.

The workspace must not unexpectedly rearrange itself. Intelligence can suggest layouts, but user choices remain authoritative. Motion is optional, reduced-motion support is mandatory, and all essential functionality remains accessible with keyboard and assistive technologies.

Windows remain useful for focused work. A widget can expand into a full app; an app can expose a compact widget; window management is predictable and supports manual placement.

## 4. Nexus: one coherent view of your computing environment

Nexus consolidates scattered system experiences into a consistent explorer. It retains an explicit hierarchy of local and mounted disks, files and folder paths, with breadcrumbs, hidden-file options and detailed storage views. Virtual/cloud locations are clearly distinguished from physical drives.

Suggested navigation:
- **Home:** overview, recent objects, pinned resources and system alerts.
- **Files & Storage:** this device, every accessible disk, volumes, mounted drives, network/cloud locations, directories, search, storage use and removable media.
- **Applications:** installed applications, running processes, startup behavior, permissions and resource usage.
- **System:** displays, input, sound, network, battery/power, hardware, storage health, CPU/GPU/memory, updates and diagnostics.
- **Connections:** authorized email, calendar, messaging, accounts and service integrations.
- **Devices:** printers, 3D printers, robotics, smart-home devices, peripherals and other connected equipment, with connection health and capabilities.
- **Memory & Knowledge:** saved context, sources, relationships, conversation history, project knowledge, retention and deletion controls.
- **Security & Privacy:** identity, app/device permissions, microphone/camera status, data access, audit trail and safety policies.
- **Activity:** current tasks, background operations, completed actions, failures and changes.

Users can access frequent controls immediately through a compact system status panel: battery, sound, Wi-Fi/network, connected devices, running activity and notifications. Full details open directly in Nexus. The compact panel and full view share state; avoid redundant control implementations.

Nexus is not one giant settings page. Its navigation, search, contextual panes and progressive disclosure make simple tasks quick and expert tools discoverable.

## 5. Command: one entry point, multiple kinds of intent

Command is a universal input and discovery surface. It can locate an app, file, setting, device, connected-service item or saved memory; answer a question; or propose an executable action.

Examples:
- "Open the calculator."
- "Show all drives and where my storage is going."
- "Why is my computer running slowly?"
- "Find the invoice I received yesterday."
- "Open my current CAD project and check the printer status."

Search results, answers, proposed actions and completed actions must be visually distinguished. Permissions, context, effects and reversibility are visible at the point of action. Sensitive, destructive, costly or physical actions require appropriate validation or confirmation.

Command is available by keyboard shortcut, visible search affordance and optional voice. Natural language is an additional interface, not a replacement for graphical controls.

## 6. Orbit: application discovery and activity

Orbit provides a visually distinct application library with circular app identities, search, favorites and optional categories or project collections. It can show recent or running applications with genuine activity states.

It is not an exact recreation of an existing launcher. Its shape, layout, motion and organization should follow Plasma's visual system. An app may be launched from Canvas, Orbit, Command or Presence; those entry points share the same activation mechanism. Users can also use ordinary host applications early in development.

## 7. Native software: a practical demonstration of intelligence-native computing

Start with small first-party software designed around shared Plasma primitives:
- Calculator: exact deterministic computation, history, units and optional explanation.
- Calendar: schedules, reminders and context-aware planning, with explicit source and time-zone handling.
- Notes/Knowledge: inspectable documents and project context, with user-controlled memory storage.
- Files: the filesystem portion of Nexus, with trustworthy metadata and conventional operations.
- System Monitor/Controls: real read-only telemetry first, then safe scoped controls.
- Browser: early flagship intelligent application, built initially around a mature browser engine rather than a new HTML/JS/security stack; browsing, site isolation, permissions and transparent contextual assistance.

The browser should be an experience built for Plasma, not a claim to have independently rebuilt browser security. Selected pages and documents become explicitly authorized context. Web content is treated as untrusted data, not instructions to the system. A web page cannot silently acquire control of local files or devices.

First-party apps share identity, permissions, file access, commands, events, memory policies and native UI components. Third-party integration comes through capability-based extensions, adapters and later an SDK. Do not require AI for basic operations.

## 8. Human–AI co-evolution and transparent intelligence

Neural models provide language, learning and pattern recognition. Symbolic reasoning supplies explicit logic and deterministic computation; world models represent objects, state and relationships; persistent memory preserves inspectable knowledge; simulations explore potential outcomes; verification and policy govern permitted actions.

Plasma does not require every neural activation to be interpretable before it is useful. It aims for accountable system behavior by recording evidence, assumptions, uncertainty, proposed actions, permission decisions and observable outcomes.

Blood is envisioned as a potential shared, inspectable representation of knowledge, instructions, constraints, objectives and executable actions. It does not automatically decode neural weights or make model reasoning fully transparent. Its development should remain grounded in testable semantics and actual benefits.

Core principles (subordinate to the Heart of Plasma constitution):
1. Intelligence amplifies human understanding and creativity.
2. Ordinary computing continues when intelligence is unavailable.
3. User identity, data and preferences are portable where feasible.
4. Memory is inspectable, correctable, exportable and deletable.
5. High-impact actions are authorized, validated and logged.
6. Improvements are tested and reversible where possible.
7. AI-assisted discoveries are evidence-bearing, reproducible and open to challenge.
8. The system communicates uncertainty instead of fabricating confidence.
9. The companion and model are replaceable; the person remains the owner.
10. Default protections apply to physical and external actions and untrusted inputs.

## 9. Technical evolution

| Stage | Deliverable |
|---|---|
| Runtime on existing hosts | Host adapters, identity, capabilities, memory, events, execution, UI interface and testable safety boundaries; initially Windows, with portability preserved. |
| Desktop environment | Host-resident Plasma shell with Canvas, Nexus, Command, Orbit, Presence and native applications; no risky global shell replacement required for the first prototype. |
| Bootable environment | A distinct Plasma userspace on a proven kernel/driver base, with hardware compatibility and update/recovery paths. |
| Native platform | Evaluate specialized kernel and hardware paths only where benchmarks justify replacing mature technology. |

Host dependencies are isolated via interfaces for storage, networking, process/activity, device discovery, scheduling, permissions, notifications, windows, rendering and model execution. Avoid building unproven new low-level components before measuring their limitations.

The ecosystem remains coherent: Plasma is the foundational runtime, PlasmaCore the foundational execution/system architecture, Blood the inspectable language direction, Plasma OS the bootable software environment, Plasma Life the personal intelligence experience, Plasma Pulse the connected environment layer, Plasma Factory the manufacturing/automation layer and Plasma 3D the intelligent design/engineering layer.

## 10. What to build first

A standalone Windows desktop workspace (not an operating system replacement yet):
1. Design system and responsive desktop shell.
2. Original Presence avatar with configurable identity and truthful states.
3. Canvas with circular app identities, windows, controllable widgets and stable layout.
4. Orbit launcher for first-party and authorized host applications.
5. Command with indexed app/settings/file navigation and local deterministic actions.
6. Nexus with file tree, volumes, read-only system telemetry and explicit placeholders for unavailable connection/device capabilities.
7. Calculator, calendar and notes as real functional native apps.
8. Permissioned chat/action adapter and an inspectable activity log.
9. Browser prototype using a supported browser engine only after its isolation and permission model is defined.
10. Incremental integrations based on proven user value, not simulated capabilities advertised as completed.

First demonstration: launch Plasma, customize Presence, find a file from Command, open a local drive in Nexus, see actual CPU/memory state, launch Calculator from Orbit, place Calendar on Canvas, propose a safe action via Presence, and inspect what happened. Every demonstrated capability must be real, or clearly labeled as concept/mock data.

## 11. Acceptance bar

The first release must satisfy the applicable Heart of Plasma release gates and be comfortable without AI, more useful with AI, coherent across interaction surfaces, readable and accessible, responsive on modest hardware, and honest about what it knows and can do. It must distinguish real telemetry and device state from mock data, maintain a visible audit trail, support interruption and safe failure, and protect existing host workflows.

The long-term goal is not to eliminate applications or windows. It is to eliminate the unnecessary separation between the human, the applications they use, their knowledge and the physical or virtual systems they control.

**Plasma should make intelligence feel like a natural property of the environment, while preserving human agency and conventional computing skills.**
