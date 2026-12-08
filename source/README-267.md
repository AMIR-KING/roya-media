# Roya Media 1.2.10.17 — حسابرسی RellNative (ITEM #267)

نسخه ۱٫۲٫۱۰٫۱۷ — کد ۱۵۹ — ۸ دسامبر ۲۰۲۶

## چی شد
متدهای `RellNative` یکی‌یکی از ابتدا تا انتها بررسی شدند (جریان نصب، اشتراک، نوار
وضعیت، مرورگرها). وب (`index.html`) دست نخورده، فقط نسخه به ۱٫۲٫۱۰٫۱۷ رفت.

## اضافه / اصلاح‌شده
1. **`setNavBarColor(String hex)` — اضافه شد.** نبود؛ `nbSetNavBarColor` ساکت
   no-op می‌شد. حالا رنگ نوار ناوبری + پس‌زمینه‌ی پنجره را می‌گذارد و آیکون‌ها
   را بر اساس روشن/تیره بودن رنگ تنظیم می‌کند. (`NativeBridge$301`)
2. **`setUpdateMeta` — انوتیشن `@JavascriptInterface` اضافه شد.** بدنه درست بود
   ولی WebView آن را expose نمی‌کرد؛ `nbSetUpdateMeta` از JS صدا نمی‌خورد.
3. **`ShareApp` — منطق کپی وارونه بود، اصلاح شد.** کپی فقط وقتی انجام می‌شد که
   فایل کش از قبل با همان اندازه موجود بود؛ در اولین اشتراک فایل کپی نمی‌شد و
   URI به فایل ناموجود اشاره می‌کرد (chooser باز می‌شد و `ok` گزارش می‌شد ولی
   گیرنده `FileNotFoundException` می‌گرفت). حالا کپی دقیقاً وقتی انجام می‌شود
   که فایل کش نیست یا اندازه‌اش فرق دارد.
4. **`ShareApp` — chooser روی Main thread رفت.** قبلاً `startActivity` از
   Thread کارگر صدا زده می‌شد. حالا کپی روی Thread کارگر می‌ماند و باز کردن
   chooser (و fallback متنی) با `runOnUiThread` انجام می‌شود.
   (`NativeBridge$302`؛ `__onShareAppDone` همیشه صدا زده می‌شود:
   `ok`/`fallback`/`error`.)
5. **`listBrowsers` — `CATEGORY_BROWSABLE` اضافه شد.** اینتنت query فقط
   `ACTION_VIEW` داشت ولی هر دو `<intent>` در `<queries>` مانیفست
   `VIEW + BROWSABLE + http/https` می‌خواهند؛ در API 30+ فیلتر visibility همه
   را رد می‌کرد و خروجی `"[]"` بود. حالا لیست پر برمی‌گردد.
6. **`lockOrientation(false)` — آنلاک اضافه شد.** قبلاً هیچ کاری نمی‌کرد؛ حالا
   `setRequestedOrientation(USER)` (مقدار ۲، مثل `setPlayerOrientation("user")`).

## موجود و سالم (تأیید شده)
- نصب آپدیت: `updInstallAction` → `installUpdateFlow` → `canRequestPackageInstalls`
  → `ApkFileProvider.getUriForUpdate` (authority
  `com.RoyaMedia.android.fileprovider`، مسیر `updates`) →
  `tryInstallIntent(ACTION_INSTALL_PACKAGE)` → `ACTION_VIEW` →
  `installViaSession`. هر شاخه لاگ `RoyaInstall` دارد و از طریق
  `__onInstallResult` پاسخ می‌دهد (`started`/`needPermission`/`fileMissing`/
  `downloading`/`open-failed`/`error:<code>`).
- `getUpdateState`، `installUpdate`، `requestInstallPermission`،
  `openInstaller`، `downloadUpdate`، `verifyUpdateApk`، `setThemeMode`،
  `setTheme`، `setBars`/`setBarsLight`، `openInBrowser`، `getBrowserPkg`/
  `setBrowserPkg`، `requestNotifPermission`/`isPushPermissionGranted`،
  `setOrientation`/`setPlayerOrientation`/`setRotationWatch`/`isAutoRotateOn`،
  `enterPip`، `shareApp` (بعد از اصلاح بالا).
- `setBars(isLight=true)` واقعاً `isAppearanceLightStatusBars=true` و
  `isAppearanceLightNavigationBars=true` می‌گذارد (API 30+ با
  `setSystemBarsAppearance` و `invoke-interface`؛ زیر ۳۰ با فلگ‌های legacy).
  هیچ `windowLightStatusBar`/`windowLightNavigationBar` ثابتی در `res/` نیست
  که آن را بازنویسی کند.

## موارد شناخته‌شده (در این نسخه اصلاح نشد)
- `updInstallAction` امضایش `(String, String, long, int)` است؛ وب با
  `+size` عدد می‌فرستد و WebView آن را به `long` تبدیل می‌کند، پس کار می‌کند.
  اگر امضای دقیق `(String, String, int, int)` لازم باشد، طبق دستور کاربر باید
  با Kotlin درست یا بیرون‌کشیدن پروژه انجام شود، نه پچ smali.
- `subscribeTopic`/`unsubscribeTopic` اشتراک را انجام می‌دهند ولی نتیجه‌ی
  `Task` به JS گزارش نمی‌شود.
- در `installUpdateFlow` شاخه‌ی `verify=="noperm"` دست‌نیافتنی است؛ در
  `enqueueDownload` محاسبه‌ی نام فایل مرده است.

## فایل‌ها
- `source/index.html` (sha256 `3d36a3a9d0b975a7f9f4ea41cd3e5c32038231c85d507f8370cfd07e9594e8a9`)
- `source/README-267.md` (همین فایل)
- `source/patch-267.py` — افزودن `setNavBarColor` + نسخه
- `source/patch-267b.py` — انوتیشن `setUpdateMeta` + وارونگی کپی ShareApp
- `source/patch-267c.py` — `BROWSABLE` در `listBrowsers`
- `source/patch-267d.py` — chooser اشتراک روی Main thread (`$302`)
- `source/patch-267-lockorientation.py` — آنلاک `lockOrientation(false)`
  (فایل `patch_267_lock.py`)

## APK
- `RoyaMedia-1.2.10.17.apk` — ۱۸٬۵۰۷٬۳۹۹ بایت
- SHA-256: `66153539b4a707f269729ce75ea0d726eeaa8d933260967e6b1fee3c365b59ca`
- versionCode 159 — با همان کلید جدید امضا شده، روی ۱٫۲٫۱۰٫۱۶ مستقیم آپدیت می‌شود.
