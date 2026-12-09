# Roya Media — LIVE STATUS (1.2.10.33-test / vc176)

> Test build only — NOT published to `latest`. Updated live during the build.

| Time (Tehran) | Stage |
|---|---|
| 17:25 | Build started — fresh tree work-1210-193 (copy of .31-test reference tree) |
| 17:25–18:05 | All 16 preps merged: #314, #315/#318, #316, #317, #319, #320, #321+accordion, #322, #323, #324, #325, #326, #327, #328, #329, #330 |
| 18:09 | ✅ APK built — 17,094,429 bytes, SHA-256 `5ed6d3ce…`, badging 175 / 1.2.10.32-test, V2+V3 signed, unzip clean |
| 18:15 | ✅ Shipped-APK proof — HTML SHA matches merged tree; all ITEM + native markers present |
| 18:20 | ✅ DEXGATE — 56 OK / 2 WARN / 5 FAIL-methods, all 7 flagged invokes verified false positives against source (branch/catch staleness); no real VerifyError issue |
| 18:26 | ✅ Launch-clean — APP_VER 175, Home renders, 0 page errors |
| 18:40 | ✅ Probes — 257 PASS, 251 same 20 baseline errors; #314 23/23, #315 46/46, #316 26/26, #317 27/27, #319 ALL PASS, #320 38/38, #321 50/50, #322 18/18, #323 44/44, #324 25/25, #325 28/28, #326 35/35, #327 35/35, #328 45/45, #329 46/46, #330 33/33 |
| 18:40 | ⚠️ #321-accordion win section — probe's window target no longer opens online content under #330 (online = fullscreen now); accordion itself proven working in card + fullscreen (350ms, 60ms stagger) |
| 18:47 | ✅ DELIVERED — test APK + merged HTML + MainActivity.smali links sent to user |
| 18:48 | 🚨 CRASH ON LAUNCH on user's phone — VerifyError: `ImgCache.commitTemp`, register v1 Long (High Half) but expected Long (Low Half); app cannot start |
| 18:52 | 🔍 Root cause confirmed by dexdump of shipped APK — `commitTemp`: file length loaded with `move-result-wide v1`, then `sget-wide v0, sTotalBytes` overwrites v1 as the HIGH half, then `sub-long/2addr p2, v1` uses it as a LOW half (dex offset 0x0019) |
| 18:55 | 🔧 Fix — `sub-long/2addr p2, v1` moved BEFORE `sget-wide v0` (while v1 still holds the length), in build tree + #319 prep script; every other ImgCache method hand-audited clean |
| 19:00 | 🛡️ New gate `widegate.py` — CFG wide-pair check over all 78 changed methods: broken dex FAILs exactly on `commitTemp` 0x0019; 4 gate modelling gaps found + fixed on the way (`const-wide/16`, `goto` targets, multi-handler catches, high-half reuse) |
| 19:06 | ✅ REBUILT same version 1.2.10.32-test / vc175 — 17,094,429 bytes, SHA-256 `056330c1…`, badging 175, V2+V3 signed, unzip clean |
| 19:08 | ✅ Re-verified — widegate 78/78 OK (0 FAIL, 0 WARN), DEXGATE same 56/2/5 (known false positives), launch-clean APP_VER 175 + 0 page errors, probe-257 PASS, probe-251 same 20 baseline, #319 ALL PASS, fresh-decode proof (HTML SHA matches, fix present in shipped smali) |
| 19:10 | ✅ FIXED + DELIVERED — fixed test APK + merged HTML + MainActivity.smali links sent to user |
| 19:15 | 🐛 #331 reported — trailer tap rotates the whole page before the trailer is ready (user video); 19:17 scope extended to online playback too — a REGRESSION in .32-test |
| 19:21 | 🐛 #333 reported — Downloads card stretches/jumps on every progress tick (speed/ETA rows appear/disappear) |
| 19:25 | #334 ordered — remove the system splash logo (double logo on launch) |
| 19:38 | 🐛 #336 reported — posters reload from scratch on every app entry |
| 19:47–19:48 | #340 ordered — remove 3 Settings texts + the whole «حالت کم‌مصرف» card |
| 20:05 | 🔧 Fix batch applied in fresh tree work-1210-195 (fresh decode of the fixed APK) — #331 portrait-first prep, rotate/launch only on playback start; #333 speed/ETA rows always rendered while active; #334 transparent system splash + instant exit listener, HTML logo opaque from frame 1; #336 already-painted guard + rail warm + curtain-once-per-install + native host canonicalisation; #340 three texts + low-data card removed (behaviour kept) |
| 20:05 | ✅ Probes — 331 15/15, 333 12/12, 334 22/22, 336 21/21 (entry 2: ZERO poster network fetches), 340 25/25; 257 PASS, 251 same 20 baseline |
| 20:05 | ✅ REBUILT same version 1.2.10.32-test / vc175 — 17,098,600 bytes, SHA-256 `16719471…`, badging 175, V2+V3 signed, unzip clean |
| 20:05 | ✅ Re-verified — widegate 79/79 OK (0 FAIL, 0 WARN), DEXGATE 57/2/5 (same known false positives), shipped HTML byte-identical to tree, #319 probe all pass except A22 (HTML differs from .31-test — expected) |
| 20:10 | ✅ FIXED + DELIVERED — new test APK + merged HTML + MainActivity.smali links sent to user |

