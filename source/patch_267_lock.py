#!/usr/bin/env python3
"""Roya Media 1.2.10.17 — ITEM #267 fix D: lockOrientation(false) unlock.

MainActivity.lockOrientation(false) jumped straight to return without
setRequestedOrientation, so "unlock" did nothing. Now the false branch sets
SCREEN_ORIENTATION_USER (2), the same value setPlayerOrientation("user") uses.
"""
BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10"
MA = BASE + "/smali/com/RoyaMedia/android/MainActivity.smali"

s = open(MA, encoding="utf-8").read()

def rep(old, new, expect=1):
    global s
    n = s.count(old)
    assert n == expect, f"expected {expect}, found {n} for {old[:60]!r}"
    s = s.replace(old, new)

rep(".method public lockOrientation(Z)V\n"
    "    .locals 3\n"
    "\n"
    "    :try_start_0\n"
    "    if-eqz p1, :cond_3\n",
    ".method public lockOrientation(Z)V\n"
    "    .locals 3\n"
    "\n"
    "    :try_start_0\n"
    "    if-eqz p1, :cond_unlock\n")

rep("    invoke-virtual {p0, v1}, Lcom/RoyaMedia/android/MainActivity;->setRequestedOrientation(I)V\n"
    "    :try_end_0\n"
    "    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0\n"
    "\n"
    "    goto :goto_1\n"
    "\n"
    "    :catch_0\n"
    "    move-exception v0\n"
    "\n"
    "    :cond_3\n"
    "    :goto_1\n"
    "    return-void\n"
    ".end method",
    "    invoke-virtual {p0, v1}, Lcom/RoyaMedia/android/MainActivity;->setRequestedOrientation(I)V\n"
    "    :try_end_0\n"
    "    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0\n"
    "\n"
    "    goto :goto_1\n"
    "\n"
    "    :cond_unlock\n"
    "    const/4 v1, 0x2\n"
    "\n"
    "    invoke-virtual {p0, v1}, Lcom/RoyaMedia/android/MainActivity;->setRequestedOrientation(I)V\n"
    "\n"
    "    goto :goto_1\n"
    "\n"
    "    :catch_0\n"
    "    move-exception v0\n"
    "\n"
    "    :cond_3\n"
    "    :goto_1\n"
    "    return-void\n"
    ".end method")

open(MA, "w", encoding="utf-8").write(s)
print("lockOrientation unlock OK")
