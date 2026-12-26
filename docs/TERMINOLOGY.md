# Plasma terminology

This guide comes from PR #3 and is included here for review. The fc33069 candidate does not yet implement the aliases or labels described by that PR. Adopt the guide with the separately reviewed identity changes.

**Blood is the language. Plasma is the foundation. Pulse gives it life.**

The technical mission remains **a Blood-first runtime for intelligent, autonomous and reproducible systems**. Biological names give the project a recognizable identity. Engineering terms remain the basis of APIs, diagnostics and documentation.

## Adopted names

| Name | Engineering meaning | Current implementation |
| --- | --- | --- |
| PlasmaCore | Deterministic runtime foundation | `plasmacore` package |
| Plasma Terminal | Command and scripting interface | `plasmacore.main` |
| PlasmaUI | Graphical observation | `plasmacore.plasmaui`, currently read only |
| Plasma Factory | Factory domain showcase | `plasmacore.factory` |

Pulse is the optional command alias for a production step. Vitals is the optional alias for status. Both conventional commands remain supported and appear in help.

## Proposed subsystem names

These are naming suggestions for future work. Existing modules retain their names and APIs.

| Biological identity | Engineering responsibility | Proposed filename | Current relationship |
| --- | --- | --- | --- |
| Pulse | Simulation clock and ticks | `pulse_clock.blood` | Factory world has a tick |
| Marrow | Entity creation and registration | `marrow_entities.blood` | `entities.blood` provides a bounded registry |
| Cell | Individual entity | `cell_entity.blood` | Entity IDs exist, no standalone cell module |
| Tissue | Component collections | `tissue_components.blood` | `entities.blood` provides bounded tags |
| Circulation | Event distribution and processing | `circulation_events.blood` | `events.blood` records typed events |
| Vessel | Communication and data transport | `vessel_transport.blood` | Snapshot projection exists, general transport is proposed |
| Genome | Configuration and system rules | `genome_config.blood` | General configuration is proposed |
| Synapse | Intelligence and decision interfaces | `synapse_decisions.blood` | Proposed |
| Reflex | Autonomous behavior | `reflex_behavior.blood` | Proposed |
| Immunity | Validation and protective constraints | `immunity_validation.blood` | General constraint subsystem is proposed |
| Vitals | Observability, metrics and diagnostics | `vitals_metrics.blood` | Status and viewer statistics exist |

## Naming rules

- Prefer a biological name plus a conventional purpose when introducing a subsystem file. Use plain terms such as state, event, entity, validation and configuration in public APIs.
- Keep standard filenames such as `README.md`, `LICENSE`, `AGENTS.md`, `CONTRIBUTING.md`, `package.blood` and `package.lock`. Keep conventional Git and test filenames.
- Retain existing modules until a separately reviewed change justifies a rename. Avoid empty modules and speculative abstractions.
- Keep errors and safety boundaries explicit. Use biological labels alongside familiar descriptions where they help.
- Reserve `freeze` for a possible pause alias, `revive` for resume, `transfuse` for import and `genome` for configuration. These operations and aliases are not currently implemented.

## Naming considerations

Pulse, Cell, Tissue and Vessel have broad meanings. Pair them with their engineering purpose in source names and documentation. Immunity can imply protection, so describe the actual checks and avoid claims of certified safety. Blood also names the programming language and is not a PlasmaCore product. Product names and trademarks have not been cleared for wider use.