| 20:13 | 🚨 CRASH ON LAUNCH on user's phone — `IncompatibleClassChangeError: Found interface android.window.SplashScreen, but class was expected` at MainActivity.onCreate:2038; app cannot start (user: «نمیشه هر بار کرش کنه») |
| 20:15 | 🔍 Root cause confirmed in shipped smali — #334's new `MainActivity$SplashExitListener` calls `setOnExitAnimationListener` with `invoke-virtual`, but `android.window.SplashScreen` is an INTERFACE (Android 12+), not a class; ART throws exactly this error. The dexdump gate MISSED it — it checks invoke object-register types, not invoke-virtual-vs-interface correctness |
| 20:16 | 🔧 Fix — ONE instruction in fresh tree work-1210-201 (fresh decode of the shipped APK, SHA verified `16719471…`): `invoke-virtual` → `invoke-interface` on the `setOnExitAnimationListener` call; listener kept, rest of #334 untouched. NEW gate `ifacegate.py` — invoke-kind vs class/interface check (184,079 invokes scanned; negative control flags exactly the crash on the broken dex, 0 FAIL on the fixed dex) |
| 20:20 | ✅ REBUILT same version 1.2.10.32-test / vc175 — 17,098,600 bytes, SHA-256 `e25d537a…`, badging 175, V2+V3 signed, unzip clean |
| 20:26 | ✅ Re-verified on the SHIPPED APK — dexdump of shipped dex confirms `invoke-interface` (opcode 0x72) in `onCreate`; DEXGATE 57/2/5 (same 5 known false positives), widegate 79/79 OK, ifacegate 0 FAIL; probes 331 15/15, 333 12/12, 334 22/22, 336 21/21 (entry 2: ZERO poster network fetches), 340 25/25; 257 PASS, 251 same 20 baseline; shipped HTML byte-identical to tree (SHA `d6c493e0…`) |
| 20:27 | ✅ FIXED + DELIVERED — new test APK + merged HTML + MainActivity.smali links sent to user |


