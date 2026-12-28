# Foundation review

## Scope and disposition

The reviewed release candidate is **fc33069**, the head of PR #2. This review branch contains documentation only and starts at that commit. PR #3 was reviewed separately and is outside the candidate. No pull request was merged or closed and no release was published.

The core is suitable as the basis for Continuity. Resolve the connection finding before claiming reliable multi-viewer liveness. The remaining findings need explicit disposition before the release candidate is treated as final.

## Git and pull requests

| Item | Observed state |
| --- | --- |
| PR #1 | Open, feature/visualizer into main, head 7e01436 |
| PR #2 | Open draft, feature/plasmaui into main, head fc33069, GitHub reports clean and mergeable |
| PR #3 | Open draft, feature/plasma-identity into feature/plasmaui, head 6c576ee, GitHub reports clean and mergeable |
| PR #1 versus #2 | 0 commits unique to #1 and 2 unique to #2. The #1 head is an ancestor of #2 |
| main versus #2 | 0 commits unique to main and 37 unique to #2 at review time |
| PR #3 | One commit ahead of #2 and no commits behind. The terminology guide and aliases are in #3 only |

The candidate retains the Genesis implementation and refined vision, roadmap, safety, architecture and README. The merge at fc33069 incorporated the updated Genesis documentation. The review branch does not modify either candidate.

## Findings

### P1 · Reader contention can falsely report a live session

[plasmaui.blood](../plasmaui.blood) probes the session sentinel using the default exclusive lock. A reader that obtains the lock releases it and reports disconnected. Another reader probing during that interval sees contention and interprets it as a writer. This can display an old snapshot as LIVE even after the terminal exits.

Reproduced on macOS with a real terminal session, then stopped the terminal and held its session sentinel exclusively in a separate process to model a concurrent probe. The native viewer displayed LIVE. The held lock widened the timing window for observation. A normal second viewer holds it briefly.

The smallest proposed correction is to have readers probe with a shared lock while the writer retains its exclusive session lock. Shared readers then do not exclude each other. Add a two-viewer regression test and a stale-session test. A lock is still an advisory signal in a trusted local directory, not authentication or proof of process identity.

### P2 · Replay checks only the selected result

[factory.blood](../factory.blood) reconstructs the requested path from the stored root and compares only the final state. It does not verify the root against the supported genesis rules, each intermediate stored state, or whether each action would have been accepted by dispatch. A temporary Blood probe inserted an incorrect intermediate state and a correct final state through the generic journal API. Verification rejected the intermediate node but accepted the final node. This is a limitation of the current verifier and a blocker for trusting loaded history. Continuity must validate every node and reject invalid transitions.

### P2 · Terminal reads can split commands

[main.blood](../main.blood) treats each read as complete lines. A pipe that wrote `ste` and later `p\n` produced two unknown-command diagnostics and no step. The integration script sends complete lines and misses this case. Buffer input through newline boundaries, define EOF handling and bound the buffer before relying on arbitrary scripting streams. Interactive line-oriented use worked in the existing tests.

### P2 · Atomic replacement is not durable storage

[projection.blood](../projection.blood) uses the Blood atomic write helper. Blood 0.0.24 documents that this helper renames a complete temporary file without flushing it. The projection is intentionally disposable and contains only the selected world and recent events. It cannot restore the full graph. Do not use it as a save file. The write failure path releases the session locks and continues the in-memory terminal. The existing failure test forces a replacement error, not a power failure.

### P3 · Local files and resource limits

Each session leaves a lock sentinel and the last projection on disk. The viewer can create a sentinel while probing an old session. The current ignore rules cover these files, but there is no cleanup policy. The UI polls synchronously on the window loop every 400 ms and reads at most 64 KiB. Slow filesystems can affect responsiveness. Keep local filesystem support explicit and measure before introducing background workers.

The world is bounded to 64 entities and the journal to 10,000 nodes. Branch paths allocate a vector proportional to depth. Avoid replaying every full path independently during restoration. Current tests do not establish high-load behavior or cross-platform lock semantics.

### Documentation and identity

PR #2 preserves the Genesis documentation and correctly describes durable storage as future work. PR #3 adds the terminology guide, optional aliases, startup messages and UI labels. Those changes are absent from the authoritative candidate. The guide is copied into this review branch with a review note. Review PR #3 separately before adoption. It does not rename modules or add proposed subsystems.

## Verification evidence

The candidate was checked in an isolated worktree on Apple Silicon macOS 27.2.1 with Blood 0.0.24. No source changes were made to the candidate.

