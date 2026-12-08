#!/usr/bin/env python3
"""Roya Media 1.2.10.17 — ITEM #267 fix E: shareApp chooser on the Main thread.

ShareApp.run() did the file copy on a worker Thread (correct) but also called
Context.startActivity(chooser) from that worker Thread. The chooser must be
launched on the Main thread (spec flow 2). Fix:
- New Runnable MainActivity$NativeBridge$302 (free number) holding
  (activity, intent, result). Its run() starts the chooser on the UI thread,
  toasts on "fallback", and always reports via deliverShareAppDone.
  On APK-path failure it does the text fallback itself (same strings).
- ShareApp.run() now only posts $302 via runOnUiThread and returns; the
  copy-failure path posts $302 with the text intent ("fallback").
- The copy fix (if-nez) from patch_267b stays as-is.
"""
import os

BASE = "/home/hatch/workspace/roya/build/apk-1.2.10.10"
SH = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge$ShareApp.smali"
RUN = BASE + "/smali/com/RoyaMedia/android/MainActivity$NativeBridge$302.smali"
assert not os.path.exists(RUN), "302 already exists!"

LAUNCH = """.class Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;
.super Ljava/lang/Object;
.source "MainActivity.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Lcom/RoyaMedia/android/MainActivity$NativeBridge$ShareApp;->run()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge$ShareApp;

.field final synthetic val$act:Lcom/RoyaMedia/android/MainActivity;

.field final synthetic val$intent:Landroid/content/Intent;

.field final synthetic val$result:Ljava/lang/String;


# direct methods
.method constructor <init>(Lcom/RoyaMedia/android/MainActivity$NativeBridge$ShareApp;Lcom/RoyaMedia/android/MainActivity;Landroid/content/Intent;Ljava/lang/String;)V
    .locals 0

    iput-object p1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->this$1:Lcom/RoyaMedia/android/MainActivity$NativeBridge$ShareApp;

    iput-object p2, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$act:Lcom/RoyaMedia/android/MainActivity;

    iput-object p3, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$intent:Landroid/content/Intent;

    iput-object p4, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$result:Ljava/lang/String;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 4

    :try_start_0
    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$act:Lcom/RoyaMedia/android/MainActivity;

    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$intent:Landroid/content/Intent;

    invoke-virtual {v0, v1}, Landroid/content/Context;->startActivity(Landroid/content/Intent;)V

    const-string v0, "RoyaShare"

    const-string v1, "chooser started"

    invoke-static {v0, v1}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$act:Lcom/RoyaMedia/android/MainActivity;

    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$result:Ljava/lang/String;

    const-string v2, "fallback"

    invoke-virtual {v2, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_report

    const-string v2, "\\u0641\\u0627\\u06cc\\u0644 \\u0628\\u0631\\u0646\\u0627\\u0645\\u0647 \\u0622\\u0645\\u0627\\u062f\\u0647 \\u0646\\u0634\\u062f\\u061b \\u0644\\u06cc\\u0646\\u06a9 \\u0627\\u0631\\u0633\\u0627\\u0644 \\u0634\\u062f"

    invoke-static {v0, v2}, Lcom/RoyaMedia/android/MainActivity;->-$$Nest$mtoastOnUi(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V

    :cond_report
    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$act:Lcom/RoyaMedia/android/MainActivity;

    iget-object v1, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$result:Ljava/lang/String;

    invoke-static {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->deliverShareAppDone(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V

    return-void
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :catch_0

    :catch_0
    move-exception v0

    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$result:Ljava/lang/String;

    const-string v1, "ok"

    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_error

    const-string v0, "RoyaShare"

    const-string v1, "share failed, text fallback"

    invoke-static {v0, v1}, Landroid/util/Log;->w(Ljava/lang/String;Ljava/lang/String;)I

    :try_start_1
    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$act:Lcom/RoyaMedia/android/MainActivity;

    new-instance v1, Landroid/content/Intent;

    const-string v2, "android.intent.action.SEND"

    invoke-direct {v1, v2}, Landroid/content/Intent;-><init>(Ljava/lang/String;)V

    const-string v2, "text/plain"

    invoke-virtual {v1, v2}, Landroid/content/Intent;->setType(Ljava/lang/String;)Landroid/content/Intent;

    move-result-object v1

    const-string v2, "android.intent.extra.SUBJECT"

    const-string v3, "Roya Media"

    invoke-virtual {v1, v2, v3}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Ljava/lang/String;)Landroid/content/Intent;

    move-result-object v1

    const-string v2, "android.intent.extra.TEXT"

    const-string v3, "Roya Media \\u2014 \\u0641\\u06cc\\u0644\\u0645 \\u0648 \\u0633\\u0631\\u06cc\\u0627\\u0644\\u060c \\u062f\\u0646\\u06cc\\u0627\\u06cc \\u0622\\u0632\\u0627\\u062f\\u06cc\\nhttps://roya-media.pages.dev/"

    invoke-virtual {v1, v2, v3}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Ljava/lang/String;)Landroid/content/Intent;

    move-result-object v1

    const/high16 v2, 0x10000000

    invoke-virtual {v1, v2}, Landroid/content/Intent;->addFlags(I)Landroid/content/Intent;

    move-result-object v1

    const-string v2, "\\u0627\\u0634\\u062a\\u0631\\u0627\\u06a9\\u200c\\u06af\\u0630\\u0627\\u0631\\u06cc \\u0628\\u0631\\u0646\\u0627\\u0645\\u0647"

    invoke-static {v1, v2}, Landroid/content/Intent;->createChooser(Landroid/content/Intent;Ljava/lang/CharSequence;)Landroid/content/Intent;

    move-result-object v1

    invoke-virtual {v0, v1}, Landroid/content/Context;->startActivity(Landroid/content/Intent;)V

    const-string v1, "\\u0641\\u0627\\u06cc\\u0644 \\u0628\\u0631\\u0646\\u0627\\u0645\\u0647 \\u0622\\u0645\\u0627\\u062f\\u0647 \\u0646\\u0634\\u062f\\u061b \\u0644\\u06cc\\u0646\\u06a9 \\u0627\\u0631\\u0633\\u0627\\u0644 \\u0634\\u062f"

    invoke-static {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->-$$Nest$mtoastOnUi(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V

    const-string v1, "fallback"

    invoke-static {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->deliverShareAppDone(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V

    return-void
    :try_end_1
    .catch Ljava/lang/Throwable; {:try_start_1 .. :try_end_1} :catch_1

    :catch_1
    move-exception v0

    :cond_error
    const-string v0, "RoyaShare"

    const-string v1, "text fallback failed"

    invoke-static {v0, v1}, Landroid/util/Log;->w(Ljava/lang/String;Ljava/lang/String;)I

    iget-object v0, p0, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;->val$act:Lcom/RoyaMedia/android/MainActivity;

    const-string v1, "error"

    invoke-static {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->deliverShareAppDone(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V

    return-void
.end method
"""

