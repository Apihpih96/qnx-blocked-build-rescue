# Evidence table — what is real, illustrative, and not claimed

| Item | Status | Source / note |
|---|---|---|
| Ubuntu 24.04.5 x86_64 Codespace host, snapshot observed 2026-11-04 | Recorded (checker profile) | QNX Readiness Checker saved profile; host values now stale snapshots, not live-verified |
| QEMU 8.2.2 last observed 2026-11-04; intended target "QEMU x86_64 (basic KVM smoke only)" | Recorded as intended/observed | Checker profile; no QEMU run claimed |
| QNX Software Center extracted in Codespace | Recorded attempt | Earlier browser/Codespace evidence in checker app text |
| QNX 8.0 repository sync failed: server authorization required | Recorded attempt (summary only) | Checker app BLOCKED banner; original raw log NOT preserved — sample 01 is summary-reconstructed |
| myQNX license listed deployed: perpetual non-commercial single-user SDP 8.0 (observed 2026-11-04) | Recorded observation | License Manager listing; does not confirm Software Center access |
| QNX Licensing emailed (follow-up Nov 25 re Codespaces support, authorization error, prize eligibility); no reply found in checks through Dec 14 | Recorded | Gmail searches; absence is as-of those checks only |
| Checker static checks: 2 ready / 4 attention; 0 build proofs recorded | Recorded checker state | /profile, /checks, /buildProofs at package build time |
| Samples 02–04 (qcc missing, toolchain path, missing header) | Illustrative / invented | Labelled in-file; detector demos only |
| Doctor rules text (8 ported from app + 1 authorization rule from QNX technote) | Implemented and tested | qnx_log_doctor.py; tests/test_doctor.py (18 checks) |
| main.c, CMakeLists.txt, qnx.toolchain.cmake hello/template | Illustrative, author-unverified | Never compiled for QNX by the author |
| Genuine QNX 8.0 qcc build; QEMU/QSTI boot/run | NOT CLAIMED — never recorded | The BLOCKED status in the checker says exactly this |
| Submission deadline Dec 15, 2026 2:00 PM ET = Dec 16, 2026 03:00 MYT | Confirmed | Devpost email screenshot; late submissions not accepted |