| Check | Result |
| --- | --- |
| blood check | Passed |
| BLOOD_NO_VERDICT_CACHE=1 blood test | 27 executed, 27 passed, 0 failed |
| Terminal and native viewer builds | Both passed |
| scripts/integration.py against the built terminal | Passed commands, branches, replay, revisions and write failure |
| Concurrent terminal ownership | Second terminal ran without sharing and did not replace the first session |
| Concurrent projection reads | 150 publications, 12,776 reads, 0 invalid JSON reads in one local run |
| Abrupt writer exit and restart | New session acquired ownership and started at genesis. No history was restored |
| Native false-live probe | Reproduced as described above |
| Split terminal input | Reproduced as described above |
| Intermediate replay mismatch | Temporary Blood test reproduced final-node acceptance |
| PR #3 separate check | 28 uncached tests passed, terminal integration passed including alias equivalence |

The read stress run provides evidence of atomic visibility on this filesystem. It does not prove power-loss durability. The native viewer was also observed following spawn, disable, step, fault, rewind and checkout on the exact candidate. Historical native window verification is recorded in [VERIFICATION.md](VERIFICATION.md). Other operating systems, network filesystems and physical power loss remain unverified.

## Recommended merge sequence

1. Review and approve the small connection correction and regression tests. Decide whether to fix split input before consolidation or track it separately.
2. Recheck the resulting exact PR #2 head and merge PR #2 into main with a merge commit if repository policy permits. This preserves the complete PR #1 ancestry. PR #1 may then be recognized as merged by GitHub.
3. Recheck PR #1 status and have the maintainer resolve any remaining duplicate PR. Retarget PR #3 to main after the ancestry is present, review its focused diff and run its tests before merging it separately.
4. If squash or rebase merges are required, inspect the resulting ancestry and update PR #3 to avoid replaying the consolidated changes. Recheck the diff and tests.
5. Begin Continuity on a new branch from the approved, verified main revision. No merge, closure or release is part of this review.

See [CONTINUITY_PLAN.md](CONTINUITY_PLAN.md) for the proposed design and approval decisions.

## Consolidation disposition (2026-12-28)

Before editing, reviewed all eleven branch trees and all 67 unique text blobs (324,865 bytes), compared ancestry and open PRs, and reconciled the current Experience Vision with the repository's reusable runtime mission. The older review above is preserved as historical evidence.

| Branch | Reviewed head |
| --- | --- |
| main | e0546a64b7f41142473e0346cc725b9dd7f966cd |
| feature/genesis | 7a9c5b5554f9c0acf3232745b557750b060c71c1 |
| feature/terminal | dd45536d03f6ddd92e459b71e80ebdb342256221 |
| feature/core | 8c17e56163a0b7b22305c1fb7d70cb0192c3c102 |
| feature/events | af7ed3c1b1c91e81555f9a76e52f9bd74987e191 |
| feature/entities | 4cbe1d63b6da6ef7b0abc15c87ca5748d7b49513 |
| feature/visualizer | 7e01436e581567ef101b9bdd5ef0491732b1d35e |
| feature/plasmaui | fc33069fd797ca1986daef56b7638b21c862c91d |
| feature/plasma-identity | 6c576ee892fa740da4bf859d1f973ec02d1a9ba9 |
| review/pre-continuity | c55cd03be213a2630b0d6af1a28d994b3f1657d0 |
| feature/heart | c6cc353773468f5dad0719455694e649fb01a0d1 |

PRs #1 and #2 share ancestry; the earlier implementation branches are ancestors of #2. Heart (#4), identity (#3) and pre-Continuity review contribute independent work atop that common base. Consolidate using all three as commit parents, preserving prior history, docs and identity screenshot; leave existing PRs and main unchanged pending review.

- **P1:** session lock probe now uses a shared lock instead of an exclusive reader probe. Native multi-viewer regression still required; not marked closed.
- **P2 replay:** verify known genesis, parent order, every state and accepted domain action; full history check independently covers all branches. Regression tests cover corrupt intermediate, invalid root and rejected/no-op actions.
- **P2 terminal framing:** bounded newline/UTF-8 framing, rejects overlong, malformed and partial EOF frames. Unit tests and actual subprocess split-command check.
- **P2 durable storage:** pure checkpoint implementation and validation tests only. Durability and recovery still open.
- **P3:** track stale sentinel cleanup, bounded workload measurement and local filesystem semantics; no cross-platform or performance claims.
- **Vision:** Heart explicitly governs the wider product and the runtime. Experience Vision and First Breath specify host abstraction from the start, a separate personal memory service, standalone Presence and a replaceable model adapter. Kernel and independent boot environment remain later layers, not requirements of the current runtime. See [First Breath](FIRST_BREATH.md).