| 20:29 | 🚨 CRASH ON LAUNCH on user's phone — `AbstractMethodError: abstract method "void android.window.SplashScreen$OnExitAnimationListener.onSplashScreenExit(android.window.SplashScreenView)"` on receiver `MainActivity$SplashExitListener` at SplashScreenManagerGlobal.dispatchOnExitAnimation:271; the invoke-interface fix worked (onCreate passed) — the crash moved to the exit dispatch |
| 20:32 | 🔍 Root cause confirmed in shipped smali — the hand-written listener defines `onSplashScreenExit(Landroid/window/SplashScreenViewProvider;)V` (WRONG parameter type); the interface requires `SplashScreenView`. The class never implemented the interface method, so ART throws AbstractMethodError when the framework dispatches the exit animation |
| 20:33 | 🔧 Fix — LISTENER REMOVED ENTIRELY (fix #343, fresh tree work-1210-202, fresh decode of the shipped APK, SHA verified `e25d537a…`): `MainActivity$SplashExitListener.smali` deleted + the `setOnExitAnimationListener` registration removed from `onCreate`; exit animation back to the system default. Rest of #334 kept (transparent splash icon, themed bg, HTML logo opaque from frame 1). Two crashes from the same hand-written class is enough — no third repair attempt |
| 20:35 | ✅ REBUILT same version 1.2.10.32-test / vc175 — 17,094,504 bytes, SHA-256 `227f7104…`, badging 175, V2+V3 signed, unzip clean |
| 20:39 | ✅ Re-verified on the SHIPPED APK — `SplashExitListener` ABSENT from shipped dex + smali (0 references), no `setOnExitAnimationListener` call remains; DEXGATE 56/2/5 (same 5 known false positives) + 1 MISSING (the deleted listener — expected), widegate 78/0/0 + 1 MISSING (same), ifacegate 0 FAIL; probes 331 15/15, 333 12/12, 334 22/22 ADAPTED (remaining #334 behavior only), 336 ALL PASS (entry 2: ZERO poster network fetches), 340 ALL PASS; 257 PASS, 251 same 20 baseline; shipped HTML byte-identical to tree (SHA `d6c493e0…`) |
| 20:41 | ✅ FIXED + DELIVERED — new test APK + merged HTML + MainActivity.smali links sent to user |

**Next:** user tests on his phone — FIRST: the app must LAUNCH with no crash and ONE logo; then trailer/online tap (no rotation flicker before playback), Downloads card steady height, posters instant on 2nd entry; report each item's result (works / broken) for the next build.

| 20:44 | 🆕 User ordered the NEW test version («نسخه جدید رو بساز») — 1.2.10.33-test / vc176 |
| 20:47 | 🔧 Build started — fresh tree work-1210-203 (fresh decode of the crash-fixed .32-test APK, SHA verified `227f7104…`, HTML `d6c493e0…`, SplashExitListener absent) |
| 20:48 | ✅ All 6 preps merged: #332 sheet removed, #337 share card (QR + real gallery save/share), #335 seasons Neon, #338 downloads Neon + top gradient bar removed, #339 buttons Neon one-card, #341 Neon border on all cards — merged HTML SHA `4efad880…`, node --check 8/8 |
| 20:49 | 🔨 Building — apktool + zipalign + sign (same keystore) |
| 20:50 | 🚨 First build FAILED — apktool: `MainActivity.smali[3499,78] Error for input '/'` — the #337 native patch inserted a C-style `/* */` comment into smali (smali accepts only `#` comments). Fixed in the merged tree only (comment → `#` lines); the prep script in work-1210-194 still has it — fix before any re-apply |
| 20:52 | 🐛 REAL BUG found by DEXGATE review — #337 deep-link block: `if-eqz v2, :cond_dl_done` after `String.isEmpty()` is INVERTED (skips handling for every VALID id, falls through only for EMPTY ids) → QR scan would NEVER have opened the title. Fixed: `if-nez v2, :cond_dl_done`; verified in the SHIPPED APK's re-decoded smali. The #337 probe only checks the block's presence, never the branch logic |
| 20:54 | ✅ REBUILT 1.2.10.33-test / vc176 — 17,114,984 bytes, SHA-256 `1f69c9c0…`, badging 176, V2+V3 signed, unzip clean (zipalign refused the stale `-aligned.apk` on the first re-run — old outputs must be deleted first) |
| 20:56 | ✅ Verified on the SHIPPED APK — HTML byte-identical to tree (`4efad880…`); manifest: 1 intentional `queries` (VIEW/BROWSABLE), `royamedia` scheme; `saveShareCardImage` + `shareImage` present, `SplashExitListener` ABSENT; DEXGATE 58/2/6 (5 known false positives + `handlePushShowUpdate` verified false positive — v0 reassigned by `move-result-object` from `getIntent()` before use) + 1 MISSING (deleted listener); widegate 81/0/0 + 1 MISSING; ifacegate 184,151 invokes, 0 FAIL |
| 20:58 | ✅ Probes on the merged build — 332 19/19, 335 17/17, 338 42/42, 257 PASS, 251 same 20 baseline; 337 34/37 (3 static-diff fails vs stale 193 base only — label renames + the `#` comment; re-verified TRUE vs the 202 merge base); 339 25/31 (6 probe artifacts of the merge — #332 present by design, `#dlConfirm` element removed so the probe reads null); 341 20/22 (2 fails expect #335/#338/#339 absent — on the merged build those sections keep their OWN frames, neither is `neonPulse341`) |
| 21:00 | ✅ DELIVERED — test APK + merged HTML + MainActivity.smali links sent to user |
| 21:32–21:47 | 🐛 7 bugs reported while testing .33-test: #343 share tap dims the whole page, no sheet; #344 trailer/online playback very slow; #346 delete row-1 «دانلود»; #347 delete the green download capsule; #348 back from detail while downloading must NOT go to Downloads; #349 update card Neon + version shows old `test-1.2.10.32`; #352 colored halo behind the list posters |
| 21:50–22:05 | 🔧 REBUILD started — fresh tree work-1210-205 (fresh decode of the shipped .33-test APK, SHA verified `1f69c9c0…`) — same version 1.2.10.33-test / vc176, test build only, never `latest` |
| 21:55 | 🔍 #343 root cause (measured): `#scSheet` had no z-index (`auto`) so its own scrim (z-89) painted over it + the ✕ was 0×0 — the card rendered UNDER the dim. Slow network was NOT the hang (poster fallback renders in 685 ms) |
| 21:58 | 🔍 #344 root cause (measured): trailer native ExoPlayer gated behind WebView `playing` (#331 side effect — on a stalled link `playing` never fires, native never tried); online fallback retried the same heavy URL 3×, never stepping down the quality ladder |
| 22:05 | ✅ All 7 patches merged: #343 (sheet z-90, 48px ✕, scrim tap-to-close, 8s watchdog), #344 (5s trailer stall rescue → native once, online retry steps down to a lower quality / other host), #346 row-1 «دانلود» removed, #347 capsule removed, #348 back → Home while downloading, #349 update-card Neon + `APP_VER` 176 / `1.2.10.33-test`, #352 halo removed from list posters (border kept) — merged HTML SHA `ff773d85…`, node --check 8/8 |
| 22:05–22:25 | ✅ Probes on the merged build — 343 21/21, 344 18/18, 346 11/11, 347 8/8, 348 8/8, 349 10/10, 352 14/14, 335 17/17, 257 PASS, 251 same 20 baseline (identical fail sets); 332 17/19, 338 40/42, 339 22/31, 341 18/22 — every remaining failure is by-design (#346 button deleted / #352 glow deleted) or a pre-existing merge artifact (337 33/37: fresh-decode label/attribute-order diffs vs the old 193 base; substance re-verified by grep — methods present, deep-link `if-nez` fix present, `royamedia` filter present) |
| 22:31 | ✅ REBUILT same version 1.2.10.33-test / vc176 — 17,114,984 bytes, SHA-256 `e26852e4…`, badging 176, V2+V3 signed, unzip clean |
| 22:35 | ✅ Verified on the SHIPPED APK — HTML byte-identical to tree (`ff773d85…`); manifest: 1 intentional `queries` (VIEW/BROWSABLE), `royamedia` scheme; DEXGATE 58/2/6 (same 6 known false positives) + 1 MISSING (deleted listener); widegate 81/0/0 + 1 MISSING; ifacegate 184,151 invokes, 0 FAIL |
| 22:40 | ✅ DELIVERED — rebuilt test APK + merged HTML + MainActivity.smali links sent to user |

**Next:** user tests the REBUILD on his phone — share tap opens the sheet (page never stuck dimmed); trailer starts via native on a stalled link, online steps down to 480p; row-1 «دانلود» gone with full-width «پخش آنلاین»; capsule gone; back from detail while downloading lands on Home; update card Neon + version shows `1.2.10.33-test`; list posters keep the 2px Neon border with NO halo. Honest limit: #344 cannot make the pipe itself faster — the real cure for slow playback is still removing Roya from the VPN split-tunnel exclusion (unchosen).
