# Contributing to PlasmaCore

Use the [terminology guide](docs/TERMINOLOGY.md) when naming new subsystems. Keep public APIs and diagnostics clear to developers unfamiliar with the biological theme.

PlasmaCore is an early experimental, Blood-first project. Contributions that improve correctness, reproducibility, usability, accessibility and documentation are welcome for review. The project is not yet an established SDK with a stable public API.

## Workflow

1. Read [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md), [safety](docs/SAFETY.md) and the repository's `AGENTS.md`.
2. Use the tested Blood version (currently 0.0.24) or clearly identify a different version. Run `blood guide` and `blood guide std` for language and stdlib details.
3. Start from the relevant reviewed branch and create a small feature branch. During Genesis review, use the release candidate for its implementation; after merge start from `main`.
4. Keep generic core changes independent of the factory and interfaces. Add/modify tests for behavior and rejection paths.
5. Run `blood check`, `blood test` and, if relevant, `blood run`. Report actual results with the platform and exact revision.
6. Open a pull request describing changes, evidence, limitations and any compatibility implications. Avoid undocumented public API or capacity changes.

## Code and documentation

- Preserve deterministic ordering and explicit state transitions. Do not introduce implicit wall-clock or random inputs into core logic.
- Keep recorded events separate from external effects. Replaying an action must not trigger physical side effects or query an external AI service.
- Avoid silently replacing a snapshot or creating a partial event on rejection.
- Keep domain logic in a domain module; do not add factory assumptions to the general history engine.
- Mark new original source files with the MPL-2.0 SPDX identifier and preserve third-party notices. Do not add code or assets without appropriate rights.
- Document new features as planned, implemented, or verified. Never present speculative capabilities as released.
- Do not commit tokens, credentials, private user data or environment-specific secrets.

The maintainers review proposed changes before merge. No contributor agreement, paid commitment or formal governance process is implied by this document.

## License

The repository uses Mozilla Public License 2.0; see [LICENSE](LICENSE). Contributions must be compatible with that license. Third-party dependencies retain their applicable licenses.
