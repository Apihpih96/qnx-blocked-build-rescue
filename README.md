# QNX Blocked-Build Rescue

A truthful, host-side preflight for QNX 8.0 builds: a static readiness
checker (Wabi app "QNX Readiness Checker") plus a portable build-log
doctor (`qnx_log_doctor.py`) that explains common QNX/CMake setup failures
in plain language, starting with the failure that actually blocked this
entry.

## Honest status — read this first

- **No genuine QNX 8.0 `qcc` compile or QEMU run is claimed.** The author
  has never recorded one. Nothing in this repo is a QNX build receipt.
- **Real recorded attempt:** on an Ubuntu 24.04.5 x86_64 GitHub Codespace
  (host snapshot observed 2026-11-04), QNX Software Center extracted, but
  syncing the QNX 8.0 repository failed: the server required
  authorization. See `samples/01-real-authorization-summary.log.txt`
  (summary-reconstructed; the original raw output was not preserved).
- **License fact, carefully bounded:** myQNX License Manager listed a
  perpetual non-commercial single-user SDP 8.0 license as deployed
  (observed 2026-11-04). That does **not** confirm Software Center
  repository access — the sync still failed.
- The author is phone-only with no supported QNX host computer; QNX
  Licensing was emailed and had not replied as of the last checks before
  submission. `EVIDENCE.md` tables exactly what is real, illustrative,
  and not claimed.

## What this tool does

`qnx_log_doctor.py` pattern-matches build logs against 9 rules: the
Software Center authorization failure above, plus 8 setup failures from
the checker app (qcc missing, toolchain file missing, QNX_HOST/QNX_TARGET
issues, missing header, missing library, CMake compiler discovery,
CMake generator tool, rejected qcc target option). For each match it
prints the offending lines, a possible cause, and a next check to try.

It is pattern-based only: it never checks your SDK, license, files, or
network, and it never runs a build.

## Quick start (judges: reproduce in under a minute)

Requires Python 3. No QNX install needed for the doctor itself.

```bash
python3 qnx_log_doctor.py samples/01-real-authorization-summary.log.txt
python3 qnx_log_doctor.py samples/02-illustrative-qcc-missing.log.txt
python3 qnx_log_doctor.py samples/03-illustrative-toolchain-path.log.txt
python3 qnx_log_doctor.py samples/04-illustrative-missing-header.log.txt
cat your-real-build.log | python3 qnx_log_doctor.py -
python3 tests/test_doctor.py   # detector regression tests
```

Sample 01 is the real (summary-reconstructed) authorization failure.
Samples 02–04 are invented and labelled illustrative in-file.

## Reproduce the authorization blocker (on an authorized host)

1. Install QNX Software Center on a supported host and sign in with a
   myQNX account holding an SDP 8.0 license.
2. Sync the QNX 8.0 repository. The author's attempt stopped here with a
   server-authorization requirement despite the license showing deployed.
3. If you hit the same wall, work through QNX's four listed causes in
   its technote, "Cannot obtain authorization":
   https://www.qnx.com/developers/docs/qsc/com.qnx.doc.qsc.technotes/topic/obtain_authorization.html
   (suspended account; legacy non-alphanumeric password; stale saved
   password after a change; QSC 1.x capitalization — 1.2.1+ ignores it).

## Intended QNX workflow (author-unverified — labelled as such)

Once SDP 8.0 access is authorized on a supported host, the intended
build for the included hello sample is:

```bash
# Set QNX_HOST / QNX_TARGET from the SDP 8.0 environment scripts first.
qcc -V            # note the exact compiler variants your install lists
cmake -S . -B build_qnx -DCMAKE_TOOLCHAIN_FILE=qnx.toolchain.cmake
cmake --build build_qnx
```

`qnx.toolchain.cmake` is an illustrative template using
`$ENV{QNX_HOST}` / `$ENV{QNX_TARGET}`; verify compiler names and `-V`
targets against your install's `qcc -V` before trusting it. The author
has **not** run this workflow to a successful QNX build. QEMU/QSTI
run steps are likewise not claimed; the checker profile only recorded
"QEMU x86_64 (basic KVM smoke only)" as an intended target.

## Files

- `qnx_log_doctor.py` — the log doctor (9 rules, CLI + importable `analyze`)
- `qnx_readiness_checker` (Wabi app, not included in this repo) — static preflight UI this CLI ports
- `samples/` — 01 real-attempt summary, 02–04 illustrative logs
- `main.c`, `CMakeLists.txt`, `qnx.toolchain.cmake` — illustrative hello
- `tests/test_doctor.py` — detector tests
- `EVIDENCE.md` — real vs illustrative vs not-claimed table
- `DEMO_SCRIPT.md`, `DEVPOST_ENTRY.md` — demo script and copy-ready entry

## License

MIT — see `LICENSE`. QNX, SDP, qcc and related marks belong to their
owners; this is an independent host tool, not a QNX product.
