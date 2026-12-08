#!/usr/bin/env python3
"""Roya Media 1.2.10.13 (code 155) — ITEM #263: native smali patch.

Applies the user's exact spec to the decoded APK tree:
A) onCreate (before setContentView): transparent status/nav bars, contrast
   enforcement off (SDK>=29), edge-to-edge (SDK>=30 / legacy 0x700 flags).
B) applyBars(dark): bg dark #080B12 / light #F4F6FA on decorView + rootLayout
   + webView; light status/nav icons (InsetsController API 30+, legacy flags
   below 30). isDarkTheme() reuses themeBgColor(). setTheme(Z) bridge via
   NativeBridge$300 Runnable + runOnUiThread. Called in onCreate (after
   setContentView) and onResume.
   NOTE: WindowCompat in this APK only has requireViewById (no
   setDecorFitsSystemWindows / getInsetsController), and
   WindowInsetsControllerCompat is absent, so the platform APIs are used
   directly with SDK guards — same behaviour as the WindowCompat spec.
   NOTE: the JS bridge in this build is named RellNative, not AndroidBridge.
C) themes (styles.xml, NOT themes.xml — that file does not exist in this
   build): see patch_263_themes.py.
Also: themeBgColor() dark -> #080B12 (was black) so WebView/syncWindowBg
match applyBars.
"""
import re, sys

BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10"
MA = BASE + "/smali/com/RoyaMedia/android/MainActivity.smali"
NB = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge.smali"
NB300 = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge$300.smali"

s = open(MA, encoding="utf-8").read()

def rep(old, new, expect=1):
    global s
    n = s.count(old)
    assert n == expect, f"expected {expect} x {old[:70]!r}, found {n}"
    s = s.replace(old, new)

# --- 1. themeBgColor: dark black -> #080B12 (both dark branch and auto-night) ---
m = re.search(r"(\.method private themeBgColor\(\)I.*?\.end method)", s, re.S)
assert m, "themeBgColor not found"
body = m.group(1)
assert body.count("const v0, -0x1000000") == 2, f"themeBgColor black count: {body.count('const v0, -0x1000000')}"
body2 = body.replace("const v0, -0x1000000", "const v0, -0xf7f4ee")
s = s.replace(body, body2)

# --- 2. rootLayout field after webView field ---
rep(".field private webView:Landroid/webkit/WebView;",
    ".field private webView:Landroid/webkit/WebView;\n\n.field private rootLayout:Landroid/widget/FrameLayout;")

# --- 3. isDarkTheme() + applyBars(Z) after themeBgColor (before toastOnUi) ---
methods = '''
.method private isDarkTheme()Z
    .locals 2

    invoke-direct {p0}, Lcom/RoyaMedia/android/MainActivity;->themeBgColor()I

    move-result v0

    const v1, -0xb0906

    if-eq v0, v1, :cond_light

    const/4 v0, 0x1

    return v0

    :cond_light
    const/4 v0, 0x0

    return v0
.end method

.method applyBars(Z)V
    .locals 4

    invoke-virtual {p0}, Lcom/RoyaMedia/android/MainActivity;->getWindow()Landroid/view/Window;

    move-result-object v0

    if-eqz p1, :cond_light

    const v1, -0xf7f4ee

    goto :cond_bg_done

    :cond_light
    const v1, -0xb0906

    :cond_bg_done
    invoke-virtual {v0}, Landroid/view/Window;->getDecorView()Landroid/view/View;

    move-result-object v2

    invoke-virtual {v2, v1}, Landroid/view/View;->setBackgroundColor(I)V

    iget-object v2, p0, Lcom/RoyaMedia/android/MainActivity;->rootLayout:Landroid/widget/FrameLayout;

    if-eqz v2, :cond_no_root

    invoke-virtual {v2, v1}, Landroid/widget/FrameLayout;->setBackgroundColor(I)V

    :cond_no_root
    iget-object v2, p0, Lcom/RoyaMedia/android/MainActivity;->webView:Landroid/webkit/WebView;

    if-eqz v2, :cond_no_web

    invoke-virtual {v2, v1}, Landroid/webkit/WebView;->setBackgroundColor(I)V

    :cond_no_web
    sget v2, Landroid/os/Build$VERSION;->SDK_INT:I

    const/16 v3, 0x1e

    if-lt v2, v3, :cond_legacy

    invoke-virtual {v0}, Landroid/view/Window;->getInsetsController()Landroid/view/WindowInsetsController;

    move-result-object v2

    if-eqz v2, :cond_done

    if-eqz p1, :cond_dark_ap

    const/16 v3, 0x18

    goto :cond_ap

    :cond_dark_ap
    const/4 v3, 0x0

    :cond_ap
    const/16 v0, 0x18

    invoke-interface {v2, v3, v0}, Landroid/view/WindowInsetsController;->setSystemBarsAppearance(II)V

    goto :cond_done

    :cond_legacy
    invoke-virtual {v0}, Landroid/view/Window;->getDecorView()Landroid/view/View;

    move-result-object v2

    if-eqz p1, :cond_legacy_dark

    const/16 v3, 0x2710

    goto :cond_legacy_ap

    :cond_legacy_dark
    const/16 v3, 0x700

    :cond_legacy_ap
    invoke-virtual {v2, v3}, Landroid/view/View;->setSystemUiVisibility(I)V

    :cond_done
    return-void
.end method

'''
rep(".end method\n\n.method private toastOnUi(Ljava/lang/String;)V",
    ".end method\n" + methods + ".method private toastOnUi(Ljava/lang/String;)V")

