# Verification

Verified with Blood 0.0.24 on Apple Silicon macOS.

1. `blood check` passed.
2. `BLOOD_NO_VERDICT_CACHE=1 blood test` executed and passed 26 tests (23 Genesis tests and 3 projection tests).
3. Built both native programs with `blood build plasmacore.main -o /tmp/plasmacore-test` and `blood build plasmacore.plasmaui.main -o /tmp/plasmaui-test`.
4. `python3 scripts/integration.py /tmp/plasmacore-test` passed: spawn, disable, enable, step, fault, rewind, checkout, status, verify, publication ordering and write failure recovery.
5. Opened the native viewer alongside the terminal. Observed entity changes, disabled indicators, resource and tick changes, branch selection, and recorded events. Closed and reopened the viewer while continuing the terminal session. After terminal exit the viewer showed DISCONNECTED.

Screenshots from the live session: [live](images/plasmaui-live.png), [disconnected](images/plasmaui-disconnected.png).

The integration script checks the actual terminal and projection in an isolated temporary directory. Native window behavior was checked manually. Cross-platform rendering, filesystem behavior on network mounts and long-running sessions remain unverified.
