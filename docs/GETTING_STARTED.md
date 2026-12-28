# Getting started

## Requirements

- Git and a supported Blood toolchain. Use the official [Blood installation instructions](https://blood-lang.org/).
- The verified environment is Blood **0.0.24** on Apple Silicon macOS. Other OS/CPU combinations are not yet validated by this project.
- For macOS setup, follow Blood's prerequisites for its current version, including the required developer tools.

Check your environment:

```sh
blood --version
git --version
```

If Blood is installed but your shell cannot find it, check the official installation location and PATH. The tested macOS setup used `$HOME/.blood/bin` in PATH.

## Clone and run

While the candidate PRs are open, the PlasmaUI implementation is on the feature branch.

```sh
git clone --branch review/plasma-foundation https://github.com/Scimonesays/PlasmaCore.git
cd PlasmaCore
blood check && blood test && blood run
```

After the candidate is merged, new clones can use the default branch. An existing clone already tracking the candidate can update with `git pull --ff-only`. If on another local branch, run `git fetch origin` and `git switch --track origin/feature/visualizer` (or `git switch feature/visualizer` if that local branch already exists). Do not overwrite uncommitted changes.

Expected for the PlasmaUI candidate are a clean check, **27 passing tests**, and an interactive `plasma >` prompt.

## Interactive session

Commands are typed at the Plasma prompt, not in the macOS shell. Use `help` to list commands, `status` to inspect your world, and `quit` to return to the shell. See [factory commands](FACTORY.md).

`view` is an optional text schematic. To open the native viewer, run `blood run plasmacore.plasmaui.main` in a second terminal from the same directory. Only one terminal can publish in that directory. A disconnected viewer retains its last displayed state until it reconnects.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `blood: command not found` | Run `blood --version` and check the official install path and shell PATH. |
| Unknown command or snapshot | Check spelling, use `help`, and enter only one command at a time. A numeric command selects a valid node ID. |
| Action rejected | An entity ID may be unknown, the action redundant, or a session limit reached. |
| Timeline gone after quitting | Expected: the current engine keeps all snapshots in memory. Durable save/load is planned. |
| A compilation or test fails | Record the Blood version, OS/CPU, Git commit (`git rev-parse HEAD`), and complete unedited error output. |

Never post credentials or sensitive machine data in issues.