open(RUN, "w", encoding="utf-8").write(LAUNCH)
print("Runnable $302 written")

s = open(SH, encoding="utf-8").read()

# --- Replace the APK startActivity + "ok" report with a UI-thread post ---
old_apk = (
    '    invoke-virtual {v0, v6}, Landroid/content/Context;->startActivity(Landroid/content/Intent;)V\n'
    '\n'
    '    const-string v1, "RoyaShare"\n'
    '\n'
    '    const-string v5, "chooser started"\n'
    '\n'
    '    invoke-static {v1, v5}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I\n'
    '\n'
    '    const-string v1, "ok"\n'
    '    :try_end_0\n'
    '    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :catch_0\n'
    '\n'
    '    goto :goto_3\n'
)
new_apk = (
    '    new-instance v4, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;\n'
    '\n'
    '    const-string v1, "ok"\n'
    '\n'
    '    invoke-direct {v4, p0, v0, v6, v1}, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;-><init>(Lcom/RoyaMedia/android/MainActivity$NativeBridge$ShareApp;Lcom/RoyaMedia/android/MainActivity;Landroid/content/Intent;Ljava/lang/String;)V\n'
    '\n'
    '    invoke-virtual {v0, v4}, Lcom/RoyaMedia/android/MainActivity;->runOnUiThread(Ljava/lang/Runnable;)V\n'
    '\n'
    '    return-void\n'
    '    :try_end_0\n'
    '    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :catch_0\n'
)
n = s.count(old_apk)
assert n == 1, f"APK tail anchor: expected 1, found {n}"
s = s.replace(old_apk, new_apk)
print("APK chooser now posted to UI thread")

