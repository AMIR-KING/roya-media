#!/usr/bin/env python3
"""Roya Media 1.2.10.13 — ITEM #263 part C: theme XML.

NOTE: this build has no res/values/themes.xml or res/values-night/themes.xml;
the theme is AppTheme in res/values/styles.xml (+ values-v29 / values-v31).
Also: no fixed android:windowLightStatusBar / windowLightNavigationBar items
exist anywhere in res/ — nothing to remove (verified by grep).

Changes (spec C):
- @color/app_bg: light #FFF4F6FA, night #FF080B12  (windowBackground + colorBackground)
- statusBarColor / navigationBarColor: #ff000000 -> transparent (spec A runtime parity)
- windowSplashScreenBackground: #ff000000 -> @color/app_bg
- android:enforceNavigationBarContrast=false (API 29+)
"""
BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10/res"

def patch(path, pairs):
    p = BASE + "/" + path
    s = open(p, encoding="utf-8").read()
    for old, new, expect in pairs:
        n = s.count(old)
        assert n == expect, f"{path}: expected {expect} x {old!r}, found {n}"
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("patched", path)

patch("values/colors.xml", [
    ('<color name="app_bg">#ff000000</color>', '<color name="app_bg">#fff4f6fa</color>', 1),
])
patch("values-night/colors.xml", [
    ('<color name="app_bg">#ff000000</color>', '<color name="app_bg">#ff080b12</color>', 1),
])
patch("values/styles.xml", [
    ('<item name="android:statusBarColor">#ff000000</item>',
     '<item name="android:statusBarColor">#00000000</item>', 1),
    ('<item name="android:navigationBarColor">#ff000000</item>',
     '<item name="android:navigationBarColor">#00000000</item>', 1),
    ('<item name="android:windowSplashScreenBackground">#ff000000</item>',
     '<item name="android:windowSplashScreenBackground">@color/app_bg</item>', 1),
    ('<item name="android:forceDarkAllowed">false</item>',
     '<item name="android:forceDarkAllowed">false</item>\n        <item name="android:enforceNavigationBarContrast">false</item>', 1),
])
patch("values-v29/styles.xml", [
    ('<item name="android:statusBarColor">#ff000000</item>',
     '<item name="android:statusBarColor">#00000000</item>', 1),
    ('<item name="android:navigationBarColor">#ff000000</item>',
     '<item name="android:navigationBarColor">#00000000</item>', 1),
    ('<item name="android:forceDarkAllowed">false</item>',
     '<item name="android:forceDarkAllowed">false</item>\n        <item name="android:enforceNavigationBarContrast">false</item>', 1),
])
patch("values-v31/styles.xml", [
    ('<item name="android:statusBarColor">#ff000000</item>',
     '<item name="android:statusBarColor">#00000000</item>', 1),
    ('<item name="android:navigationBarColor">#ff000000</item>',
     '<item name="android:navigationBarColor">#00000000</item>', 1),
    ('<item name="android:windowSplashScreenBackground">#ff000000</item>',
     '<item name="android:windowSplashScreenBackground">@color/app_bg</item>', 1),
    ('<item name="android:forceDarkAllowed">false</item>',
     '<item name="android:forceDarkAllowed">false</item>\n        <item name="android:enforceNavigationBarContrast">false</item>', 1),
])
print("themes OK")
