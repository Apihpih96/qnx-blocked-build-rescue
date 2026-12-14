# Demo script — QNX Blocked-Build Rescue (under 3 minutes)

Record the QNX Readiness Checker app + a terminal running the doctor.
Say the honest-status lines out loud; do not imply a QNX build ran.

## Shot list / voiceover (copy-ready)

**0:00–0:25 — The real blocker**
Show the checker's BLOCKED banner.
> "My QNX entry got stuck before a single line of C could compile. On an Ubuntu Codespace, Software Center tried to sync the QNX 8.0 repository and stopped: server authorization required — even though myQNX showed the SDP 8.0 license deployed. So I built the tool I needed: a rescue preflight that turns that wall, and the next common setup failures, into plain next steps."

**0:25–1:05 — The real failure, diagnosed**
Terminal: `python3 qnx_log_doctor.py samples/01-real-authorization-summary.log.txt`
> "Sample one is my real attempt, summary-reconstructed — the raw output was not preserved, and I label it that way. The doctor names the authorization rule and walks QNX's own four causes from its technote."

**1:05–1:50 — Illustrative failures**
Run samples 02, 03, 04 in turn.
> "These three are invented and labelled illustrative: qcc not found, a missing CMake toolchain file, a missing target header. Each gets a cause and a concrete check — this is pattern review only, it never touches an SDK."

**1:50–2:30 — The static checker**
Show Project inputs -> Run static preflight; the CMake before/after sample.
> "The app version checks declared setup — QNX_HOST, QNX_TARGET, compiler, toolchain file — and says BLOCKED for genuine build evidence until a real qcc and QEMU run exists. No fake success anywhere."

**2:30–2:55 — Close honestly**
Show `python3 tests/test_doctor.py` passing, then EVIDENCE.md.
> "Eighteen detector checks, an evidence table that separates real, illustrative, and not-claimed — and reproduce steps any judge can run tonight. Blocked is a status, not a dead end. That's the rescue."

## Recording checklist
- [ ] Under 3:00 total; unlisted/private YouTube before submitting
- [ ] Sample 01 called "real attempt, summary-reconstructed" on screen/voice
- [ ] Samples 02–04 called illustrative
- [ ] No frame claims a compiled QNX binary or QEMU boot
- [ ] Repo URL and video URL pasted into DEVPOST_ENTRY placeholders
