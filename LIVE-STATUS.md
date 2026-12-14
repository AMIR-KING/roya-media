# Roya Media - LIVE STATUS

## mg853: 1.2.10.155/vc590 VerifyError fix + fake 1.2.10.156/vc591

- Stage: 155/vc590 built, all gates PASS (mergetype 0, register/iface/invoke/wide 0 FAIL, dexgate same 3 false as phone-proven 151), publishing 155
- Fix: verifyUpdateApk v2 Boolean overwrote SHA String -> move-result v6,
  candidate rotation on bad-*, EOF next-candidate, single-flight,
  RoyaUpdate log chip + native logs in app log, perm button text.
