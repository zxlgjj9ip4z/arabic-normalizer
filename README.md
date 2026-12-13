# arabic-normalizer

A small Python library and command-line tool that normalises Arabic text, so
that the same word written in different ways compares equal.

[بالعربية ↓](#بالعربية)

```python
>>> from arabic_normalizer import normalize
>>> normalize("مُحَمَّد")
'محمد'
```

## The problem

Arabic text arrives in more than one shape. The same name, the same plate
number, the same word can be written several ways and still be the same text:

- `أحمد` / `احمد` / `إحمد` — the alef is written with a hamza above, a hamza
  below, a maddah, or plain.
- `مصطفى` / `مصطفي` — final alef maqsura or final ya.
- `مُحَمَّد` / `محمد` — with or without harakat (tashkeel).
- `محـــمد` / `محمد` — with or without tatweel (the elongation character ـ).
- `٤٢٣٥` / `4235` — Arabic-Indic digits or Latin digits.

This matters as soon as you compare strings. Two plate numbers that a person
reads as identical fail an equality check; a search for a name misses the row
that was typed with a different alef. `arabic-normalizer` reduces those forms
to one, so comparison and matching work.

It does one thing and tries to do it correctly: a single `normalize()` function
with explicit switches, and a CLI over the same code.

## What it does

| Rule | Default | Turn it off / on |
| --- | --- | --- |
| Unify alef forms: `آ أ إ ٱ` → `ا` | on | `unify_alef=False`, `--no-alef` |
| Unify alef maqsura: `ى` → `ي` | on | `unify_ya=False`, `--no-ya` |
| Unify hamza carriers: `ؤ` → `و`, `ئ` → `ي` | on | `unify_hamza=False`, `--no-hamza` |
| Map ta marbuta: `ة` → `ه` | **off** | `ta_marbuta=True`, `--ta-marbuta` |
| Strip tashkeel (harakat, tanween, shadda, sukun, superscript alef, Quranic marks) | on | `strip_tashkeel=False`, `--keep-tashkeel` |
| Strip tatweel `ـ` | on | `strip_tatweel=False`, `--keep-tatweel` |
| Digits: keep, or convert | `keep` | `digits="latin"`/`"arabic"`, `--digits` |

Digit conversion covers Arabic-Indic `٠١٢٣٤٥٦٧٨٩` (U+0660–U+0669) and Extended
Arabic-Indic `۰۱۲۳۴۵۶۷۸۹` (U+06F0–U+06F9). Converting **to Latin** also turns
the Arabic decimal separator `٫` into `.` and the Arabic thousands separator
`٬` into `,`. Converting **to Arabic-Indic** changes digits only and leaves
punctuation alone, so `"12.5"` becomes `"١٢.٥"` with an ASCII period.

Text is normalised to Unicode NFC first, so a decomposed alef + combining hamza
is treated as `أ` and then unified, instead of losing its hamza with the
tashkeel.

Ta marbuta is off by default because `ة` → `ه` changes the word rather than
only its spelling; turn it on when you want the loosest comparison.

## Install

Not on PyPI. Install from the repository:

```bash
git clone https://github.com/zxlgjj9ip4z/arabic-normalizer.git
cd arabic-normalizer
pip install .
```

Python 3.9 or newer. No dependencies.

## Python API

```python
from arabic_normalizer import normalize, to_latin_digits, to_arabic_digits

normalize("أحمد إبراهيم")                    # 'احمد ابراهيم'
normalize("مُحَمَّدٌ")                        # 'محمد'
normalize("مصطفى")                           # 'مصطفي'
normalize("مدرسة")                           # 'مدرسة'   (ة is kept by default)
normalize("مدرسة", ta_marbuta=True)          # 'مدرسه'
normalize("محـــمد")                         # 'محمد'
normalize("مُحَمَّد", strip_tashkeel=False)   # 'مُحَمَّد'
normalize("لوحة ٤٢٣٥", digits="latin")        # 'لوحة 4235'
normalize("2026", digits="arabic")           # '٢٠٢٦'

to_latin_digits("١٢٫٥")                      # '12.5'
to_arabic_digits("2026")                     # '٢٠٢٦'
```

Comparing the same plate number written two ways:

```python
>>> normalize("أ ب ج ٤٢٣٥", digits="latin") == normalize("ا ب ج 4235", digits="latin")
True
```

`normalize()` raises `TypeError` for a non-string argument and `ValueError` for
an unknown `digits` mode.

## Command line

```console
$ arabic-normalize "مُحَمَّدٌ"
محمد

$ arabic-normalize --digits latin "لوحة ٤٢٣٥"
لوحة 4235

$ arabic-normalize --keep-tashkeel "مُحَمَّد"
مُحَمَّد

$ arabic-normalize --ta-marbuta "مدرسة"
مدرسه

$ echo "مصطفى" | arabic-normalize
مصطفي

$ arabic-normalize --file input.txt > normalized.txt
```

Without arguments the tool reads standard input. Several arguments are joined
with a single space. Output always ends with a newline.

Options: `--digits {keep,latin,arabic}`, `--ta-marbuta`, `--keep-tashkeel`,
`--keep-tatweel`, `--no-alef`, `--no-ya`, `--no-hamza`, `-f/--file`,
`--version`. Run `arabic-normalize --help` for the full list.

## What it does not do

Kept out on purpose, so the tool stays small and predictable:

- No spelling correction, stemming, tokenising or diacritic restoration.
  `normalize()` never adds harakat.
- A standalone hamza `ء` is left as it is (`شيء` stays `شيء`). Only the hamza
  carriers `ؤ` and `ئ` are unified.
- Persian and Urdu letter variants are not folded into Arabic ones: `ک` and `ی`
  are left alone, as is `ھ`.
- Whitespace, punctuation and Arabic letter variants beyond the table above are
  untouched. `،` is not changed to `,`.

## Tests

```bash
pip install -e ".[dev]"
python -m pytest
```

52 tests covering every rule, the digit conversions, idempotency and the CLI.

## License

MIT. See [LICENSE](LICENSE).

## بالعربية

مكتبة بايثون صغيرة وأداة سطر أوامر لتوحيد شكل النص العربي، بحيث يصبح النص نفسه
الذي يُكتب بأشكال مختلفة متساويًا عند المقارنة.

### المشكلة

النص العربي يوصل بأكثر من شكل. الاسم الواحد أو رقم اللوحة الواحد يمكن كتابته
بطرق مختلفة وهو نفس النص:

- `أحمد` و`احمد` و`إحمد`: الألف مكتوبة بهمزة فوق أو همزة تحت أو مدّة أو ألف
  عادية.
- `مصطفى` و`مصطفي`: ألف مقصورة أو ياء في آخر الكلمة.
- `مُحَمَّد` و`محمد`: بتشكيل أو من دونه.
- `محـــمد` و`محمد`: بالتطويل (ـ) أو من دونه.
- `٤٢٣٥` و`4235`: أرقام هندية أو أرقام لاتينية.

المشكلة تظهر أول ما تقارن النصوص: رقمان يقرأهما الإنسان متطابقين يفشل بينهما
فحص المساواة، والبحث عن اسم لا يجد الصف المكتوب بألف مختلفة.
`arabic-normalizer` يرجّع هذه الأشكال إلى شكل واحد، فتعمل المقارنة والمطابقة.

### ماذا يفعل

| القاعدة | الافتراضي | للإيقاف أو التشغيل |
| --- | --- | --- |
| توحيد الألف: `آ أ إ ٱ` ← `ا` | مفعّل | `unify_alef=False` أو `--no-alef` |
| توحيد الألف المقصورة: `ى` ← `ي` | مفعّل | `unify_ya=False` أو `--no-ya` |
| توحيد الهمزة على الحرف: `ؤ` ← `و` و`ئ` ← `ي` | مفعّل | `unify_hamza=False` أو `--no-hamza` |
| تحويل التاء المربوطة: `ة` ← `ه` | **متوقف** | `ta_marbuta=True` أو `--ta-marbuta` |
| إزالة التشكيل (الحركات والتنوين والشدة والسكون والألف الخنجرية وعلامات المصحف) | مفعّل | `strip_tashkeel=False` أو `--keep-tashkeel` |
| إزالة التطويل `ـ` | مفعّل | `strip_tatweel=False` أو `--keep-tatweel` |
| الأرقام: تُترك أو تُحوَّل | `keep` | `digits="latin"` أو `"arabic"`، و`--digits` |

تحويل الأرقام يشمل الأرقام الهندية `٠١٢٣٤٥٦٧٨٩` والأرقام الهندية الممتدة
`۰۱۲۳۴۵۶۷۸۹`. التحويل **إلى اللاتينية** يحوّل كذلك الفاصلة العشرية `٫` إلى `.`
وفاصلة الآلاف `٬` إلى `,`. أما التحويل **إلى الهندية** فيغيّر الأرقام فقط
ويترك علامات الترقيم، فيصبح `"12.5"` هو `"١٢.٥"` بنقطة لاتينية.

يُطبَّع النص إلى صيغة Unicode NFC أولًا، فتُعامَل الألف المتفككة مع همزة فوقها
كأنها `أ` ثم تُوحَّد، بدل أن تفقد همزتها مع التشكيل.

التاء المربوطة متوقفة افتراضيًا لأن تحويل `ة` إلى `ه` يغيّر الكلمة لا رسمها
فقط؛ شغّلها عندما تريد مقارنة أكثر تسامحًا.

### التركيب

المكتبة غير منشورة على PyPI. ركّبها من المستودع:

```bash
git clone https://github.com/zxlgjj9ip4z/arabic-normalizer.git
cd arabic-normalizer
pip install .
```

بايثون 3.9 أو أحدث. بدون أي اعتماديات خارجية.

### الاستخدام في بايثون

```python
from arabic_normalizer import normalize

normalize("أحمد إبراهيم")                   # 'احمد ابراهيم'
normalize("مُحَمَّدٌ")                       # 'محمد'
normalize("مصطفى")                          # 'مصطفي'
normalize("مدرسة")                          # 'مدرسة'
normalize("مدرسة", ta_marbuta=True)         # 'مدرسه'
normalize("لوحة ٤٢٣٥", digits="latin")       # 'لوحة 4235'
```

مقارنة رقم لوحة مكتوب بطريقتين:

```python
>>> normalize("أ ب ج ٤٢٣٥", digits="latin") == normalize("ا ب ج 4235", digits="latin")
True
```

### سطر الأوامر

```console
$ arabic-normalize "مُحَمَّدٌ"
محمد

$ arabic-normalize --digits latin "لوحة ٤٢٣٥"
لوحة 4235

$ echo "مصطفى" | arabic-normalize
مصطفي
```

بدون معاملات تقرأ الأداة من المدخل القياسي. عدة معاملات تُجمع بمسافة واحدة.
الخيارات: `--digits`، `--ta-marbuta`، `--keep-tashkeel`، `--keep-tatweel`،
`--no-alef`، `--no-ya`، `--no-hamza`، `--file`، `--version`.

### ما لا يفعله

متروك خارج النطاق عن قصد ليبقى صغيرًا ومتوقعًا:

- لا تصحيح إملائي ولا تجذيع ولا تقطيع ولا استرجاع للتشكيل. الدالة لا تضيف
  حركات.
- الهمزة المفردة `ء` تُترك كما هي (`شيء` تبقى `شيء`)، ويُوحَّد فقط ما كان على
  حرف: `ؤ` و`ئ`.
- لا تُطبَّع الحروف الفارسية والأردية إلى العربية: `ک` و`ی` تُتركان، وكذلك `ھ`.
- المسافات وعلامات الترقيم لا تُمسّ. الفاصلة العربية `،` لا تُحوَّل إلى `,`.

### الاختبارات

```bash
pip install -e ".[dev]"
python -m pytest
```

52 اختبارًا تغطي كل قاعدة وتحويلات الأرقام وثبات الناتج وأداة سطر الأوامر.

### الرخصة

MIT. راجع [LICENSE](LICENSE).
