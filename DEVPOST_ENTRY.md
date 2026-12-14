# Devpost entry — copy-ready fields (placeholders to fill at submit time)

**Project title:** QNX Blocked-Build Rescue

**Category:** Best Developer Tooling & Host Tools

**Tagline:** A truthful QNX 8.0 build preflight that diagnoses the setup failures that block first builds — starting with the Software Center authorization wall that blocked this entry.

**Repo URL:** https://github.com/Apihpih96/qnx-blocked-build-rescue
**Demo video URL (under 3 min):** <PASTE_UNLISTED_YOUTUBE_URL>

## What it does
QNX Blocked-Build Rescue is a host-side preflight for QNX 8.0 development:
a static readiness checker plus a portable build-log doctor that matches
qcc/CMake logs against 9 known setup failures and explains a possible
cause and next check for each — Software Center authorization, missing
qcc, missing CMake toolchain file, QNX_HOST/QNX_TARGET problems, missing
headers/libraries, CMake compiler/generator failures, and rejected qcc
target options.

## The real story it starts from
The author's genuine attempt (Ubuntu 24.04.5 Codespace, snapshot observed
2026-11-04) hit a server-authorization requirement when Software Center
tried to sync the QNX 8.0 repository, even though myQNX License Manager
listed a perpetual non-commercial SDP 8.0 license as deployed. The raw
sync output was not preserved, so the repo's sample 01 is explicitly a
summary-reconstructed restatement of the recorded result — not a verbatim
capture. The doctor's first rule encodes QNX's own technote causes for
this error.

## Honesty boundaries (also in EVIDENCE.md)
- No genuine QNX 8.0 qcc compile or QEMU run is claimed; none was recorded.
- Samples 02–04 are invented and labelled illustrative in-file.
- main.c / CMakeLists.txt / qnx.toolchain.cmake are an illustrative hello
  and template, marked author-unverified.
- The tool is pattern-based: no SDK, license, file, network, or build check.

## How to run / reproduce
```bash
python3 qnx_log_doctor.py samples/01-real-authorization-summary.log.txt
python3 qnx_log_doctor.py samples/02-illustrative-qcc-missing.log.txt
cat your-build.log | python3 qnx_log_doctor.py -
python3 tests/test_doctor.py
```
Full reproduce steps, including the Software Center authorization path
and the intended (author-unverified) qcc/CMake workflow, are in README.md.

## Built with
Python 3 (doctor CLI), TypeScript/React (QNX Readiness Checker Wabi app),
CMake sample project.

## License
MIT (see LICENSE). Independent tool; not a QNX/BlackBerry product.
