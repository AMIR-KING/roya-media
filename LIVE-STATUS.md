# LIVE STATUS — Roya Media 1.2.10.380/vc948

- 2026-12-24 17:22:59 Tehran: app-version.json vc948/1.2.10.380 force:true published (real version only).
- 17:24 Tehran: Amir reported update sheet did not arrive.
- Diagnosis (measured): manifest edge propagation lag. At 17:25 Tehran raw.githubusercontent with app-style cache-bust query still served vc947; Worker + jsDelivr already vc948. By 17:25:48 Tehran all three app sources (Worker /api/rell-version, raw, jsDelivr) returned vc948 with cache-bust; jsDelivr cache purged and re-verified vc948 x3.
- App gate (379): poll every 15s + open/resume/online triggers, cache-bust + no-store fetch, force:true shows sheet; no snooze/shown block for forced offer.
- No fake update, no duplicate FCM resend. Phone proof pending: reopen app, sheet 380 should appear.
