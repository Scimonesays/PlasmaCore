# First Breath: from foundation to independent computing

**Love is the highest governing principle, not a goal that grants power.** [Heart](HEART.md) applies to every capability. The user's own agency, privacy and the ability to stop or leave are architectural requirements.

This is a staged acceptance plan, not a list of completed features. It reconciles the original reusable runtime mission with the broader [experience vision](EXPERIENCE_VISION.md).

## Platform boundaries from day one

Keep the deterministic core, Blood data contracts, rules, capability checks and versioned state independent of any host kernel or GUI toolkit. A host adapter provides narrowly scoped services through explicit effects; simulation/replay invokes no live I/O. An OS abstraction cannot make incompatible or unsafe hardware operations portable by itself.

| Boundary | Hosted implementation | Independent implementation later |
| --- | --- | --- |
| Storage | Local filesystem, private directories, stable locks and flushes | Bootable filesystem and storage driver service |
| Time and tasks | Host monotonic clock and scheduler | Kernel timing and scheduling services |
| Awareness | Read-only host metadata, availability and source | Hardware/driver telemetry service |
| Presentation | Native Presence and user controls | Plasma compositor/shell |
| Synapse | Replaceable model provider adapter | Local accelerator/runtime or explicit remote provider |
| Guard / authority | Capability-mediated service with independent validation | Equivalent enforced boundary, isolated from model and ordinary apps |

Introduce each contract at its first working use, not empty placeholder modules. Keep OS APIs at the edge. Establish a portable test suite and run the same acceptance cases on Windows, macOS, Linux, and later a bootable target. Do not claim hardware speedups without comparative measurements. Reuse drivers, firmware interfaces and existing components when safe and useful. Ordinary computing and access to the user's files must still work when the model is unavailable.

## Delivery order

1. **Consolidated foundation:** preserve all branch history, original runtime vision and Heart. Check, test and build on a pinned toolchain; preserve original draft PRs and review before merging. The Heart prototype only permits pure local simulation, never external actions.
2. **Continuity:** implement the bounded portable factory codec and deterministic replay, then locked two-slot local storage, durable-before-ack semantics, restore, explicit recovery, fault injection, maximum-bound tests and independent process integration. Never confuse UI projection with durable state. See [Continuity plan](CONTINUITY_PLAN.md).
3. **Permission-controlled memory:** independent local-first service, not the immutable factory journal. User-readable records with stable IDs, data provenance, purpose/scope, explicit consent, creation/expiration time; default deny, explicit grants, revoke, inspect/correct/delete/export. Private file mode and OS access control must be verified. No model access to arbitrary files, messages, microphone, screen or unconsented memory. Deletion covers indexes/caches and documents backup retention limits; do not store deleted content in immutable evidence. Audit authority decisions with minimal metadata, not the private payload. Test restart, cross-scope denial, expiry, revocation, export and deletion.
4. **Presence:** standalone application, not a renamed Factory window. A small original customizable companion; user-set name, show/hide, accessible text and controls, listening indicator and off switch, inspect and delete memory, clear separation of local and remote processing. No guilt, fabricated suffering, covert capture or engagement manipulation. A deterministic offline responder can prove the interface before a model is connected; make status truthful.
5. **Synapse:** explicit provider interface for request, response, status, cancellation, typed proposed actions, capability metadata, error/timeout and model replacement. Adapter outputs are untrusted proposals; identity and memory never belong to a provider. Remote transmission requires explicit permission and data minimization. No model network calls during replay. Verify fake and real adapters with the same contract and test that model failure leaves manual use intact.
6. **Nexus system awareness:** host adapter exposes only opted-in, read-only system metadata (CPU/memory/storage summary, power and available connectivity), including source, observation time, and unavailable/error state. No process contents, personal files, or sensors by default; no privileged or destructive methods. Test denial and disabled/unsupported host behavior.
7. **First authorized action:** use a small deterministic local note-creation capability in a dedicated private workspace. User asks Presence to save specific text. Synapse may propose a typed intent; the system presents exact contents and destination. Human grants narrow approval to that canonical action (bounded scope, expiration, single use). Guard independently binds approval to the proposal, validates path/scope and permissions, then invokes an isolated adapter. Verify a real note exists, report the outcome and minimally scoped evidence; user can open, delete or cancel. Reject missing, changed, expired, revoked or replayed approval, traversal and symlink escape, provider fabrication, unavailable storage and write failures. A manual non-AI route must work identically. No general shell or unrestricted filesystem interface. Only extend Heart's external-action policy after these protections exist and receive review.

## Independence

- **Hosted:** PlasmaCore and standalone Presence operate as ordinary apps; start with explicit support for Windows and already tested host targets. Measure use and determine bottlenecks.
- **Bootable:** launch the Plasma environment directly, initially using a reusable kernel/driver foundation if appropriate. Test in a VM or dedicated test device, not on a user's production disk. No host desktop dependency.
- **Kernel research:** prototype replaceable scheduling, memory management, hardware/accelerator access, I/O and capability isolation against measured requirements. Consider a focused custom kernel only when it demonstrably improves on the earlier platform. The reasoning model never receives unrestricted kernel authority. Review secure boot, updates, isolation, driver compatibility, recovery and fallback before any production use.

The key distinction is that PlasmaCore is the portable foundation and Plasma OS is the independent environment it may power. Neither a bootable image nor a custom kernel is required to prove First Breath.
