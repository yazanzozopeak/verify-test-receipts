# Verify Test Receipts

A coding-agent skill for proving what actually ran: command, filter, result counts, environment, and the tested code state. An exit code of zero is not enough if every test was skipped.

- [Skill](SKILL.md) · [Validation notes](EVIDENCE.md)
- Run the disposable fixture with `python check-stale-receipt.py`.

## بالعربي

مهارة للتأكد إن الوكيل شغّل الاختبار فعلاً، وعلى أي نسخة، وما عم يخلط بين نجاح الاختبار وتخطّيه. المثال كمان بيبيّن كيف نتيجة قديمة بتصير غير صالحة بعد تغيير ملف مدخلات.
