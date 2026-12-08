#!/usr/bin/env python3
"""Roya Media 1.2.10.17 (code 159) — ITEM #267 safe fixes (part 2).

Fix A — setUpdateMeta missing @JavascriptInterface:
  The method existed with a correct body but no annotation, so WebView never
  exposed it and nbSetUpdateMeta() was a silent no-op. Adding the annotation
  (same as every other bridge method).

Fix B — ShareApp copy logic inverted:
  `if-eqz v8, :cond_4` skipped the copy when sameSize() was FALSE (dest
  missing/different) and copied only when the file already matched. First
  share therefore shared a non-existent file (chooser opened, 'ok' reported,
  receiver got FileNotFoundException). Flip to `if-nez` so the copy runs
  exactly when the cached file is missing or different.

Fix C — listBrowsers returns "[]" on API 30+:
  The query intent had ACTION_VIEW + http but no CATEGORY_BROWSABLE, while
  both <intent> entries in the Manifest <queries> block require
  VIEW + BROWSABLE + http/https. PackageManager visibility filtering then
  drops every browser. Add addCategory(BROWSABLE) (openInBrowser already
  does this correctly).

Fix D — lockOrientation(false) was a no-op:
  The false branch jumped straight to return without setRequestedOrientation.
  Unlock now with SCREEN_ORIENTATION_USER (2), the same value the app's
  setPlayerOrientation("user") uses.
"""
BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10"
NB = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge.smali"
MA = BASE + "/smali/com/RoyaMedia/android/MainActivity.smali"
SH = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge$ShareApp.smali"

def patch(path, old, new, expect=1):
    s = open(path, encoding="utf-8").read()
    n = s.count(old)
    assert n == expect, f"{path}: expected {expect} x {old[:70]!r}, found {n}"
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print(f"patched {path.split('/')[-1]}")

# A: setUpdateMeta annotation
patch(NB,
    ".method public setUpdateMeta(Ljava/lang/String;J)V\n    .locals 1\n",
    ".method public setUpdateMeta(Ljava/lang/String;J)V\n    .locals 1\n    .annotation runtime Landroid/webkit/JavascriptInterface;\n    .end annotation\n")

# B: ShareApp copy branch
patch(SH,
    "    if-eqz v8, :cond_4\n",
    "    if-nez v8, :cond_4\n")

# C: listBrowsers BROWSABLE
patch(NB,
    '    invoke-direct {v0, v1, v2}, Landroid/content/Intent;-><init>(Ljava/lang/String;Landroid/net/Uri;)V\n'
    '    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;\n'
    '    invoke-virtual {v1}, Lcom/RoyaMedia/android/MainActivity;->getPackageManager()Landroid/content/pm/PackageManager;\n',
    '    invoke-direct {v0, v1, v2}, Landroid/content/Intent;-><init>(Ljava/lang/String;Landroid/net/Uri;)V\n'
    '    const-string v1, "android.intent.category.BROWSABLE"\n'
    '    invoke-virtual {v0, v1}, Landroid/content/Intent;->addCategory(Ljava/lang/String;)Landroid/content/Intent;\n'
    '    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;\n'
    '    invoke-virtual {v1}, Lcom/RoyaMedia/android/MainActivity;->getPackageManager()Landroid/content/pm/PackageManager;\n')

# D: lockOrientation(false) unlock (anchored on the method header + tail)
patch(MA,
    ".method public lockOrientation(Z)V\n"
    "    .locals 3\n"
    "    :try_start_0\n"
    "    if-eqz p1, :cond_3\n",
    ".method public lockOrientation(Z)V\n"
    "    .locals 3\n"
    "    :try_start_0\n"
    "    if-eqz p1, :cond_unlock\n")
patch(MA,
    "    invoke-virtual {p0, v1}, Lcom/RoyaMedia/android/MainActivity;->setRequestedOrientation(I)V\n"
    "    :try_end_0\n"
    "    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0\n"
    "    goto :goto_1\n"
    "    :catch_0\n"
    "    move-exception v0\n"
    "    :cond_3\n"
    "    :goto_1\n"
    "    return-void\n"
    ".end method",
    "    invoke-virtual {p0, v1}, Lcom/RoyaMedia/android/MainActivity;->setRequestedOrientation(I)V\n"
    "    :try_end_0\n"
    "    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0\n"
    "    goto :goto_1\n"
    "    :cond_unlock\n"
    "    const/4 v1, 0x2\n"
    "    invoke-virtual {p0, v1}, Lcom/RoyaMedia/android/MainActivity;->setRequestedOrientation(I)V\n"
    "    goto :goto_1\n"
    "    :catch_0\n"
    "    move-exception v0\n"
    "    :cond_3\n"
    "    :goto_1\n"
    "    return-void\n"
    ".end method")

print("all safe fixes OK")
