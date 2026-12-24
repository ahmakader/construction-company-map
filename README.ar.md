<div dir="rtl">

# خريطة شركة المقاولات

[English](README.md) | **العربية**

![hero](docs/img/hero-ar.jpg)

14 ايجنت لشركات المقاولات والعقارات. بيقروا الشيتات بتاعتك، يحسبوا، يجهزوا المسودات، ويطلعوا خريطة للشركة ورسالة الصبح.
محتاج Python 3.9 او احدث بس. من غير اي مكتبات او مفاتيح API. بيانات التجربة خيالية.

![how](docs/img/how-ar.jpg)

## جربه في دقيقتين

1. نزل [Python](https://www.python.org/downloads/) (على ويندوز علم على **Add python.exe to PATH**).
2. من الصفحة دي: **Code ← Download ZIP** وفك الملف.
3. دوس مرتين على `start-windows.bat` (ويندوز) او `start-mac.command` (ماك).

![start](docs/img/start-ar.jpg)

## استخدمه على شركتك
دوس مرتين على ملف التشغيل (او `python app.py`). هتفتح صفحة: اكتب بياناتك او الصقها من Excel، دوس **حفظ** وبعدين **شغل الايجنتس**. كله على جهازك.

![صفحة البيانات](docs/img/data-page.jpg)

**الـ GPS:** الصق لينك Google Maps او الرقمين في خانة المكان. [الشرح بالصور](docs/GUIDE.ar.md).

لو بتستخدم Claude Code او Codex قوله اللي حصل بكلامك ("علي ومحمود اشتغلوا 8 ساعات في المعادي")، وهيسجله بعد ما توافق. التفاصيل في [SETUP_WITH_AI.md](SETUP_WITH_AI.md).

او من الـ Terminal:

```bash
python run.py --init my-data
python run.py --check --data my-data
python run.py --data my-data --today --open
```

الشرح خطوة بخطوة: **[docs/GUIDE.ar.md](docs/GUIDE.ar.md)** · الاعمدة: **[docs/DATA.md](docs/DATA.md)** · خلي مساعد ذكي يساعدك: **[SETUP_WITH_AI.md](SETUP_WITH_AI.md)**

## الاقسام

![departments](docs/img/departments-ar.jpg)

## الداشبورد
خريطة الايجنتس وكروت الاقسام والقرارات المستنياك وسجل الايجنتس والمسودات. دوس على اي ايجنت، وبدل بين عربي وانجليزي.


![dashboard](docs/img/dashboard-ar.jpg)

ازاي تقراه: [خطوة 10 في الشرح](docs/GUIDE.ar.md).

## خد بالك

- مفيش حاجة بتتبعت او تتدفع لوحدها. المسودات بتتحفظ في ملفات وانت تراجعها.
- بياناتك بتتحط في `my-data` وgit بيتجاهله. اوعى ترفعه على ريبو عام.
- الايجنتس قواعد مكتوبة بـ Python، مش ذكاء اصطناعي. ايجنتس Claude Code اختيارية وبتشرح النتايج.
- مفيش ربط مباشر بواتساب او GPS، انت اللي بتجيب الشيتات.
- حساب اليوميات والمستخلص تقديري (من غير ضرايب او تأمينات او سلف). راجعه مع المحاسب.
- المستخلص لمشروع واحد بس.
- ايجنتس Claude Code وملف Neo4j لسه متجربوش.

</div>
