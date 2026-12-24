# LIVE STATUS — Roya Media 1.2.10.380/vc948

- 2026-12-24 17:22:59 Tehran: app-version.json vc948/1.2.10.380 force:true published (real version only).
- 17:24 Tehran: Amir reported update sheet did not arrive.
- Diagnosis (measured): manifest edge propagation lag. At 17:25 Tehran raw.githubusercontent with app-style cache-bust query still served vc947; Worker + jsDelivr already vc948. By 17:25:48 Tehran all three app sources (Worker /api/rell-version, raw, jsDelivr) returned vc948 with cache-bust; jsDelivr cache purged and re-verified vc948 x3.
- App gate (379): poll every 15s + open/resume/online triggers, cache-bust + no-store fetch, force:true shows sheet; no snooze/shown block for forced offer.
- No fake update, no duplicate FCM resend. Phone proof pending: reopen app, sheet 380 should appear.

## 2026-12-24 17:27 Tehran — update download stuck 0% (380)
- Amir: sheet 380 arrived, download stuck 0%.
- Root cause: app download chain first candidate jsDelivr releases/RoyaMedia-1.2.10.380.apk and raw mirror were 404 (mirror APK never uploaded for 378/379/380); Worker /api/rell-apk?v=948 and GitHub release asset were live and SHA-identical.
- Fix live: uploaded releases/RoyaMedia-1.2.10.380.apk (17,038,009 bytes, commit 33233bc), purged jsDelivr; jsDelivr+raw now 206 Range, full jsDelivr download cmp-identical SHA be71bd31...b374. Manifest unchanged vc948 force.
- Amir action: cancel/close sheet, reopen app, tap update again; at ~8.5KB/s 16.2MB takes ~33 min, 1% ≈ 20s.
- Phone proof owed: progress moves past 0% and install completes.

Resend: Amir ordered «شیت آپدیت بفرس» 2026-12-24 17:46 Tehran. Manifest vc948 verified on raw+jsDelivr+Worker, mirror releases/RoyaMedia-1.2.10.380.apk Range 206. First resend attempt 17:48 Tehran returned already_sent (Worker once-per-vc guard). Guard key reset at Amir order; push resent once 17:53 Tehran, response lost in transit but guard push:lastSentVc re-set to 948 after successful FCM topic send (worker code order), so topic message sent:1. No manifest change, no fake version, no channel post.
