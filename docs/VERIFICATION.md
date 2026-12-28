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

## PlasmaUI candidate

On Apple Silicon macOS with Blood 0.0.24, `blood check` passed and an uncached `blood test` executed 27 tests successfully. Both native executables built. The terminal integration script passed command, branch, replay, revision and write failure checks.

The native viewer was exercised alongside the terminal for spawn, enable, disable, step, fault, rewind, checkout and replay. Closing and reopening the viewer left the terminal world intact. The viewer showed DISCONNECTED after terminal exit.

The viewer now checks a lock specific to the snapshot's session. It never probes the writer lock. Session IDs are validated before use in paths. JSON round-trip testing requires successful decoding.

Reproduce with

```sh
blood check
BLOOD_NO_VERDICT_CACHE=1 blood test
blood build plasmacore.main -o /tmp/plasmacore-test
blood build plasmacore.plasmaui.main -o /tmp/plasmaui-test
python3 scripts/integration.py /tmp/plasmacore-test
```

Screenshots from the native session are available in [live](images/plasmaui-live.png) and [disconnected](images/plasmaui-disconnected.png) views. Native window behavior was checked manually. Other platforms and network filesystems remain unverified.

## Plasma identity initiative

Blood 0.0.24 on Apple Silicon macOS passed `blood check` and all 28 tests in an uncached run. The integration script compared conventional commands with their aliases and confirmed identical published state. Existing branch, replay and write failure checks also passed.

The native viewer was built and observed while issuing `spawn`, `disable`, `pulse`, `vitals` and `verify`. The updated labels and live state appear in the [identity screenshot](images/plasmaui-identity.png). Startup messages report the initialized timeline and factory world.

## Remaining Genesis gaps at the time of that run

- Cross-platform execution (Linux, Windows, other macOS configurations) not verified.
- No hosted CI results recorded, automated integration harness or load/performance claims.
- No persistence/crash-recovery tests because durable storage is not implemented.
- No spatial-physics verification, task scheduler, external hardware/AI, GUI sync or critical-system certification.
- Current snapshot and tag capacities are deliberately bounded; stress and property testing should grow as these limits change.

## Consolidated foundation candidate — 2026-12-28

Blood 0.0.24 (store vintage e480e909), x86_64 Linux, isolated Clang 19.1.7 toolchain. All checks are locally observed, not hosted CI. The source assembled from the Heart, identity and pre-Continuity branches includes the compiler-compatible Heart comment fix, replay hardening, newline framing, shared viewer session probe and pure checkpoint codec.

| Check | Result |
| --- | --- |
| `blood check` | Passed, including dotted Heart filename |
| `BLOOD_NO_VERDICT_CACHE=1 blood test --engine vm` | 49 executed, 49 passed |
| `BLOOD_NO_VERDICT_CACHE=1 blood test --engine native` | 49 executed, 49 passed |
| `blood build plasmacore.main` | Passed |
| `blood build plasmacore.plasmaui.main` | Passed |
| `python3 scripts/integration.py` against native terminal | Passed commands, branches, replay, revisions, split input, alias equivalence and projection write failure |

Heart's ten new tests are included in both uncached runs. The checkpoint codec round-trips a forked journal and older selection, validates the known genesis fingerprint and SHA-256 fixture, and rejects changed/truncated data, invalid root/selection, unexpected fields, no-op transition and excessive nesting. The checksum is not proof of authenticity.

No native graphical display was exercised on this consolidated revision; the two-reader liveness regression and cross-platform GUI session observations remain necessary. No real disk checkpoint persistence, restart recovery, injected stable flush failures, maximum-sized checkpoint measurements, permission-controlled personal memory, Presence app, model adapter, hardware awareness or external action execution is claimed. The original macOS results above apply to their historical candidates, not this revision.
