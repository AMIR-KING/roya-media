#!/usr/bin/env python3
"""Roya Media 1.2.10.17 (code 159) — add missing RellNative.setNavBarColor.

ITEM #267: index.html calls nbSetNavBarColor(hex) -> RellNative.setNavBarColor,
but the bridge had no such method (nbCall silently returns the default), so
the call was a no-op. setStatusBarColor already sets the nav bar colour too,
but the dedicated method was missing.

New bridge method setNavBarColor(Ljava/lang/String;)V mirrors the
setStatusBarColor pattern (NativeBridge$1):
- new Runnable MainActivity$NativeBridge$301 (free number; $300 is setTheme)
- isAppPage() guard, Color.parseColor, try/catch
- window.setNavigationBarColor(color)
- decorView background = same colour (window background, ITEM #261)
- nav-bar icon appearance from isLightColor(color) via applyNavBarIcons
"""
import os

BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10"
NB = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge.smali"
RUN = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge$301.smali"
assert not os.path.exists(RUN), "301 already exists!"

RUNNABLE = """.class Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;
.super Ljava/lang/Object;
.source "MainActivity.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Lcom/RoyaMedia/android/MainActivity$NativeBridge;->setNavBarColor(Ljava/lang/String;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

.field final synthetic val$color:Ljava/lang/String;


# direct methods
.method constructor <init>(Lcom/RoyaMedia/android/MainActivity$NativeBridge;Ljava/lang/String;)V
    .locals 0

    iput-object p1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

    iput-object p2, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;->val$color:Ljava/lang/String;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 3

    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

    iget-object v0, v0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;

    invoke-static {v0}, Lcom/RoyaMedia/android/MainActivity;->-$$Nest$misAppPage(Lcom/RoyaMedia/android/MainActivity;)Z

    move-result v0

    if-nez v0, :cond_0

    return-void

    :cond_0
    :try_start_0
    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;->val$color:Ljava/lang/String;

    invoke-static {v0}, Landroid/graphics/Color;->parseColor(Ljava/lang/String;)I

    move-result v0

    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

    iget-object v1, v1, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;

    invoke-virtual {v1}, Lcom/RoyaMedia/android/MainActivity;->getWindow()Landroid/view/Window;

    move-result-object v1

    invoke-virtual {v1, v0}, Landroid/view/Window;->setNavigationBarColor(I)V

    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

    iget-object v1, v1, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;

    invoke-virtual {v1}, Lcom/RoyaMedia/android/MainActivity;->getWindow()Landroid/view/Window;

    move-result-object v1

    invoke-virtual {v1}, Landroid/view/Window;->getDecorView()Landroid/view/View;

    move-result-object v1

    invoke-virtual {v1, v0}, Landroid/view/View;->setBackgroundColor(I)V

    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge;

    iget-object v1, v1, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;

    invoke-static {v0}, Lcom/RoyaMedia/android/MainActivity;->-$$Nest$smisLightColor(I)Z

    move-result v0

    invoke-static {v1, v0}, Lcom/RoyaMedia/android/MainActivity;->-$$Nest$mapplyNavBarIcons(Lcom/RoyaMedia/android/MainActivity;Z)V
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_0

    :catch_0
    move-exception v0

    :goto_0
    return-void
.end method
"""

open(RUN, "w", encoding="utf-8").write(RUNNABLE)
print("Runnable $301 written")

s = open(NB, encoding="utf-8").read()
anchor = ".method public setStatusBarColor(Ljava/lang/String;Z)V"
assert s.count(anchor) == 1
method = """.method public setNavBarColor(Ljava/lang/String;)V
    .locals 2
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation

    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge;->this$0:Lcom/RoyaMedia/android/MainActivity;

    new-instance v1, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;

    invoke-direct {v1, p0, p1}, Lcom/RoyaMedia/android/MainActivity$NativeBridge$301;-><init>(Lcom/RoyaMedia/android/MainActivity$NativeBridge;Ljava/lang/String;)V

    invoke-virtual {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method

"""
s = s.replace(anchor, method + anchor, 1)
open(NB, "w", encoding="utf-8").write(s)
print("Bridge method setNavBarColor added")

# version bump (HTML untouched otherwise — only the version stamp)
P = "/home/hatch/workspace/roya/fixed/index.html"
h = open(P, encoding="utf-8").read()

def hrep(old, new, expect=1):
    global h
    n = h.count(old)
    assert n == expect, f"expected {expect} x {old[:70]!r}, found {n}"
    h = h.replace(old, new)

hrep('var APP_VER = { code: 158, name: "1.2.10.16" };',
     'var APP_VER = { code: 159, name: "1.2.10.17" };')
hrep('ROYA MEDIA&nbsp;&nbsp;v1.2.10.16', 'ROYA MEDIA&nbsp;&nbsp;v1.2.10.17')
open(P, "w", encoding="utf-8").write(h)
print("HTML version bump OK")
