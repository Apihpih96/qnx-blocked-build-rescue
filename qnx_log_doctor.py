#!/usr/bin/env python3
"""QNX build-log doctor: pattern-based diagnosis for QNX 8.0 setup logs.

Ported from the QNX Readiness Checker rules, plus one rule for the
recorded Software Center server-authorization failure. Pattern matching
only: this tool never checks the SDK, licensing, files, or network.
"""
import re, sys
from pathlib import Path

RULES = [
 ("software-center-authorization", "QNX Software Center authorization",
  r"(cannot obtain authorization|server authorization|requires? server authorization|authorization.*(?:required|failed|denied|error)|(?:required|failed|denied).*authorization)",
  "Software Center could not authorize the repository sync. A deployed myQNX license does not by itself confirm repository access.",
  "Work through QNX's four listed causes: suspended myQNX account; legacy password with non-alphanumeric characters (change to letters/numbers); stale saved Software Center password; credential capitalization in QSC 1.x (use 1.2.1+). Guide: https://www.qnx.com/developers/docs/qsc/com.qnx.doc.qsc.technotes/topic/obtain_authorization.html"),
 ("qcc-missing", "QNX compiler not found",
  r"((?:qcc|q\+\+)\s*:\s*(?:command not found|not found|no such file or directory)|'(?:qcc|q\+\+)' is not recognized|cannot find (?:the )?(?:qcc|q\+\+)(?:\s|$)|(?:^|\s)(?:qcc|q\+\+) (?:executable )?(?:is )?(?:not found|cannot be found))",
  "The shell or CMake cannot locate qcc; the SDK may be absent, its environment may not be set up, or the configured compiler path may be wrong.",
  "On a supported host, confirm SDP 8.0 is installed and authorized, set up its documented environment, then check `qcc -V` and the compiler path CMake uses."),
 ("toolchain-file", "CMake toolchain file missing",
  r"(toolchain file.*(?:not found|does not exist|no such file)|(?:cannot|could not) find.*toolchain|CMAKE_TOOLCHAIN_FILE.*(?:not found|does not exist|no such file))",
  "CMake was given a toolchain-file path it could not open.",
  "Check the path and spelling; point CMAKE_TOOLCHAIN_FILE at the actual QNX toolchain file, then configure a fresh build directory."),
 ("qnx-env", "QNX environment path issue",
  r"(QNX_(?:HOST|TARGET).*(?:not set|undefined|empty|does not exist|no such file)|(?:not set|undefined).*(?:QNX_HOST|QNX_TARGET))",
  "The build references QNX_HOST or QNX_TARGET, but the reported environment value is missing or unusable.",
  "Use the paths from the installed SDP 8.0 environment and confirm those directories exist on the build host; do not substitute sample paths."),
 ("missing-header", "Header not found",
  r"((?:fatal error:|error:).*(?:\.h|\.hpp|header).*(?:no such file or directory|file not found)|(?:no such file or directory|file not found).*\.(?:h|hpp))",
  "A required header was not found. The cause may be a typo, include path, or missing target SDK component.",
  "Check the first missing header name and include path; for QNX headers, verify it exists under QNX_TARGET rather than adding a host-system include path."),
 ("missing-library", "Linker cannot find a library",
  r"((?:cannot find|unable to find|not found).*?-l[\w.+-]+|(?:ld|linker):.*(?:cannot find|not found).*?(?:\.a|\.so|library)|library.*(?:not found|cannot be found))",
  "The linker could not resolve a requested library; a target/architecture mismatch or search-path issue is possible.",
  "Check the library name, target architecture, and QNX target-library search paths; confirm the library belongs to the installed SDP. Avoid linking a host library into the QNX target."),
 ("cmake-compiler", "CMake could not identify a compiler",
  r"(No CMAKE_(?:C|CXX)_COMPILER could be found|CMAKE_(?:C|CXX)_COMPILER not set|CMAKE_(?:C|CXX)_COMPILER.*(?:not set|not found|is not a full path)|compiler identification is unknown|C compiler cannot compile a simple test)",
  "CMake did not complete compiler discovery or its test compile. A missing compiler, toolchain setting, or earlier SDK error may be responsible.",
  "Read the earliest error in the configure output, verify the QNX compiler and toolchain file, then retry configuration in a clean build directory after correcting the cause."),
 ("cmake-generator", "CMake build tool unavailable",
  r"(CMAKE_MAKE_PROGRAM is not set|could not find (?:the )?(?:make|ninja)(?:\b| )|\bninja\s*:.*not found|\bmake\s*:.*not found)",
  "The selected CMake generator cannot locate its build program.",
  "Install or select the build tool required by the chosen generator, then rerun CMake configuration; this is separate from QNX SDK authorization."),
 ("qcc-target", "Compiler target option rejected",
  r"(qcc.*(?:unknown|invalid|unsupported).*(?:target|gcc_nto)|(?:unknown|invalid|unsupported) target.*(?:qcc|gcc_nto))",
  "The compiler rejected a target option or target name; availability depends on the installed SDP and target architecture.",
  "Check the exact target spelling against the installed SDP 8.0 compiler documentation and available `qcc -V` variants."),
]

_AUTH_NEGATED = re.compile(r"(authorization\b[^.]*\bnot required|\bnot required\b[^.]*authorization|\bno\b[^.]*\bauthorization required|without (?:server )?authorization)", re.I)

def analyze(text):
    if text is None:
        text = ""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    out = []
    for rid, title, pat, cause, fix in RULES:
        hits = [ln for ln in lines if re.search(pat, ln, re.I)][:2]
        if rid == "software-center-authorization":
            hits = [ln for ln in hits if not _AUTH_NEGATED.search(ln)]
        if hits:
            out.append({"id": rid, "title": title, "lines": hits, "cause": cause, "fix": fix})
    if out:
        return out
    first = next((ln for ln in lines if re.search(r"(error|failed|fatal|undefined reference|no such file)", ln, re.I)), None)
    return [{"id": "unclassified",
             "title": "Unclassified build error" if first else "No recognizable error found",
             "lines": [first] if first else [],
             "cause": ("This message did not match a known rule. The first compiler error is often more useful than later make/CMake failure lines." if first else "No supported error pattern was recognized in this text."),
             "fix": "Check the earliest diagnostic and surrounding lines, then rerun the same build with verbose output. Pattern-based suggestions are not a diagnosis of the machine or SDK."}]

def _report(name, text):
    print(f"# QNX log doctor — {name}")
    print("Pattern review only. No SDK, licensing, build, or network check ran.\n")
    for r in analyze(text):
        print(f"## {r['title']} [{r['id']}]")
        for ln in r["lines"]:
            print(f"    {ln}")
        print(f"Possible cause: {r['cause']}")
        print(f"Try: {r['fix']}\n")

def main(argv):
    inputs = list(argv) if argv else ["-"]
    status = 0
    stdin_text = None
    for name in inputs:
        if name == "-":
            if stdin_text is None:
                stdin_text = sys.stdin.read()
            _report("stdin", stdin_text)
        else:
            try:
                text = Path(name).read_text(errors="replace")
            except OSError as e:
                print(f"cannot read {name}: {e}", file=sys.stderr); status = 1; continue
            _report(name, text)
    return status

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
