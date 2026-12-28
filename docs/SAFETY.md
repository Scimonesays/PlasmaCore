# Safety, reliability and intended use

PlasmaCore is experimental software developed against a young Blood toolchain. Genesis is a deterministic simulation laboratory. It is not a safety-certified system, industrial controller, medical device, life-support system, certified digital twin or autonomous spacecraft/underwater habitat controller.

## The Heart of Plasma

The [founding constitution](HEART.md) places love, compassion and human agency above system objectives. The draft Heart evaluator only allows explicitly assessed local simulation and denies unknown, violating or external scopes. Its current interface is a pure policy decision, not independent enforcement or a grant of authority; real-world adapters remain unimplemented. The following safety requirements remain mandatory.

## Simulation and real-world control are different

Factory and future habitat experiments use simulated state and rules. A model may omit important physical effects, sensor failures, environmental conditions or interactions. Passing tests, replaying a trajectory or proving a property within a finite model cannot establish that a real installation is safe.

PlasmaCore should never be the sole safety mechanism protecting people, life support, critical equipment or the environment.

## Design intentions for future integrations

- Separate simulated commands from any real actuator interface. Default to read-only observations and simulated actions.
- Require explicit authorization, bounded capabilities, independent safety interlocks and appropriate human supervision before physical control.
- Preserve trustworthy sensor metadata and uncertainty; distinguish stale, missing or implausible readings.
- Fail closed on unverified commands, stale state or incompatible schemas where physical control is involved; independent safety systems must remain able to operate.
- Record external observations and decisions for analysis while protecting sensitive data.
- Use least privilege, authentication and authorization, secure transport only with reviewed implementations, and explicit audit trails before exposing network control.
- Test models and integrations separately. Consider failure modes, redundancy, hardware-in-loop validation and independent engineering review.
- Treat AI suggestions as untrusted inputs, not authority to bypass constraints or safety interlocks.

These are future engineering goals and boundaries, not implemented guarantees. Real deployments require qualified domain engineers, applicable standards/certification, hazard analysis and validated independent controls.

## What verification means today

Current tests cover example state transitions, bounded entity tags, timeline branching and event replay. Factory replay checks equality between a reconstructed state and a saved state for the recorded inputs. It does not prove arbitrary properties, protect history against tampering, or certify the engine for safety-critical use.

If you find a flaw, report a minimal reproducible case with version, platform and observed results through the repository issues. Do not include secrets or details of vulnerable live infrastructure. For a sensitive vulnerability, use GitHub's private vulnerability reporting if enabled, or request a private reporting channel from the maintainers.
