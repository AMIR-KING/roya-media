# Roya Media 1.2.10.16 — رفع کرش applyBars

## مشکل
نسخه ۱٫۲٫۱۰٫۱۴ و ۱٫۲٫۱۰٫۱۵ موقع برگشتن به برنامه (onResume) کرش می‌کردند:

```
java.lang.IncompatibleClassChangeError: Found interface
android.view.WindowInsetsController, but class was expected
    at MainActivity.applyBars(MainActivity.java:54)
    at MainActivity.onResume(MainActivity.java:2231)
```

علت: `WindowInsetsController` یک اینترفیس است و متدهایش باید با
`invoke-interface` صدا زده شوند، نه `invoke-virtual`. در پچ ۱٫۲٫۱۰٫۱۳
اشتباهاً `invoke-virtual` نوشته شده بود. در `onCreate` خطا گرفته می‌شد
(try/catch موجود) ولی در `onResume` try/catch نیست و برنامه کرش می‌کرد.

## تغییر
- در `applyBars` فراخوانی `setSystemBarsAppearance` از `invoke-virtual`
  به `invoke-interface` عوض شد (بقیه جای‌های فایل از قبل درست بودند).
- اسکریپت `patch_263_smali.py` هم اصلاح شد که این اشتباه برنگردد.
- هیچ تغییر دیگری نسبت به ۱٫۲٫۱۰٫۱۵ نیست؛ دانلود پس‌زمینه همان
  هر ۲ ساعت و فقط روی وای‌فای است.

نسخه ۱٫۲٫۱۰٫۱۶، کد ۱۵۸، با همان کلید امضا شده و مستقیم روی نسخه قبلی
نصب می‌شود.
