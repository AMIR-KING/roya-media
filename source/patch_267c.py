#!/usr/bin/env python3
"""Roya Media 1.2.10.17 — ITEM #267 fixes C + D (C/D anchors fixed for blank lines).

Fix C — listBrowsers returns "[]" on API 30+:
  Add CATEGORY_BROWSABLE to the query intent so it matches the Manifest
  <queries> block (VIEW + BROWSABLE + http/https).
Fix D — lockOrientation(false) unlock with SCREEN_ORIENTATION_USER (2).
"""
BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10"
NB = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge.smali"
MA = BASE + "/smali/com/RoyaMedia/android/MainActivity.smali"

def patch(path, old, new, expect=1):
    s = open(path, encoding="utf-8").read()
    n = s.count(old)
    assert n == expect, f"{path}: expected {expect} x {old[:70]!r}, found {n}"
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print(f"patched {path.split('/')[-1]}")

# C: listBrowsers BROWSABLE (note blank lines between instructions)
patch(NB,
    '    invoke-direct {v0, v1, v2}, Landroid/content/Intent;-><init>(Ljava/lang/String;Landroid/net/Uri;)V\n'
    '\n'
    '    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;\n'
    '\n'
    '    invoke-virtual {v1}, Lcom/RoyaMedia/android/MainActivity;->getPackageManager()Landroid/content/pm/PackageManager;\n',
    '    invoke-direct {v0, v1, v2}, Landroid/content/Intent;-><init>(Ljava/lang/String;Landroid/net/Uri;)V\n'
    '\n'
    '    const-string v1, "android.intent.category.BROWSABLE"\n'
    '\n'
    '    invoke-virtual {v0, v1}, Landroid/content/Intent;->addCategory(Ljava/lang/String;)Landroid/content/Intent;\n'
    '\n'
    '    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;\n'
    '\n'
    '    invoke-virtual {v1}, Lcom/RoyaMedia/android/MainActivity;->getPackageManager()Landroid/content/pm/PackageManager;\n')

# D: lockOrientation(false) unlock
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

print("fixes C + D OK")
