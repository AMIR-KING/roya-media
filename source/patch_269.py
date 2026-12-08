#!/usr/bin/env python3
"""ITEM #269 — implement the dock preview's "after" state (1.2.10.19, code 161).

Real change: remove the dock drop shadow entirely. The preview's after-state is a
clean dock: only the capsule carries its own bg, uniform page bg behind and below
it. The dock carried box-shadow:var(--sh), which in dark theme is
0 6px 18px rgba(0,0,0,.45) -- a dark halo spreading 18px below/around the capsule.
The user's spec forbids a large shadow behind the dock.

Also bumps APP_VER 160/1.2.10.18 -> 161/1.2.10.19 and the splash text.
Run from ~/workspace/roya/fixed (expects index.html = 1.2.10.18 there).
"""
import sys

p = "index.html"
s = open(p, encoding="utf-8").read()

old_dock = ".dock{position:fixed;bottom:calc(var(--dockOff) + var(--sab));left:12px;right:12px;max-width:calc(100% - 24px);margin-inline:auto;z-index:55;display:flex;justify-content:space-around;font-size:11px;padding:6px;border-radius:28px;background:var(--dockBg);border:1px solid var(--line);box-shadow:var(--sh);transform:translateZ(0);backface-visibility:hidden;--tabColor:#0a84ff}"
new_dock = ".dock{position:fixed;bottom:calc(var(--dockOff) + var(--sab));left:12px;right:12px;max-width:calc(100% - 24px);margin-inline:auto;z-index:55;display:flex;justify-content:space-around;font-size:11px;padding:6px;border-radius:28px;background:var(--dockBg);border:1px solid var(--line);box-shadow:none;transform:translateZ(0);backface-visibility:hidden;--tabColor:#0a84ff} /* ITEM #269 (2026-12-08): dock shadow removed -- the preview's after-state is a clean dock, only the capsule carries its own bg; the old var(--sh) was 0 6px 18px rgba(0,0,0,.45) in dark theme, a dark halo below/behind the dock. Nothing extra behind or below the dock now. */"
assert old_dock in s, "dock rule not found"
s = s.replace(old_dock, new_dock, 1)

old_ver = 'APP_VER = { code: 160, name: "1.2.10.18" }'
new_ver = 'APP_VER = { code: 161, name: "1.2.10.19" }'
assert old_ver in s, "APP_VER not found"
s = s.replace(old_ver, new_ver, 1)
s = s.replace("v1.2.10.18", "v1.2.10.19")
s = s.replace("1.2.10.18", "1.2.10.19")

open(p, "w", encoding="utf-8").write(s)
print("patch_269 ok: dock shadow removed, version 1.2.10.19 (161)")