# --- Replace the text-fallback startActivity + "fallback" report with a UI-thread post ---
old_fb = (
    '    invoke-virtual {v0, v6}, Landroid/content/Context;->startActivity(Landroid/content/Intent;)V\n'
    '\n'
    '    const-string v1, "\\u0641\\u0627\\u06cc\\u0644 \\u0628\\u0631\\u0646\\u0627\\u0645\\u0647 \\u0622\\u0645\\u0627\\u062f\\u0647 \\u0646\\u0634\\u062f\\u061b \\u0644\\u06cc\\u0646\\u06a9 \\u0627\\u0631\\u0633\\u0627\\u0644 \\u0634\\u062f"\n'
    '\n'
    '    invoke-static {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->-$$Nest$mtoastOnUi(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V\n'
    '\n'
    '    const-string v1, "fallback"\n'
    '    :try_end_1\n'
    '    .catch Ljava/lang/Throwable; {:try_start_1 .. :try_end_1} :catch_1\n'
    '\n'
    '    goto :goto_3\n'
    '\n'
    '    :catch_1\n'
    '    move-exception v1\n'
    '\n'
    '    const-string v1, "RoyaShare"\n'
    '\n'
    '    const-string v5, "text fallback failed"\n'
    '\n'
    '    invoke-static {v1, v5}, Landroid/util/Log;->w(Ljava/lang/String;Ljava/lang/String;)I\n'
    '\n'
    '    const-string v1, "error"\n'
    '\n'
    '    :goto_3\n'
    '    invoke-static {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->deliverShareAppDone(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V\n'
    '\n'
    '    return-void\n'
    '.end method\n'
)
new_fb = (
    '    new-instance v4, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;\n'
    '\n'
    '    const-string v1, "fallback"\n'
    '\n'
    '    invoke-direct {v4, p0, v0, v6, v1}, Lcom/RoyaMedia/android/MainActivity$NativeBridge$302;-><init>(Lcom/RoyaMedia/android/MainActivity$NativeBridge$ShareApp;Lcom/RoyaMedia/android/MainActivity;Landroid/content/Intent;Ljava/lang/String;)V\n'
    '\n'
    '    invoke-virtual {v0, v4}, Lcom/RoyaMedia/android/MainActivity;->runOnUiThread(Ljava/lang/Runnable;)V\n'
    '\n'
    '    return-void\n'
    '    :try_end_1\n'
    '    .catch Ljava/lang/Throwable; {:try_start_1 .. :try_end_1} :catch_1\n'
    '\n'
    '    :catch_1\n'
    '    move-exception v1\n'
    '\n'
    '    const-string v1, "RoyaShare"\n'
    '\n'
    '    const-string v5, "text fallback failed"\n'
    '\n'
    '    invoke-static {v1, v5}, Landroid/util/Log;->w(Ljava/lang/String;Ljava/lang/String;)I\n'
    '\n'
    '    const-string v1, "error"\n'
    '\n'
    '    invoke-static {v0, v1}, Lcom/RoyaMedia/android/MainActivity;->deliverShareAppDone(Lcom/RoyaMedia/android/MainActivity;Ljava/lang/String;)V\n'
    '\n'
    '    return-void\n'
    '.end method\n'
)
n = s.count(old_fb)
assert n == 1, f"text fallback tail anchor: expected 1, found {n}"
s = s.replace(old_fb, new_fb)
print("text fallback now posted to UI thread")

open(SH, "w", encoding="utf-8").write(s)
print("ShareApp main-thread fix OK")
