# Tuctf

دليل عربي لمسابقة TUCTF (نادي CTF في جامعة تولسا): أنواع التحديات، وكيف تُحل، مع تحديات تدريبية تعمل على جهازك بلا إنترنت.

*English: an Arabic guide to TUCTF (run by the University of Tulsa CTF club), with offline practice challenges modeled on its categories.*

## المحتويات

| المسار | ما فيه |
| --- | --- |
| [`article/index.html`](article/index.html) | المقال العربي: الفئات وشرح حلول تحديات حقيقية من 2023 وشرح التحديات المحلية. حمّل المستودع وافتح الملف في المتصفح. |
| [`writeups/index.html`](writeups/index.html) | شرح عربي مصوَّر لثغرة كل تحدٍّ من الثمانية، خطوة بخطوة، بتصميم أنيق. ابدأ منها إن لم تفهم الحل. |
| [`research/notes.md`](research/notes.md) | ملاحظات البحث والمصادر (بالإنجليزية). |
| [`challenges/`](challenges/) | ثمانية تحديات تدريبية، كل واحد مع مجلد `solution/` للحل المرجعي. |
| [`selftest.py`](selftest.py) | يشغّل كل الحلول المرجعية ويتأكد أنها تعمل. |

## التشغيل

المطلوب Python 3 فقط. `gcc` و`git` اختياريان.

```
git clone https://github.com/hvvvvvvvvvk/Tuctf.git
cd Tuctf
python3 selftest.py          # يجب أن ترى PASS لكل تحدٍّ
```

لتلعب بنفسك، ادخل مجلد التحدي واقرأ `README.md` فيه، وتجنّب فتح `solution/` حتى تحاول.

| التحدي | الفئة | التشغيل |
| --- | --- | --- |
| `challenges/web/aspiring_calculator` | Web | `python3 server.py` ثم `http://127.0.0.1:8001` |
| `challenges/pwn/hidden_value` | Pwn | `gcc -w -fno-stack-protector -o hidden_value hidden_value.c && ./hidden_value` (أو `python3 hidden_value_sim.py`) |
| `challenges/rev/try_debug_me` | Reverse | `python3 try_debug_me.py` |
| `challenges/crypto/table_encryption` | Crypto | حلل الملف `table_encryption.xml.enc` |
| `challenges/forensics/swamp_layers` | Forensics | حلل الملف `swamp` |
| `challenges/forensics/state_of_the_git` | Forensics | `tar xzf state_of_the_git.tar.gz` |
| `challenges/misc/secret_agent` | Misc / Programming | اقرأ `graph.txt`، ثم `python3 check.py مسارك` |
| `challenges/misc/combination_lock` | Misc / Programming | `python3 server.py` ثم `nc 127.0.0.1 8002` |

الخوادم تستمع على `127.0.0.1` فقط. لا شيء هنا يتصل بالإنترنت أو بخوادم TUCTF.

## ملاحظات

- هذه تحديات كتبتُها بنفسي على غرار فئات TUCTF. ليست نسخاً من ملفات المسابقة، والأعلام من اختياري.
- المقال يشرح تحديات من نسخة 2023 المنتهية فقط. قواعد TUCTF تطلب إبقاء الحلول خاصة حتى تنتهي كل نسخة، ولا يتناول المستودع نسخة 2026 الجارية.
- الأعلام الحقيقية للمسابقة غير مذكورة.
