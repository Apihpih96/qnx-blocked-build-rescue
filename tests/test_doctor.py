import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from qnx_log_doctor import analyze

def ids(text): return [r["id"] for r in analyze(text)]

def main():
    cases = [
        ("Software Center sync failed: server authorization required", "software-center-authorization"),
        ("qcc: command not found", "qcc-missing"),
        ("CMake Error: Could not find toolchain file: /x/qnx.toolchain.cmake", "toolchain-file"),
        ("QNX_TARGET is not set", "qnx-env"),
        ("main.c:4:10: fatal error: sys/neutrino.h: No such file or directory", "missing-header"),
        ("/usr/bin/ld: cannot find -lsomeqnxlib", "missing-library"),
        ("No CMAKE_C_COMPILER could be found", "cmake-compiler"),
        ("make: command not found", "cmake-generator"),
        ("qcc: unknown target option -Vbadtarget", "qcc-target"),
    ]
    checks = 0
    for text, want in cases:
        assert want in ids(text), f"{want} not in {ids(text)} for: {text}"; checks += 1
    # Regression: shell-exec form and cannot-find form are qcc-missing too.
    for text in ["/bin/sh: qcc: No such file or directory", "cannot find qcc executable"]:
        assert "qcc-missing" in ids(text), f"qcc-missing not in {ids(text)} for: {text}"; checks += 1
    # Regression: negated / unrelated lines must not trigger those rules.
    negatives = [
        ("No server authorization required; sync skipped", "software-center-authorization"),
        ("authorization not required for this repository", "software-center-authorization"),
        ("qcc: error: opening 'main.c': No such file or directory", "qcc-missing"),
        ("remake: command not found", "cmake-generator"),
    ]
    for text, unwanted in negatives:
        assert unwanted not in ids(text), f"{unwanted} wrongly in {ids(text)} for: {text}"; checks += 1
    assert ids("build finished cleanly") == ["unclassified"]; checks += 1
    assert ids("") == ["unclassified"]; checks += 1
    assert ids(None) == ["unclassified"]; checks += 1
    print(f"ok - {checks} doctor cases pass")

if __name__ == "__main__": main()
