# Continuity v0.0.3

## Status and scope

This is a proposal for approval. No persistence implementation exists in the reviewed candidate. The goal is to reopen the same world, including all branches, entity identities, recorded actions and the selected node, after a process restart.

The first version should support the existing factory and its bounded journal. Keep the generic timeline independent of filesystems and factory rules. Defer incremental log compaction, remote storage, concurrent writers, automatic migrations and new simulation features.

## Architecture

The terminal remains the sole authority. A storage adapter owns a world directory and its exclusive writer lock. The adapter saves a versioned checkpoint of the entire graph after each accepted action and each change of selection. PlasmaUI continues to read the separate presentation projection. It never loads or modifies a world file.

Use two alternating checkpoint files in the world directory. Each is independently complete and validated. A generation number orders them. There is no mutable pointer file and no separate write ahead log in this first version. Each checkpoint contains the complete persistent event journal, including parent links, so all alternate futures survive.

The bounded full checkpoint favors simple recovery. Measure save latency and file size at the existing 10,000 node limit before deciding whether incremental storage is needed. The cost of repeated full saves grows with history size.

### Proposed files

| File | Responsibility |
| --- | --- |
| continuity_format.blood | Versioned envelope and explicit portable records |
| continuity_store.blood | Writer ownership, bounded reads, durable slot replacement and recovery selection |
| continuity_restore.blood | Structural validation and deterministic reconstruction of the generic graph |
| factory_persistence.blood | Factory rules version, state fingerprints and conversion to recorded actions |
| continuity_tests.blood | Format, recovery and compatibility tests |
| scripts/continuity_integration.py | Process restart, interruption and ownership tests |

Names are proposed. Introduce a module only when its responsibility needs a separate boundary. Keep the existing timeline, events and factory filenames and public APIs.

## Format and invariants

Use an explicit envelope containing a magic identifier, format version, rules version, generation, payload byte length and SHA-256 digest. Define fixed byte order and widths for header integers. The digest covers the header fields other than the digest and the exact payload bytes. It detects accidental corruption and is not authentication.

The payload is a canonical, versioned JSON record with these fields.

- Root definition and rules version. For factory rules v1, reconstruct the exact documented genesis state.
- Capacity and selected node ID.
- Nodes in ID order. Each nonroot node contains its parent ID, a typed action with explicit stable tags and arguments, and a digest of its resulting state. Include the root state digest.
- State digests cover a canonical factory representation of tick, resources and entities in ID order, including kind and enabled status. Define this representation in the factory adapter and keep golden byte fixtures.

Do not serialize private Blood layouts, enum discriminants, memory addresses or presentation session IDs. A future rules version must preserve its own interpretation of action tags and state fields. Use exact integer handling and reject out of range values. Use fixed field order, no maps and one canonical encoding. After decoding, re-encode and compare exact bytes to reject unexpected fields or noncanonical forms.

Proposed initial limits are 10,000 nodes, 64 entities and a 32 MiB file bound. Validate lengths before allocation and bound parser nesting and strings. Confirm that the parser enforces the needed limits or add a bounded prevalidation pass. Reject an empty graph, invalid root, duplicate or nonsequential IDs, parents not preceding children, invalid selection, unsupported actions and incompatible rules.

Rebuild nodes in ID order. Select each recorded parent, apply its action through the same validation used by normal dispatch, require a new node with the expected ID, and compare its state digest. Verify the root against the supported genesis definition. This checks every node and branch in linear transition count without replaying every full path. Restore the selected ID only after the whole graph passes.

## Save and failure protocol

1. Acquire the exclusive world writer lock before opening or creating the world. Keep it for the session. Use a stable sentinel and never unlink it while processes may hold it.
2. Stage the proposed action or selection without exposing it as committed. Validate capacity and compute the resulting state with the existing rules. Prepare the complete next checkpoint and generation.
3. Write the inactive slot with Blood's durable replacement helper using the stable flush mode. Preserve the previous valid slot. Acknowledge the change and publish the UI projection only after the durable write returns successfully.
4. If a write fails before replacement, retain the previous committed state and report the path and operation. A failure after rename or during directory flush has an uncertain outcome. Stop further writes, inspect both slots and reconcile the generation before resuming. Never silently claim the change was saved.
5. A process crash after durable replacement but before the terminal response can leave a committed operation the caller did not see acknowledged. On reopen report the recovered generation and selected node. Do not promise exactly once command submission.

The proposed staging boundary may require a temporary graph reconstruction or a prepared transition record. Measure the cost and keep mutation and durable acknowledgement consistent. If durable commit succeeds but in-memory application unexpectedly fails, stop and reload the committed checkpoint rather than continue with a divergent world.

## Open and recovery

Opening acquires the writer lock and reads both slots with a size bound. Verify envelope, digest, version, structure and replay before installing any state. Select the highest valid generation only when the slot set is consistent. A new world has one valid initial slot and no previous slot.

If a slot is corrupt, missing unexpectedly or conflicts with the other slot, report both results and offer explicit recovery from the valid generation in read only inspection first. Require an explicit recovery action before writing over evidence. Preserve a copy of damaged files. If neither slot is valid, refuse to open. An incompatible newer format or rules version must never be silently replaced with an older one. Equal generations with differing contents are an error.

Proposed command line modes are `--new-world PATH` for explicit creation and `--world PATH` for opening an existing world. Keep the current no-argument in-memory mode. A separate explicit recovery mode should identify the chosen generation and write a recovered copy to a new location by default. Confirm the exact command names during implementation.

