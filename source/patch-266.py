#!/usr/bin/env python3
"""Roya Media 1.2.10.16 (code 158) — fix crash in applyBars.

Root cause: WindowInsetsController is an INTERFACE, so its methods must be
called with invoke-interface. patch_263_smali.py emitted invoke-virtual for
setSystemBarsAppearance(II)V, which throws at runtime:
  java.lang.IncompatibleClassChangeError: Found interface
  android.view.WindowInsetsController, but class was expected
  at MainActivity.applyBars(MainActivity.java:54)
  at MainActivity.onResume(MainActivity.java:2231)
onCreate swallowed it (Throwable catch), onResume has no try/catch -> crash.
The rest of MainActivity already uses invoke-interface for this type.
"""
BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10"
JS = BASE + "/smali/com/RoyaMedia/android/MainActivity.smali"
s = open(JS, encoding="utf-8").read()

old = "    invoke-virtual {v2, v3, v0}, Landroid/view/WindowInsetsController;->setSystemBarsAppearance(II)V"
new = "    invoke-interface {v2, v3, v0}, Landroid/view/WindowInsetsController;->setSystemBarsAppearance(II)V"
n = s.count(old)
assert n == 1, f"expected 1 x applyBars setSystemBarsAppearance, found {n}"
s = s.replace(old, new)
open(JS, "w", encoding="utf-8").write(s)
print("applyBars patched OK")

P = "/home/hatch/workspace/roya/fixed/index.html"
h = open(P, encoding="utf-8").read()

def hrep(old, new, expect=1):
    global h
    n = h.count(old)
    assert n == expect, f"expected {expect} x {old[:70]!r}, found {n}"
    h = h.replace(old, new)

hrep('var APP_VER = { code: 157, name: "1.2.10.15" };',
     'var APP_VER = { code: 158, name: "1.2.10.16" };')
hrep('ROYA MEDIA&nbsp;&nbsp;v1.2.10.15', 'ROYA MEDIA&nbsp;&nbsp;v1.2.10.16')
open(P, "w", encoding="utf-8").write(h)
print("HTML patched OK")
