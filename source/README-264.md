# Roya Media 1.2.10.14 — رفع کرش ۱٫۲٫۱۰٫۱۳

## علت کرش
۱٫۲٫۱۰٫۱۳ موقع `onResume` کرش می‌کرد:

```
java.lang.IncompatibleClassChangeError:
The method 'void ...MainActivity.applyBars(boolean)' was expected to be of
type direct but instead was found to be of type virtual
    at ...MainActivity.onResume(MainActivity.java:2231)
```

علت اشتباه من بود: متد `applyBars` را مجازی (package-visible) تعریف کرده بودم
تا Runnable بریج بتواند آن را صدا بزند، ولی از `onCreate` و `onResume` با
`invoke-direct` صدا زده بودم. در DEX، `invoke-direct` فقط برای متدهای
خصوصی (direct) مجاز است؛ صدا زدن متد مجازی با آن همین خطا را می‌دهد.
(در `onCreate` خطا داخل try/catch موجود گرفته شد و برنامه با مسیر retry
ادامه داد؛ در `onResume` هیچ try نبود و کرش کرد.)

## رفع
هر سه صدا زدن `applyBars` حالا `invoke-virtual` است:
- `onCreate` و `onResume` در `MainActivity`
- `run()` در `MainActivity$NativeBridge$300`
- `isDarkTheme` خصوصی است و درست با `invoke-direct` صدا زده می‌شود.

اسکریپت `patch-263-smali.py` هم اصلاح شد تا این اشتباه تکرار نشود.

## بقیه
هیچ تغییر دیگری نسبت به ۱٫۲٫۱۰٫۱۳ نیست؛ همان فیکس نیتیو (applyBars،
لبه‌به‌لبه، تم‌ها، داک ۸ پیکسل). نسخه ۱٫۲٫۱۰٫۱۴، کد ۱۵۶، با همان کلید
امضا شده و مستقیم روی نسخه قبلی نصب می‌شود.
