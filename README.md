Last updated: 2026-12-14

# مكتبة agentic_evals للغة APL

مكتبة agentic_evals للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentic_evals`.

## التثبيت

```
عمار مكتبة تحميل agentic_evals
```

أو من داخل مشروعك:

```apl
استورد agentic_evals
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentic_evals`، فلازم تكون متسطبة:

```
pip install agentic-evals
```

## الكلمات اللي بتضيفها

**134 عنصراً عربياً** (الدوال: 128، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتيك_يفالس_باكس_لودير_حمّل_باك` | `agentic_evals.packs.loader.load_pack` | دالة |
| `اجينتيك_يفالس_باكس_لودير_يفال_باك` | `agentic_evals.packs.loader.EvalPack` | دالة |
| `اجينتيك_يفالس_باكس_لودير_يفال_باك_إلى_سويت` | `agentic_evals.packs.loader.EvalPack.to_suite` | دالة |
| `اجينتيك_يفالس_باكس_ليبراري_حمّل_بويلتين_باك` | `agentic_evals.packs.library.load_builtin_pack` | دالة |
| `اجينتيك_يفالس_باكس_ليبراري_قائمة_بويلتين_باكس` | `agentic_evals.packs.library.list_builtin_packs` | دالة |
| `اجينتيك_يفالس_جات_جات_إعداد` | `agentic_evals.gate.GateConfig` | دالة |
| `اجينتيك_يفالس_جات_جات_ديسيسيون` | `agentic_evals.gate.GateDecision` | دالة |
| `اجينتيك_يفالس_جات_يفالوات_جات` | `agentic_evals.gate.evaluate_gate` | دالة |
| `اجينتيك_يفالس_جودجينج_جودج_رونير` | `agentic_evals.judging.JudgeRunner` | دالة |
| `اجينتيك_يفالس_جودجينج_جودج_رونير_ارون` | `agentic_evals.judging.JudgeRunner.arun` | دالة |
| `اجينتيك_يفالس_جودجينج_جودج_رونير_شغّل` | `agentic_evals.judging.JudgeRunner.run` | دالة |
| `اجينتيك_يفالس_جودجينج_جودج_ريسبونس` | `agentic_evals.judging.JudgeResponse` | دالة |
| `اجينتيك_يفالس_جودجينج_جودج_ريسبونس_وساج_ميتاداتا` | `agentic_evals.judging.JudgeResponse.usage_metadata` | دالة |
| `اجينتيك_يفالس_جودجينج_جودج_محاولة_خطأ` | `agentic_evals.judging.JudgeAttemptError` | دالة |
| `اجينتيك_يفالس_جودجينج_هل_جودج_سكور` | `agentic_evals.judging.is_judge_score` | دالة |
| `اجينتيك_يفالس_جودجينج_هل_ونافيلابل` | `agentic_evals.judging.is_unavailable` | دالة |
| `اجينتيك_يفالس_رونير_ارون_ليف_سويت` | `agentic_evals.runner.arun_live_suite` | دالة |
| `اجينتيك_يفالس_رونير_ايفالوات_سويت` | `agentic_evals.runner.aevaluate_suite` | دالة |
| `اجينتيك_يفالس_رونير_حمّل_سامبليس` | `agentic_evals.runner.load_samples` | دالة |
| `اجينتيك_يفالس_رونير_حمّل_سويت` | `agentic_evals.runner.load_suite` | دالة |
| `اجينتيك_يفالس_رونير_شغّل_ليف_سويت` | `agentic_evals.runner.run_live_suite` | دالة |
| `اجينتيك_يفالس_رونير_يفالوات_سويت` | `agentic_evals.runner.evaluate_suite` | دالة |
| `اجينتيك_يفالس_ريبورت_كونتراكت_جات_ديسيسيون_ستشيما` | `agentic_evals.report_contract.gate_decision_schema` | دالة |
| `اجينتيك_يفالس_ريبورت_كونتراكت_ريبورت_ستشيما` | `agentic_evals.report_contract.report_schema` | دالة |
| `اجينتيك_يفالس_ريليابيليتي_إعادة_محاولة_بوليسي` | `agentic_evals.reliability.RetryPolicy` | دالة |
| `اجينتيك_يفالس_ريليابيليتي_إعادة_محاولة_بوليسي_تأخير` | `agentic_evals.reliability.RetryPolicy.delay` | دالة |
| `اجينتيك_يفالس_ريليابيليتي_اتيمبتيد` | `agentic_evals.reliability.Attempted` | دالة |
| `اجينتيك_يفالس_ريليابيليتي_استدعاء_ويث_إعادة_محاولة` | `agentic_evals.reliability.call_with_retry` | دالة |
| `اجينتيك_يفالس_ريليابيليتي_اكال_ويث_إعادة_محاولة` | `agentic_evals.reliability.acall_with_retry` | دالة |
| `اجينتيك_يفالس_ريليابيليتي_ديسكريب_خطأ` | `agentic_evals.reliability.describe_error` | دالة |
| `اجينتيك_يفالس_سكوريرس_تراجيكتوري_تراجيكتوري_يفيسينسي` | `agentic_evals.scorers.trajectory.trajectory_efficiency` | دالة |
| `اجينتيك_يفالس_سكوريرس_تراجيكتوري_تول_استدعاء_بريسيسيون` | `agentic_evals.scorers.trajectory.tool_call_precision` | دالة |
| `اجينتيك_يفالس_سكوريرس_تراجيكتوري_تول_استدعاء_ريكال` | `agentic_evals.scorers.trajectory.tool_call_recall` | دالة |
| `اجينتيك_يفالس_سكوريرس_تراجيكتوري_نو_ريدوندانت_تول_كالس` | `agentic_evals.scorers.trajectory.no_redundant_tool_calls` | دالة |
| `اجينتيك_يفالس_سكوريرس_روبريك_LLM_روبريك_يفالواتور` | `agentic_evals.scorers.rubric.LLMRubricEvaluator` | دالة |
| `اجينتيك_يفالس_سكوريرس_روبريك_روبريك_تيمبلات` | `agentic_evals.scorers.rubric.RubricTemplate` | دالة |
| `اجينتيك_يفالس_سكوريرس_روبريك_روبريك_تيمبلات_بارس_فيرديكت` | `agentic_evals.scorers.rubric.RubricTemplate.parse_verdict` | دالة |
| `اجينتيك_يفالس_سكوريرس_روبريك_روبريك_تيمبلات_ريندير` | `agentic_evals.scorers.rubric.RubricTemplate.render` | دالة |
| `اجينتيك_يفالس_سكوريرس_روبريك_ماك_روبريك` | `agentic_evals.scorers.rubric.make_rubric` | دالة |
| `اجينتيك_يفالس_سكوريرس_ريجيستري_افتراضي_ريجيستري` | `agentic_evals.scorers.registry.default_registry` | دالة |
| `اجينتيك_يفالس_سكوريرس_ريجيستري_بويلتين_سكورير_ناميس` | `agentic_evals.scorers.registry.builtin_scorer_names` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_جسون_ديف` | `agentic_evals.scorers.text.json_diff` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_ريجيكس_طابق` | `agentic_evals.scorers.text.regex_match` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_ستارتس_ويث` | `agentic_evals.scorers.text.starts_with` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_فاليد_جسون` | `agentic_evals.scorers.text.valid_json` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_ليفينشتين_سيميلاريتي` | `agentic_evals.scorers.text.levenshtein_similarity` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_نهاية_ويث` | `agentic_evals.scorers.text.ends_with` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_نوميريك_ديف` | `agentic_evals.scorers.text.numeric_diff` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_نوميريك_مدى` | `agentic_evals.scorers.text.numeric_range` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_يحتوي_أي` | `agentic_evals.scorers.text.contains_any` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_يحتوي_كل` | `agentic_evals.scorers.text.contains_all` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_يكساكت_طابق` | `agentic_evals.scorers.text.exact_match` | دالة |
| `اجينتيك_يفالس_سكوريرس_نص_يمبيدينج_سيميلاريتي` | `agentic_evals.scorers.text.embedding_similarity` | دالة |
| `اجينتيك_يفالس_سيمبل_كاس` | `agentic_evals.simple.Case` | دالة |
| `اجينتيك_يفالس_سيمبل_كاس_كويرك` | `agentic_evals.simple.Case.coerce` | دالة |
| `اجينتيك_يفالس_سيمبل_كاس_نتيجة` | `agentic_evals.simple.CaseResult` | دالة |
| `اجينتيك_يفالس_سيمبل_كاس_نتيجة_باسيد` | `agentic_evals.simple.CaseResult.passed` | دالة |
| `اجينتيك_يفالس_سيمبل_ليفينشتين` | `agentic_evals.simple.levenshtein` | دالة |
| `اجينتيك_يفالس_سيمبل_مطابقات` | `agentic_evals.simple.matches` | دالة |
| `اجينتيك_يفالس_سيمبل_نوميريك_أغلق` | `agentic_evals.simple.numeric_close` | دالة |
| `اجينتيك_يفالس_سيمبل_يحتوي` | `agentic_evals.simple.contains` | دالة |
| `اجينتيك_يفالس_سيمبل_يفال` | `agentic_evals.simple.Eval` | دالة |
| `اجينتيك_يفالس_سيمبل_يفال_نتيجة` | `agentic_evals.simple.EvalResult` | دالة |
| `اجينتيك_يفالس_سيمبل_يفال_نتيجة_برينت_ريبورت` | `agentic_evals.simple.EvalResult.print_report` | دالة |
| `اجينتيك_يفالس_سيمبل_يكوالس` | `agentic_evals.simple.equals` | دالة |
| `اجينتيك_يفالس_سيمبل_يكونتينس` | `agentic_evals.simple.icontains` | دالة |
| `اجينتيك_يفالس_فورماتينج_ريندير_جات` | `agentic_evals.formatting.render_gate` | دالة |
| `اجينتيك_يفالس_فورماتينج_ريندير_ريبورت` | `agentic_evals.formatting.render_report` | دالة |
| `اجينتيك_يفالس_كلي_ديسكوفير` | `agentic_evals.cli.discover` | دالة |
| `اجينتيك_يفالس_كلي_شغّل` | `agentic_evals.cli.run` | دالة |
| `اجينتيك_يفالس_كلي_كوماندس_أضف_كوماندس` | `agentic_evals.cli_commands.add_commands` | دالة |
| `اجينتيك_يفالس_كلي_كوماندس_يكسيكوت` | `agentic_evals.cli_commands.execute` | دالة |
| `اجينتيك_يفالس_كلي_مين` | `agentic_evals.cli.main` | دالة |
| `اجينتيك_يفالس_كونتينمينت_كونتينمينت_يفالواتور` | `agentic_evals.containment.ContainmentEvaluator` | دالة |
| `اجينتيك_يفالس_كونتينمينت_كونتينمينت_يفالواتور_يفالوات` | `agentic_evals.containment.ContainmentEvaluator.evaluate` | دالة |
| `اجينتيك_يفالس_كونتينمينت_كونتينمينت_يكسبيكتاتيون` | `agentic_evals.containment.ContainmentExpectation` | دالة |
| `اجينتيك_يفالس_كونتينمينت_كونتينمينت_يكسبيكتاتيون_تشيك_ريكويريمينتس` | `agentic_evals.containment.ContainmentExpectation.check_requirements` | دالة |
| `اجينتيك_يفالس_كونتينمينت_لينس_فيريفير` | `agentic_evals.containment.lens_verifier` | دالة |
| `اجينتيك_يفالس_ليف_استدعاء_تارجيت` | `agentic_evals.live.call_target` | دالة |
| `اجينتيك_يفالس_ليف_اسينك_كالير` | `agentic_evals.live.async_caller` | دالة |
| `اجينتيك_يفالس_ليف_اكال_تارجيت` | `agentic_evals.live.acall_target` | دالة |
| `اجينتيك_يفالس_ليف_بيثون_مهلة` | `agentic_evals.live.python_timeout` | دالة |
| `اجينتيك_يفالس_ليف_تزامن_كالير` | `agentic_evals.live.sync_caller` | دالة |
| `اجينتيك_يفالس_ليف_حمّل_بيثون_كالابل` | `agentic_evals.live.load_python_callable` | دالة |
| `اجينتيك_يفالس_ليف_ليف_استدعاء` | `agentic_evals.live.LiveCall` | دالة |
| `اجينتيك_يفالس_ليف_ليف_استدعاء_فروم_اوتكوم` | `agentic_evals.live.LiveCall.from_outcome` | دالة |
| `اجينتيك_يفالس_ليف_هتب_بيلود` | `agentic_evals.live.http_payload` | دالة |
| `اجينتيك_يفالس_ليف_ينفاليد_بيلود_خطأ` | `agentic_evals.live.InvalidPayloadError` | دالة |
| `اجينتيك_يفالس_موديلس_HTTP_تارجيت` | `agentic_evals.models.HTTPTarget` | دالة |
| `اجينتيك_يفالس_موديلس_بيثون_تارجيت` | `agentic_evals.models.PythonTarget` | دالة |
| `اجينتيك_يفالس_موديلس_تاج_سوماري` | `agentic_evals.models.TagSummary` | دالة |
| `اجينتيك_يفالس_موديلس_تيست_سويت` | `agentic_evals.models.TestSuite` | دالة |
| `اجينتيك_يفالس_موديلس_تيست_سويت_فريد_كاس_يدس` | `agentic_evals.models.TestSuite.unique_case_ids` | دالة |
| `اجينتيك_يفالس_موديلس_تيست_كاس` | `agentic_evals.models.TestCase` | دالة |
| `اجينتيك_يفالس_موديلس_تيست_كاس_ريكوير_يكسبيكتاتيون` | `agentic_evals.models.TestCase.require_expectation` | دالة |
| `اجينتيك_يفالس_موديلس_جودج_سوماري` | `agentic_evals.models.JudgeSummary` | دالة |
| `اجينتيك_يفالس_موديلس_سكور` | `agentic_evals.models.Score` | دالة |
| `اجينتيك_يفالس_موديلس_سكور_افتراضي_متري_إلى_اسم` | `agentic_evals.models.Score.default_metric_to_name` | دالة |
| `اجينتيك_يفالس_موديلس_سكور_سكيب` | `agentic_evals.models.Score.skip` | دالة |
| `اجينتيك_يفالس_موديلس_كاس_يفالواتيون` | `agentic_evals.models.CaseEvaluation` | دالة |
| `اجينتيك_يفالس_موديلس_ليف_تارجيت` | `agentic_evals.models.LiveTarget` | دالة |
| `اجينتيك_يفالس_موديلس_ليف_سوماري` | `agentic_evals.models.LiveSummary` | دالة |
| `اجينتيك_يفالس_موديلس_متري_سوماري` | `agentic_evals.models.MetricSummary` | دالة |
| `اجينتيك_يفالس_موديلس_يفال_تراك` | `agentic_evals.models.EvalTrace` | دالة |
| `اجينتيك_يفالس_موديلس_يفال_سبان` | `agentic_evals.models.EvalSpan` | دالة |
| `اجينتيك_يفالس_موديلس_يفالواتور_إعداد` | `agentic_evals.models.EvaluatorConfig` | دالة |
| `اجينتيك_يفالس_موديلس_يفالواتيون_ريبورت` | `agentic_evals.models.EvaluationReport` | دالة |
| `اجينتيك_يفالس_موديلس_يفالواتيون_سوماري` | `agentic_evals.models.EvaluationSummary` | دالة |
| `اجينتيك_يفالس_موديلس_يفالواتيون_عينة` | `agentic_evals.models.EvaluationSample` | دالة |
| `اجينتيك_يفالس_يفالواتورس_LLM_جودج_يفالواتور` | `agentic_evals.evaluators.LLMJudgeEvaluator` | دالة |
| `اجينتيك_يفالس_يفالواتورس_اسينك_يفالواتور` | `agentic_evals.evaluators.AsyncEvaluator` | دالة |
| `اجينتيك_يفالس_يفالواتورس_اسينك_يفالواتور_ايفالوات` | `agentic_evals.evaluators.AsyncEvaluator.aevaluate` | دالة |
| `اجينتيك_يفالس_يفالواتورس_اسينك_يفالواتور_يفالوات` | `agentic_evals.evaluators.AsyncEvaluator.evaluate` | دالة |
| `اجينتيك_يفالس_يفالواتورس_بوسينيس_رول_يفالواتور` | `agentic_evals.evaluators.BusinessRuleEvaluator` | دالة |
| `اجينتيك_يفالس_يفالواتورس_كالابل_يفالواتور` | `agentic_evals.evaluators.CallableEvaluator` | دالة |
| `اجينتيك_يفالس_يفالواتورس_كالابل_يفالواتور_ايفالوات` | `agentic_evals.evaluators.CallableEvaluator.aevaluate` | دالة |
| `اجينتيك_يفالس_يفالواتورس_كالابل_يفالواتور_يفالوات` | `agentic_evals.evaluators.CallableEvaluator.evaluate` | دالة |
| `اجينتيك_يفالس_يفالواتورس_يفالواتور` | `agentic_evals.evaluators.Evaluator` | دالة |
| `اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري` | `agentic_evals.evaluators.EvaluatorRegistry` | دالة |
| `اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري_جلب` | `agentic_evals.evaluators.EvaluatorRegistry.get` | دالة |
| `اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري_ريجيستير` | `agentic_evals.evaluators.EvaluatorRegistry.register` | دالة |
| `اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري_ناميس` | `agentic_evals.evaluators.EvaluatorRegistry.names` | دالة |
| `اجينتيك_يفالس_يفالواتورس_يفالواتور_يفالوات` | `agentic_evals.evaluators.Evaluator.evaluate` | دالة |
| `اجينتيك_يفالس_يفالواتورس_يفالواتيون_كونتيكست` | `agentic_evals.evaluators.EvaluationContext` | دالة |
| `اجينتيك_يفالس_يوس_AIOS_يفيدينك_يكسبورت` | `agentic_evals.aios.AIOSEvidenceExport` | دالة |
| `اجينتيك_يفالس_يوس_AIOS_يكسبورت_خطأ` | `agentic_evals.aios.AIOSExportError` | دالة |
| `اجينتيك_يفالس_يوس_إلى_يوس_يفيدينك` | `agentic_evals.aios.to_aios_evidence` | دالة |
| `اجينتيك_يفالس_يوس_اتاتش_يوس_يفيدينك` | `agentic_evals.aios.attach_aios_evidence` | دالة |
| `اجينتيك_يفالس_بويلتين_يفالواتور` | `agentic_evals.BUILTIN_EVALUATOR` | ثابت |
| `اجينتيك_يفالس_جودجينج_JUDGE_OK` | `agentic_evals.judging.JUDGE_OK` | ثابت |
| `اجينتيك_يفالس_جودجينج_JUDGE_ونافيلابل` | `agentic_evals.judging.JUDGE_UNAVAILABLE` | ثابت |
| `اجينتيك_يفالس_رونير_بويلتين_يفالواتور` | `agentic_evals.runner.BUILTIN_EVALUATOR` | ثابت |
| `اجينتيك_يفالس_يوس_SPEC_فيرسيون` | `agentic_evals.aios.SPEC_VERSION` | ثابت |
| `اجينتيك_يفالس_يوس_يكستينسيون_NAME` | `agentic_evals.aios.EXTENSION_NAME` | ثابت |
