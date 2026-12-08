# Roya Media 1.2.10.13 — دو باگ نیتیو (ITEM #263)

دو باگ نیتیو که چند بار درست نشده بود، این بار دقیقاً طبق کد خواسته‌شده اعمال شد
(نه فقط CSS). نسخه ۱٫۲٫۱۰٫۱۳، کد ۱۵۵.

## A) ‏MainActivity.onCreate (قبل از setContentView)
- `window.statusBarColor = TRANSPARENT` و `window.navigationBarColor = TRANSPARENT`
- `isNavigationBarContrastEnforced = false` (SDK 29+)
- لبه‌به‌لبه: `setDecorFitsSystemWindows(false)` (SDK 30+)، و در نسخه‌های قدیمی‌تر
  پرچم‌های `SYSTEM_UI_FLAG_LAYOUT_*` ‏(0x700)
- توجه: ‏WindowCompat در این بیلد فقط `requireViewById` را دارد و
  ‏WindowInsetsControllerCompat اصلاً وجود ندارد؛ پس همان رفتار با APIهای
  خود پلتفرم و با نگهبان نسخه SDK پیاده شد.

## B) تابع واحد رنگ‌ها — ‏applyBars(dark)
- تاریک `#080B12`، روشن `#F4F6FA` روی `decorView` و `rootLayout` و `webView`
- آیکون‌های نوار وضعیت/ناوبری: روشن → تیره، تاریک → سفید
  (API 30+‎ با `WindowInsetsController.setSystemBarsAppearance`،
  قدیمی‌تر با پرچم‌های `SYSTEM_UI_FLAG_LIGHT_*`)
- ‏`@JavascriptInterface fun setTheme(dark)` با `runOnUiThread` (کلاس ‏Runnable
  جدید `MainActivity$NativeBridge$300`)
- در `onCreate` با تم ذخیره‌شده (خودکار = تم فعلی سیستم) صدا زده می‌شود و در
  ‏`onResume` دوباره ست می‌شود.
- توجه: نام بریج در این بیلد **RellNative** است نه AndroidBridge؛ پس در JS
  ‏`RellNative.setTheme(isDark)` صدا زده می‌شود (از طریق `nbSetTheme()` در
  ‏`rmThemeApply()` و `rmSyncBars()`).
- ‏`themeBgColor()` هم به‌روز شد: تاریک `#080B12` (قبلاً مشکی خالص بود) تا
  پس‌زمینه WebView و `syncWindowBg()` با `applyBars` یکی باشد.

## C) تم‌ها (styles.xml — در این بیلد themes.xml وجود ندارد)
- ‏`@color/app_bg`: روشن `#F4F6FA`، شب `#080B12` (پس `windowBackground` و
  ‏`colorBackground` در هر سه AppTheme درست شدند)
- ‏`statusBarColor` و `navigationBarColor` در تم: شفاف
- ‏`windowSplashScreenBackground`: برابر `@color/app_bg` (دیگر مشکی نیست)
- ‏`android:enforceNavigationBarContrast=false`
- هیچ `windowLightStatusBar` / `windowLightNavigationBar` ثابتی در فایل‌ها نبود؛
  چیزی برای حذف نبود.

## D) وب
- ‏`html, body { background: var(--bg); }` (از قبل همین بود)
- داک: `bottom: calc(8px + env(safe-area-inset-bottom))` (قبلاً ۱۲ پیکسل بود؛
  `--dockOff` از ۱۲ به ۸ تغییر کرد و `#sbBottom` و `.dock::after` هم خودکار
  هماهنگ شدند). پس‌زمینه فقط خود کپسول داک است؛ `#sbBottom` رنگ خود صفحه است.
- تم تاریک وب هم `#080B12` شد تا با نیتیو یکی باشد.

## E) بررسی بصری (روی گوشی)
- تم روشن: ساعت و آیکون‌های بالا تیره؛ پشت و زیر داک یکدست رنگ پس‌زمینه،
  بدون مشکی و بدون نوار سفید.
- تم تاریک: آیکون‌ها سفید؛ پشت و زیر داک یکدست `#080B12`.
- صفحات خانه، جزئیات، پلیر و برگشت از پلیر.

## نصب
با همان کلید ۱٫۲٫۱۰٫۱۱/۱٫۲٫۱۰٫۱۲ امضا شده؛ مستقیم روی نسخه قبلی نصب می‌شود.
