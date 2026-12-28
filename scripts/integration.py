#!/usr/bin/env python3
"""Exercise the built Blood terminal against its real snapshot transport."""
import json
import pathlib
import subprocess
import sys
import tempfile
import time


def main():
    binary = pathlib.Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory(prefix="plasmacore-test-") as directory:
        snapshot = pathlib.Path(directory) / ".plasma-ui.json"
        process = subprocess.Popen([str(binary)], cwd=directory, stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        def wait_revision(revision):
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline:
                if process.poll() is not None:
                    raise AssertionError("terminal exited before publishing")
                try:
                    state = json.loads(snapshot.read_text())
                    if state["revision"] == revision:
                        return state
                except (FileNotFoundError, json.JSONDecodeError):
                    pass
                time.sleep(0.03)
            raise AssertionError(f"timed out waiting for revision {revision}")

        def command(text):
            process.stdin.write(text + "\n")
            process.stdin.flush()

        try:
            root = wait_revision(0)
            assert root["schema"] == 1 and root["resources"] == 100
            session = root["session"]
            command("spawn machine")
            assert wait_revision(1)["entities"][-1]["kind"] == "MACHINE"
            command("spawn robot")
            assert wait_revision(2)["entities"][-1]["kind"] == "ROBOT"
            command("disable 0")
            assert not wait_revision(3)["entities"][0]["enabled"]
            command("enable 0")
            assert wait_revision(4)["entities"][0]["enabled"]
            process.stdin.write("ste")
            process.stdin.flush()
            time.sleep(0.15)
            assert json.loads(snapshot.read_text())["revision"] == 4
            process.stdin.write("p\n")
            process.stdin.flush()
            stepped = wait_revision(5)
            assert (stepped["tick"], stepped["resources"]) == (1, 145)
            command("fault")
            fault = wait_revision(6)
            assert (fault["tick"], fault["resources"]) == (2, 145)
            command("rewind")
            back = wait_revision(7)
            assert back["node"] == 5 and back["tick"] == 1
            command("fault")
            alternate = wait_revision(8)
            assert alternate["node"] == 7 and alternate["events"][0]["action"] == "FAULT"
            command("6")
            original = wait_revision(9)
            assert original["node"] == 6 and original["events"] == fault["events"]
            command("7")
            assert wait_revision(10)["node"] == 7
            command("verify")
            command("status")
            command("quit")
            out, err = process.communicate(timeout=10)
            assert process.returncode == 0, err
            assert "REPLAY VERIFIED | NODE 7" in out and "NODE 7 | TICK 2" in out
            final = json.loads(snapshot.read_text())
            assert final["revision"] == 10 and final["session"] == session
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
    # Conventional commands and their aliases publish identical worlds.
    with tempfile.TemporaryDirectory(prefix="plasmacore-alias-") as directory:
        snapshot = pathlib.Path(directory) / ".plasma-ui.json"
        states = []
        for commands in ("step\nstatus\nquit\n", "pulse\nvitals\nquit\n"):
            result = subprocess.run([str(binary)], cwd=directory, input=commands,
                                    capture_output=True, text=True, timeout=15)
            assert result.returncode == 0, result.stderr
            assert result.stdout.count("NODE 1 | TICK 1 | RESOURCES 130") == 2
            state = json.loads(snapshot.read_text())
            state.pop("session")
            states.append(state)
        assert states[0] == states[1] and states[0]["revision"] == 1

    # A failed publication must release the session and preserve the world.
    with tempfile.TemporaryDirectory(prefix="plasmacore-failure-") as directory:
        snapshot = pathlib.Path(directory) / ".plasma-ui.json"
        process = subprocess.Popen([str(binary)], cwd=directory, stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            deadline = time.monotonic() + 15
            while not snapshot.exists() and time.monotonic() < deadline:
                time.sleep(0.03)
            assert snapshot.exists(), "initial snapshot missing"
            snapshot.unlink()
            snapshot.mkdir()  # Atomic replacement of a directory fails.
            out, err = process.communicate("step\nstatus\nverify\nquit\n", timeout=15)
            assert process.returncode == 0, err
            assert "snapshot write failed" in err
            assert "NODE 1 | TICK 1 | RESOURCES 130" in out
            assert "REPLAY VERIFIED | NODE 1" in out
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
    print("Integration passed: commands, branches, replay, revisions, split input and write failure")


if __name__ == "__main__":
    main()
