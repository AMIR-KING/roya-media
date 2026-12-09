# Roya Media — LIVE STATUS (1.2.10.32-test / vc175)

> Test build only — NOT published to `latest`. Updated live during the build.

| Time (Tehran) | Stage |
|---|---|
| 17:25 | Build started — fresh tree work-1210-193 (copy of .31-test reference tree) |
| 17:25–18:05 | All 16 preps merged: #314, #315/#318, #316, #317, #319, #320, #321+accordion, #322, #323, #324, #325, #326, #327, #328, #329, #330 |
| 18:09 | ✅ APK built — 17,094,429 bytes, SHA-256 `5ed6d3ce…`, badging 175 / 1.2.10.32-test, V2+V3 signed, unzip clean |
| 18:15 | ✅ Shipped-APK proof — HTML SHA matches merged tree; all ITEM + native markers present |
| 18:20 | ✅ DEXGATE — 56 OK / 2 WARN / 5 FAIL-methods, all 7 flagged invokes verified false positives against source (branch/catch staleness); no real VerifyError issue |
| 18:26 | 🔄 Probes running — probe-257 PASS, probe-251 same 20 baseline errors; per-prep: #316 26/26, #317 27/27, #320 38/38, #326 35/35 PASS so far |

**Next:** finish per-prep probes → upload APK + merged HTML + MainActivity.smali links → deliver test build to user.