On a successful restore, create a fresh UI session ID, publish the selected restored world and keep presentation revision separate from durable generation and simulation tick. A failed projection must not invalidate a successful durable save. Closing PlasmaUI cannot affect storage ownership.

## Compatibility

Format version and simulation rules version are independent. A reader accepts only versions it can validate. Retain fixtures for each supported format and rules version. Future migrations read the old file without modifying it, validate under the old rules, transform into a new copy and verify the result before any explicit adoption. Refuse unsupported future versions with actionable diagnostics.

Existing v0.0.1 and v0.0.2 worlds were in memory only. There is no durable format to migrate and no way to recover a process that has already exited. The v0.0.2 UI projection is not a valid Continuity input. Existing terminal commands and optional aliases keep their behavior.

## Blood capabilities and limits

Blood 0.0.24 exposes typed JSON encoding and decoding, bounded regular file reads, advisory shared and exclusive locks, and durable replacement. Local documentation describes `std.sys.Fs.write_durable` with `std.os.SyncMode.Stable` as flushing the file, renaming and flushing the parent directory. `write_atomic` omits the flush. A failed directory flush may leave the replacement in place. The default durable helper creates files with mode 0644 subject to umask. Evaluate `std.sys.Fs.write` or the documented synced save helper for private mode 0600 on new files.

The installed toolchain exposes SHA-256, but its cryptography documentation labels it pre-alpha and unaudited. Use it only for accidental corruption detection with known test vectors. It cannot establish authenticity against a writer who can recompute the digest.

The JSON probe rejected missing required fields, duplicate keys, negative, fractional and overflowing unsigned integers. It accepted unknown fields. Explicit schema validation and canonical byte checks are therefore required for a strict format. These observations cover a small probe, not a general parser audit.

Verify stable flush behavior, directory sync errors, lock semantics and permission handling on each supported filesystem. Power loss and network filesystem behavior have not been tested. Keep storage local and the directory trusted for the first release.

## Implementation phases

1. Resolve the foundation findings and approve the format, save semantics, limits and command interface. Freeze golden format and rules fixtures.
2. Implement pure record validation, encoding and reconstruction with per node checks. Test independent branches and malformed records without filesystem access.
3. Implement the locked two slot store and durable commit protocol. Inject failures at write, flush and rename boundaries. Preserve prior valid files and surface uncertain outcomes.
4. Integrate terminal creation, open and autosave. Stage each change before commit. Restore the selected node and reconnect the read only viewer after validation.
5. Exercise separate processes, crash recovery, corruption and compatibility fixtures. Measure maximum sized histories and document observed limits.
6. Update the guides and run the full uncached suite and integration matrix on the exact candidate. Review before any release or merge.

## Acceptance test matrix

| Guarantee | Required evidence |
| --- | --- |
| Determinism | Identical roots and ordered actions produce equal states and fingerprints |
| Full restoration | Restart with multiple branches, entities and a nonlatest selection. Compare every node, parent, action and state |
| Replay integrity | Alter a root, intermediate digest, action or parent and reject the entire checkpoint |
| Branch isolation | Fork after restore, mutate one future and verify both prior futures unchanged |
| Crash safety | Interrupt before write, during write, before rename and after rename. Reopen only a complete validated generation |
| Flush failure | Inject file and directory flush failures, report uncertainty where appropriate and prevent further writes until reconciliation |
| Corruption | Truncation, bad digest, oversized input, invalid JSON, unknown fields, invalid IDs and unsupported actions are rejected |
| Compatibility | Golden v1 files round trip. Unsupported versions and rules are refused without modifying originals |
| Ownership | Second writer is rejected, crash releases ownership, stable sentinel is not removed |
| UI separation | Reconnect after restore, observe selected node and revisions, close viewer without changing history |
| Command compatibility | Existing commands and aliases produce the same transitions and replay results |
| Resource limits | Maximum node and entity counts, repeated saves, bounded memory and measured latency |
| Regression | Existing Blood tests and terminal integration pass uncached on the exact revision |

## Decisions for approval

- Confirm full checkpoints on every accepted mutation and selection, with acknowledgement after durable save.
- Confirm two slots and explicit recovery from a damaged slot, including the policy for uncertain flush failures.
- Choose private file creation semantics and the supported local filesystem and platform scope.
- Approve the initial format, rules version, bounds and the new/open command names.
- Decide whether to fix the review findings before starting the milestone and whether to adopt PR #3 independently.

## Consolidated candidate progress (2026-12-28)

The original proposal above is retained for review history. Phase 1 findings are addressed in source, with native multi-viewer verification outstanding. Phase 2 implements `continuity_format.blood`: v1 magic PLASMA01, little-endian u64 format/rules/generation/payload length, 32-byte SHA-256 digest of the 40-byte pre-digest header plus payload, canonical typed JSON, 10,000 node capacity, a 32 MiB total file bound and canonical world fingerprints. The digest is a corruption detector, never authentication. The payload root record and RULES header bind the one supported genesis. Stable action tags are explicit, not enum discriminants. Reconstruct every branch through ordinary Heart-reviewed dispatch. Golden genesis digest and standard SHA-256 vector, multi-branch round trip, truncation, damaged digest, invalid selection/root, noncanonical schema, rejected no-op and depth-bound tests are included.

No world files are read or written by the terminal yet. The sole implementation is a pure codec and reconstruction layer. Complete the locked two-slot store, durable-before-ack staging, uncertainty handling, explicit recovery, actual restart and crash/flush tests, and high-bound resource measurements before claiming Continuity v0.0.3. Personal memory must use a separate permission-controlled persistence architecture; neither checkpoints nor UI projections may contain personal memory.
