<div dir="rtl">

# الشرح خطوة بخطوة

[English](GUIDE.en.md) · [الرئيسية](../README.ar.md)

## 1. نزل Python (مرة واحدة)

من [python.org](https://www.python.org/downloads/). على ويندوز علم على **Add python.exe to PATH** في اول شاشة.

## 2. نزل المشروع

من GitHub دوس **Code ← Download ZIP** وفك الملف في مكان خاص بيك، مثلا `Documents`.

## 3. افتح Terminal جوه الفولدر

- ويندوز: افتح الفولدر، اكتب `cmd` في شريط العنوان ودوس Enter. لو `python` مش شغال استخدم `py`.
- ماك: كليك يمين على الفولدر ثم New Terminal at Folder. استخدم `python3`.

## 4. شغل التجربة

```bash
python run.py --open
```

المفروض تشوف `14 agents ran` والداشبورد يفتح في المتصفح.

## 5. اعمل الشيتات بتاعتك

```bash
python run.py --init my-data
```

## 6. املا البيانات

1. افتح `my-data/company.json` بالـ Notepad واكتب اسم شركتك.
2. افتح كل ملف `.csv` بالـ Excel وضيف صفوفك تحت العناوين. متغيرش اسماء الاعمدة.
3. ابدا بـ `sites` و`workers` و`trucks` وبعدين الباقي. الحضور واليومية والبنزين لازم يستخدموا نفس الاسماء.
4. احفظ بـ **File ← Save As ← CSV UTF-8**.

الاعمدة والامثلة في [DATA.md](DATA.md). ابدا بالشيتات اللي عندك بس، الفاضي هيطلع صفر.

## 7. راجع الملفات

```bash
python run.py --check --data my-data
```

صلح اي سطر يطلعلك (اسم الملف ورقم الصف) وراجع تاني.

## 8. شغله كل يوم الصبح

```bash
python run.py --data my-data --today --open
```

او دوس مرتين على ملف التشغيل: طالما `my-data` موجود هيستخدم بياناتك وتاريخ النهارده.

## 9. النتايج فين

| الملف | فيه ايه |
|---|---|
| `my-data/out/dashboard.html` | الداشبورد وخريطة الشركة |
| `my-data/out/outbox/morning-brief.md` | تنبيهات النهارده |
| `my-data/out/outbox/reply-drafter.md` | ردود تراجعها وتبعتها بنفسك |
| `my-data/out/graph.cypher` | اختياري لـ Neo4j (لسه متجربش) |

## لو حصلت مشكلة

| اللي ظاهر | تعمل ايه |
|---|---|
| `python is not recognized` | استخدم `py` او نزل تاني مع Add to PATH |
| `No company.json` | نفذ خطوة 5 الاول |
| حروف غريبة في Excel | احفظ **CSV UTF-8** |
| `rows skipped` | اسم او قيمة مش مطابقة، اقرا الرسالة |
| الماك مانع ملف التشغيل | كليك يمين ثم Open، او `python3 run.py --open` |

</div>
