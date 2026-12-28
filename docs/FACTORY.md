# Plasma Factory

The [terminology guide](TERMINOLOGY.md) explains the optional `vitals` and `pulse` command aliases. Factory rules and conventional command names remain unchanged.

The first showcase is a simulation laboratory with a game-like presentation. The long-term objective is an autonomous miniature factory in which robots transport resources, machines produce components, energy is managed and equipment failures are handled under programmable rules.

Today the factory is a small deterministic model, not a spatial simulation. Machines and robots are individually addressable, enabled machine production adds 10 resources per tick, enabled robot production adds 5, and a fault skips production for a tick. Initial state: 100 resources, three enabled machines, zero robots.

## Demonstration: two futures

Start a fresh session with `blood run` and type one line at a time at the Plasma prompt:

```text
view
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

Expected:

| Node | Parent | Tick | Resources | Action |
| --- | --- | --- | --- | --- |
| 0 | — | 0 | 100 | Genesis |
| 1 | 0 | 0 | 100 | Spawn robot |
| 2 | 1 | 0 | 100 | Disable machine 0 |
| 3 | 2 | 1 | 125 | Production |
| 4 | 2 | 0 | 100 | Enable machine 0 after rewind |
| 5 | 4 | 1 | 135 | Production |

Both node 5 and node 3 should output `REPLAY VERIFIED` when selected and verified. The original history remains intact. The view toggle does not create a node.

## Command reference

| Command | Effect |
| --- | --- |
| `step` | Advance one tick with production from enabled entities |
| `fault` | Advance one tick with no production |
| `entities` | List entities and enabled/disabled status |
| `spawn machine`, `spawn robot` | Allocate an entity on the active branch |
| `disable <id>`, `enable <id>` | Change an entity's state |
| `rewind` | Select the active node's parent |
| `<numeric node ID>` | Checkout an existing snapshot |
| `history` | Show IDs, parent IDs, ticks, resources and events |
| `verify` | Reconstruct active state from recorded inputs and compare |
| `status` | Print current world statistics |
| `view` | Toggle the optional read-only ASCII schematic |
| `help`, `quit` | List commands or exit |

Current input is intended for short interactive commands, not an automated scripting API. No saved session survives exit.

## Visual direction

Plasma Terminal accepts commands. PlasmaUI shows a separate live factory window from the same authority. The ASCII schematic remains an optional debugging view and its station links are illustrative.

The viewer follows terminal spawn, disable, step and rewind commands. Establish durable save/load before extending to actual positions and movement, resource transfer, power, behaviors and fault recovery. Avoid programming rendering-only physics or robot behavior that the core cannot reproduce.

## Autonomous milestone

A proposed success scenario is a bounded simulated factory that meets a production objective over a defined tick budget while respecting resource and energy limits, recovers from scripted equipment faults, records all relevant actions and can be replayed and compared across two strategies.

The signature demonstration is to start from one initial state, trigger a deterministic machine or power fault, observe the original outcome, rewind, change one strategy and compare the two timelines. Record completed production, energy use, downtime, rule violations and manual interventions (once those metrics are implemented). The viewer must show the real engine state; all actions must be captured for replay. Avoid claiming full autonomy until the defined objective is met without manual intervention during the measured run.

The showcase is a technical proving ground, not a requirement to recreate a commercial factory game. No real hardware or autonomous life-support operation is implied.
