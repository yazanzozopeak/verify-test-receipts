# Verify Test Receipts

A coding-agent skill for proving what actually ran: command, filter, result counts, environment, and the tested code state. An exit code of zero is not enough if every test was skipped.

- [Skill](SKILL.md) · [Validation notes](EVIDENCE.md)
- Run the disposable fixture with `python check-stale-receipt.py`.

## بالعربي

مهارة للتأكد إن الوكيل شغّل الاختبار فعلاً، وعلى أي نسخة، وما عم يخلط بين نجاح الاختبار وتخطّيه. المثال كمان بيبيّن كيف نتيجة قديمة بتصير غير صالحة بعد تغيير ملف مدخلات.

## Related ZoZoPeak projects | مشاريع ZoZoPeak المرتبطة

- [Agent Skills Lab — broader QA workflows](https://github.com/yazanzozopeak/agent-skills-lab)
- [Stabilize Playwright Visual Tests — image comparison checks](https://github.com/yazanzozopeak/stabilize-visual-tests)
- [Public project directory | دليل جميع المشاريع العامة](https://github.com/yazanzozopeak/zozopeak-tools-showcase/blob/main/PROJECTS.md)

