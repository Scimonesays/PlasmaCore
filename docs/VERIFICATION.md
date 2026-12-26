# Verification record

## Genesis candidate

Observed on 2026-12-26 on an Apple Silicon Mac Mini running Blood 0.0.24 (`aarch64-apple-darwin`). Results are from the maintainer's local terminal output, not hosted CI.

| Module | Passed tests |
| --- | ---: |
| entities | 3 |
| events | 3 |
| factory | 12 |
| timeline | 3 |
| visualizer | 2 |
| **Total** | **23** |

`blood check` was clean. The final visualizer run reported 23 passing tests, 21 cached, in 1.13 seconds. This is a specific local run, not a reproducible benchmark or comparison with another language.

Observed live behavior:

- Genesis starts at node 0, tick 0, 100 resources and three enabled machines.
- Two alternative factory histories produced 125 and 135 resources; both verified in separate selections.
- The visualizer reflected spawning a robot and machine, disabling a machine, advancing production and rewinding from 135 to 100 resources.
- Toggling the optional visualizer on/off worked without a simulation action.

The code revision verified for the visualization was the release candidate prior to subsequent documentation-only commits. No native executable or graphical app has been published.

## Reproduce

```sh
blood --version
git rev-parse HEAD
blood check
blood test
blood run
```

Follow the [factory walkthrough](FACTORY.md). Capture output before reporting success. Re-run on the merged revision before tagging v0.0.1.

## Remaining gaps

- Cross-platform execution (Linux, Windows, other macOS configurations) not verified.
- No hosted CI results recorded, automated integration harness or load/performance claims.
- No persistence/crash-recovery tests because durable storage is not implemented.
- No spatial-physics verification, task scheduler, external hardware/AI, GUI sync or critical-system certification.
- Current snapshot and tag capacities are deliberately bounded; stress and property testing should grow as these limits change.
