# PlasmaCore

An experimental Blood-first foundation for deterministic simulation, reproducible state transitions, and alternate timelines.

## Genesis — v0.0.1 (development prototype)

The first factory experiment uses a small deterministic world. Every step creates an immutable snapshot with a parent node. Rewinding and stepping again creates a different history without deleting the original future.

### Run

Install [Blood](https://blood-lang.org/) (developed against 0.0.24), then run:

```sh
blood check
blood test
blood run
```

### Commands

- `step`: advance one tick with production.
- `fault`: advance one tick without production.
- `rewind`: return to the current snapshot's parent.
- `history`: list all snapshots and their parent IDs.
- Enter a numeric node ID to revisit a snapshot.
- `status`, `help`, `quit`.

Try `step`, `step`, `rewind`, `fault`, `history`, then `2` to return to the original future.

## Scope

This terminal prototype stores up to 10,000 snapshots in memory; exiting discards them. It is not yet an entity-component engine, general-purpose runtime, physics engine, or AI system. Terminal input is intended for short commands entered interactively. The next milestone is validation of this terminal branch on Blood 0.0.24, followed by separating the reusable timeline core from the factory example.

## License

Mozilla Public License 2.0. See [LICENSE](LICENSE).