# --- 4. Part A: window flags right after super.onCreate() ---
part_a = '''    invoke-super {p0, p1}, Landroid/app/Activity;->onCreate(Landroid/os/Bundle;)V

    invoke-virtual {p0}, Lcom/RoyaMedia/android/MainActivity;->getWindow()Landroid/view/Window;

    move-result-object v0

    const/4 v1, 0x0

    invoke-virtual {v0, v1}, Landroid/view/Window;->setStatusBarColor(I)V

    invoke-virtual {v0, v1}, Landroid/view/Window;->setNavigationBarColor(I)V

    sget v2, Landroid/os/Build$VERSION;->SDK_INT:I

    const/16 v3, 0x1d

    if-lt v2, v3, :cond_bars_29

    invoke-virtual {v0, v1}, Landroid/view/Window;->setNavigationBarContrastEnforced(Z)V

    :cond_bars_29
    const/16 v3, 0x1e

    if-lt v2, v3, :cond_bars_30

    invoke-virtual {v0, v1}, Landroid/view/Window;->setDecorFitsSystemWindows(Z)V

    goto :cond_bars_done

    :cond_bars_30
    invoke-virtual {v0}, Landroid/view/Window;->getDecorView()Landroid/view/View;

    move-result-object v2

    const/16 v3, 0x700

    invoke-virtual {v2, v3}, Landroid/view/View;->setSystemUiVisibility(I)V

    :cond_bars_done
'''
rep("    invoke-super {p0, p1}, Landroid/app/Activity;->onCreate(Landroid/os/Bundle;)V\n",
    part_a)

# --- 5. onCreate: store rootLayout + applyBars(isDarkTheme()) after buildFlashGuard ---
rep("    invoke-direct {p0, v0}, Lcom/RoyaMedia/android/MainActivity;->buildFlashGuard(Landroid/widget/FrameLayout;)V\n",
    "    invoke-direct {p0, v0}, Lcom/RoyaMedia/android/MainActivity;->buildFlashGuard(Landroid/widget/FrameLayout;)V\n"
    "\n"
    "    iput-object v0, p0, Lcom/RoyaMedia/android/MainActivity;->rootLayout:Landroid/widget/FrameLayout;\n"
    "\n"
    "    invoke-direct {p0}, Lcom/RoyaMedia/android/MainActivity;->isDarkTheme()Z\n"
    "\n"
    "    move-result v0\n"
    "\n"
    "    invoke-virtual {p0, v0}, Lcom/RoyaMedia/android/MainActivity;->applyBars(Z)V\n")

# --- 6. onResume: re-apply bars after syncWindowBg() ---
rep("    invoke-direct {p0}, Lcom/RoyaMedia/android/MainActivity;->syncWindowBg()V\n"
    "\n"
    "    .line 2232\n"
    "    invoke-direct {p0}, Lcom/RoyaMedia/android/MainActivity;->resumePendingDownload()V\n",
    "    invoke-direct {p0}, Lcom/RoyaMedia/android/MainActivity;->syncWindowBg()V\n"
    "\n"
    "    invoke-direct {p0}, Lcom/RoyaMedia/android/MainActivity;->isDarkTheme()Z\n"
    "\n"
    "    move-result v0\n"
    "\n"
    "    invoke-virtual {p0, v0}, Lcom/RoyaMedia/android/MainActivity;->applyBars(Z)V\n"
    "\n"
    "    .line 2232\n"
    "    invoke-direct {p0}, Lcom/RoyaMedia/android/MainActivity;->resumePendingDownload()V\n")

open(MA, "w", encoding="utf-8").write(s)
print("MainActivity.smali patched OK")

# --- 7. NativeBridge.setTheme(Z) before setBarsLight ---
t = open(NB, encoding="utf-8").read()
set_theme = '''.method public setTheme(Z)V
    .locals 2
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation

    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;

    new-instance v1, Lcom/RoyaMedia/android/MainActivity$NativeBridge$300;

    invoke-direct {v1, p0, p1}, Lcom/RoyaMedia/android/MainActivity$NativeBridge$300;-><init>(Lcom/RoyaMedia/android/MainActivity$NativeBridge;Z)V

    invoke-virtual {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method

'''
n = t.count(".method public setBarsLight(Z)V")
assert n == 1, f"setBarsLight count {n}"
t = t.replace(".method public setBarsLight(Z)V", set_theme + ".method public setBarsLight(Z)V")
open(NB, "w", encoding="utf-8").write(t)
print("NativeBridge.smali patched OK")

# --- 8. new Runnable inner class $300 ---
runnable = '''.class Lcom/RoyaMedia/android/MainActivity$NativeBridge$300;
.super Ljava/lang/Object;
.source "MainActivity.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Lcom/RoyaMedia/android/MainActivity$NativeBridge;->setTheme(Z)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

.field final synthetic val$dark:Z


# direct methods
.method constructor <init>(Lcom/RoyaMedia/android/MainActivity$NativeBridge;Z)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    .line 191
    iput-object p1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$300;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

    iput-boolean p2, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$300;->val$dark:Z

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 3

    .line 194
    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$300;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

    iget-object v0, v0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;

    iget-boolean v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$300;->val$dark:Z

    :try_start_0
    invoke-virtual {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->applyBars(Z)V
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_0

    :catch_0
    move-exception v0

    :goto_0
    return-void
.end method
'''
open(NB300, "w", encoding="utf-8").write(runnable)
print("NativeBridge$300.smali written OK")
