# PlasmaCore

An experimental Blood-first foundation for deterministic simulation, reproducible state transitions, and alternate timelines.

## PlasmaUI v0.0.2

Plasma Terminal owns the live factory world. PlasmaUI is a separate native desktop viewer of its read-only projection. The factory demonstrates the core timeline and replay APIs.

![Live factory schematic](docs/images/plasmaui-live.png)

### Getting started

Install Blood 0.0.24. From the repository root, open two terminals and run:

```sh
blood run
```

```sh
blood run plasmacore.plasmaui.main
```

Both processes must use the same working directory. The viewer reconnects automatically when a terminal starts. Closing either window does not advance or change the world. Only one terminal can publish in a directory; additional terminals run independently without sharing.

For compiled executables:

```sh
blood build plasmacore.main -o ./plasmacore
blood build plasmacore.plasmaui.main -o ./plasmaui
./plasmacore
# In another terminal, from the same directory:
./plasmaui
```

### Terminal commands

- `spawn machine` / `spawn robot`: create an entity.
- `disable <id>` / `enable <id>`: change an entity's production state.
- `step`: advance one tick with production. `fault`: advance one tick without production.
- `rewind`: visit the parent. `history`: list snapshots. Enter a numeric ID to visit that snapshot.
- `status`, `entities`, `verify`, `view`, `help`, `quit`: inspect, replay, toggle the optional ASCII view, or exit.

Try `spawn machine`, `spawn robot`, `disable 0`, `step`, `fault`, `rewind`, then `2` and `verify`. A new action after rewind creates an alternate future.

### Verification

```sh
blood check
blood test
blood build plasmacore.main -o /tmp/plasmacore-test
python3 scripts/integration.py /tmp/plasmacore-test
```

See [architecture](docs/ARCHITECTURE.md), [factory rules](docs/FACTORY.md), [verification](docs/VERIFICATION.md), [safety boundaries](docs/SAFETY.md), [vision](docs/VISION.md), and [roadmap](docs/ROADMAP.md).

## License

Mozilla Public License 2.0. See [LICENSE](LICENSE).
