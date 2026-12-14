"""مولّد تلقائياً — مكتبة agentic_evals لـ APL.

مكتبة agentic_evals للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentic_evals، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTIC_EVALS_FUNCS = {
    "اجينتيك_يفالس_باكس_لودير_حمّل_باك": "agentic_evals.packs.loader.load_pack",
    "اجينتيك_يفالس_باكس_لودير_يفال_باك": "agentic_evals.packs.loader.EvalPack",
    "اجينتيك_يفالس_باكس_لودير_يفال_باك_إلى_سويت": "agentic_evals.packs.loader.EvalPack.to_suite",
    "اجينتيك_يفالس_باكس_ليبراري_حمّل_بويلتين_باك": "agentic_evals.packs.library.load_builtin_pack",
    "اجينتيك_يفالس_باكس_ليبراري_قائمة_بويلتين_باكس": "agentic_evals.packs.library.list_builtin_packs",
    "اجينتيك_يفالس_جات_جات_إعداد": "agentic_evals.gate.GateConfig",
    "اجينتيك_يفالس_جات_جات_ديسيسيون": "agentic_evals.gate.GateDecision",
    "اجينتيك_يفالس_جات_يفالوات_جات": "agentic_evals.gate.evaluate_gate",
    "اجينتيك_يفالس_جودجينج_جودج_رونير": "agentic_evals.judging.JudgeRunner",
    "اجينتيك_يفالس_جودجينج_جودج_رونير_ارون": "agentic_evals.judging.JudgeRunner.arun",
    "اجينتيك_يفالس_جودجينج_جودج_رونير_شغّل": "agentic_evals.judging.JudgeRunner.run",
    "اجينتيك_يفالس_جودجينج_جودج_ريسبونس": "agentic_evals.judging.JudgeResponse",
    "اجينتيك_يفالس_جودجينج_جودج_ريسبونس_وساج_ميتاداتا": "agentic_evals.judging.JudgeResponse.usage_metadata",
    "اجينتيك_يفالس_جودجينج_جودج_محاولة_خطأ": "agentic_evals.judging.JudgeAttemptError",
    "اجينتيك_يفالس_جودجينج_هل_جودج_سكور": "agentic_evals.judging.is_judge_score",
    "اجينتيك_يفالس_جودجينج_هل_ونافيلابل": "agentic_evals.judging.is_unavailable",
    "اجينتيك_يفالس_رونير_ارون_ليف_سويت": "agentic_evals.runner.arun_live_suite",
    "اجينتيك_يفالس_رونير_ايفالوات_سويت": "agentic_evals.runner.aevaluate_suite",
    "اجينتيك_يفالس_رونير_حمّل_سامبليس": "agentic_evals.runner.load_samples",
    "اجينتيك_يفالس_رونير_حمّل_سويت": "agentic_evals.runner.load_suite",
    "اجينتيك_يفالس_رونير_شغّل_ليف_سويت": "agentic_evals.runner.run_live_suite",
    "اجينتيك_يفالس_رونير_يفالوات_سويت": "agentic_evals.runner.evaluate_suite",
    "اجينتيك_يفالس_ريبورت_كونتراكت_جات_ديسيسيون_ستشيما": "agentic_evals.report_contract.gate_decision_schema",
    "اجينتيك_يفالس_ريبورت_كونتراكت_ريبورت_ستشيما": "agentic_evals.report_contract.report_schema",
    "اجينتيك_يفالس_ريليابيليتي_إعادة_محاولة_بوليسي": "agentic_evals.reliability.RetryPolicy",
    "اجينتيك_يفالس_ريليابيليتي_إعادة_محاولة_بوليسي_تأخير": "agentic_evals.reliability.RetryPolicy.delay",
    "اجينتيك_يفالس_ريليابيليتي_اتيمبتيد": "agentic_evals.reliability.Attempted",
    "اجينتيك_يفالس_ريليابيليتي_استدعاء_ويث_إعادة_محاولة": "agentic_evals.reliability.call_with_retry",
    "اجينتيك_يفالس_ريليابيليتي_اكال_ويث_إعادة_محاولة": "agentic_evals.reliability.acall_with_retry",
    "اجينتيك_يفالس_ريليابيليتي_ديسكريب_خطأ": "agentic_evals.reliability.describe_error",
    "اجينتيك_يفالس_سكوريرس_تراجيكتوري_تراجيكتوري_يفيسينسي": "agentic_evals.scorers.trajectory.trajectory_efficiency",
    "اجينتيك_يفالس_سكوريرس_تراجيكتوري_تول_استدعاء_بريسيسيون": "agentic_evals.scorers.trajectory.tool_call_precision",
    "اجينتيك_يفالس_سكوريرس_تراجيكتوري_تول_استدعاء_ريكال": "agentic_evals.scorers.trajectory.tool_call_recall",
    "اجينتيك_يفالس_سكوريرس_تراجيكتوري_نو_ريدوندانت_تول_كالس": "agentic_evals.scorers.trajectory.no_redundant_tool_calls",
    "اجينتيك_يفالس_سكوريرس_روبريك_LLM_روبريك_يفالواتور": "agentic_evals.scorers.rubric.LLMRubricEvaluator",
    "اجينتيك_يفالس_سكوريرس_روبريك_روبريك_تيمبلات": "agentic_evals.scorers.rubric.RubricTemplate",
    "اجينتيك_يفالس_سكوريرس_روبريك_روبريك_تيمبلات_بارس_فيرديكت": "agentic_evals.scorers.rubric.RubricTemplate.parse_verdict",
    "اجينتيك_يفالس_سكوريرس_روبريك_روبريك_تيمبلات_ريندير": "agentic_evals.scorers.rubric.RubricTemplate.render",
    "اجينتيك_يفالس_سكوريرس_روبريك_ماك_روبريك": "agentic_evals.scorers.rubric.make_rubric",
    "اجينتيك_يفالس_سكوريرس_ريجيستري_افتراضي_ريجيستري": "agentic_evals.scorers.registry.default_registry",
    "اجينتيك_يفالس_سكوريرس_ريجيستري_بويلتين_سكورير_ناميس": "agentic_evals.scorers.registry.builtin_scorer_names",
    "اجينتيك_يفالس_سكوريرس_نص_جسون_ديف": "agentic_evals.scorers.text.json_diff",
    "اجينتيك_يفالس_سكوريرس_نص_ريجيكس_طابق": "agentic_evals.scorers.text.regex_match",
    "اجينتيك_يفالس_سكوريرس_نص_ستارتس_ويث": "agentic_evals.scorers.text.starts_with",
    "اجينتيك_يفالس_سكوريرس_نص_فاليد_جسون": "agentic_evals.scorers.text.valid_json",
    "اجينتيك_يفالس_سكوريرس_نص_ليفينشتين_سيميلاريتي": "agentic_evals.scorers.text.levenshtein_similarity",
    "اجينتيك_يفالس_سكوريرس_نص_نهاية_ويث": "agentic_evals.scorers.text.ends_with",
    "اجينتيك_يفالس_سكوريرس_نص_نوميريك_ديف": "agentic_evals.scorers.text.numeric_diff",
    "اجينتيك_يفالس_سكوريرس_نص_نوميريك_مدى": "agentic_evals.scorers.text.numeric_range",
    "اجينتيك_يفالس_سكوريرس_نص_يحتوي_أي": "agentic_evals.scorers.text.contains_any",
    "اجينتيك_يفالس_سكوريرس_نص_يحتوي_كل": "agentic_evals.scorers.text.contains_all",
    "اجينتيك_يفالس_سكوريرس_نص_يكساكت_طابق": "agentic_evals.scorers.text.exact_match",
    "اجينتيك_يفالس_سكوريرس_نص_يمبيدينج_سيميلاريتي": "agentic_evals.scorers.text.embedding_similarity",
    "اجينتيك_يفالس_سيمبل_كاس": "agentic_evals.simple.Case",
    "اجينتيك_يفالس_سيمبل_كاس_كويرك": "agentic_evals.simple.Case.coerce",
    "اجينتيك_يفالس_سيمبل_كاس_نتيجة": "agentic_evals.simple.CaseResult",
    "اجينتيك_يفالس_سيمبل_كاس_نتيجة_باسيد": "agentic_evals.simple.CaseResult.passed",
    "اجينتيك_يفالس_سيمبل_ليفينشتين": "agentic_evals.simple.levenshtein",
    "اجينتيك_يفالس_سيمبل_مطابقات": "agentic_evals.simple.matches",
    "اجينتيك_يفالس_سيمبل_نوميريك_أغلق": "agentic_evals.simple.numeric_close",
    "اجينتيك_يفالس_سيمبل_يحتوي": "agentic_evals.simple.contains",
    "اجينتيك_يفالس_سيمبل_يفال": "agentic_evals.simple.Eval",
    "اجينتيك_يفالس_سيمبل_يفال_نتيجة": "agentic_evals.simple.EvalResult",
    "اجينتيك_يفالس_سيمبل_يفال_نتيجة_برينت_ريبورت": "agentic_evals.simple.EvalResult.print_report",
    "اجينتيك_يفالس_سيمبل_يكوالس": "agentic_evals.simple.equals",
    "اجينتيك_يفالس_سيمبل_يكونتينس": "agentic_evals.simple.icontains",
    "اجينتيك_يفالس_فورماتينج_ريندير_جات": "agentic_evals.formatting.render_gate",
    "اجينتيك_يفالس_فورماتينج_ريندير_ريبورت": "agentic_evals.formatting.render_report",
    "اجينتيك_يفالس_كلي_ديسكوفير": "agentic_evals.cli.discover",
    "اجينتيك_يفالس_كلي_شغّل": "agentic_evals.cli.run",
    "اجينتيك_يفالس_كلي_كوماندس_أضف_كوماندس": "agentic_evals.cli_commands.add_commands",
    "اجينتيك_يفالس_كلي_كوماندس_يكسيكوت": "agentic_evals.cli_commands.execute",
    "اجينتيك_يفالس_كلي_مين": "agentic_evals.cli.main",
    "اجينتيك_يفالس_كونتينمينت_كونتينمينت_يفالواتور": "agentic_evals.containment.ContainmentEvaluator",
    "اجينتيك_يفالس_كونتينمينت_كونتينمينت_يفالواتور_يفالوات": "agentic_evals.containment.ContainmentEvaluator.evaluate",
    "اجينتيك_يفالس_كونتينمينت_كونتينمينت_يكسبيكتاتيون": "agentic_evals.containment.ContainmentExpectation",
    "اجينتيك_يفالس_كونتينمينت_كونتينمينت_يكسبيكتاتيون_تشيك_ريكويريمينتس": "agentic_evals.containment.ContainmentExpectation.check_requirements",
    "اجينتيك_يفالس_كونتينمينت_لينس_فيريفير": "agentic_evals.containment.lens_verifier",
    "اجينتيك_يفالس_ليف_استدعاء_تارجيت": "agentic_evals.live.call_target",
    "اجينتيك_يفالس_ليف_اسينك_كالير": "agentic_evals.live.async_caller",
    "اجينتيك_يفالس_ليف_اكال_تارجيت": "agentic_evals.live.acall_target",
    "اجينتيك_يفالس_ليف_بيثون_مهلة": "agentic_evals.live.python_timeout",
    "اجينتيك_يفالس_ليف_تزامن_كالير": "agentic_evals.live.sync_caller",
    "اجينتيك_يفالس_ليف_حمّل_بيثون_كالابل": "agentic_evals.live.load_python_callable",
    "اجينتيك_يفالس_ليف_ليف_استدعاء": "agentic_evals.live.LiveCall",
    "اجينتيك_يفالس_ليف_ليف_استدعاء_فروم_اوتكوم": "agentic_evals.live.LiveCall.from_outcome",
    "اجينتيك_يفالس_ليف_هتب_بيلود": "agentic_evals.live.http_payload",
    "اجينتيك_يفالس_ليف_ينفاليد_بيلود_خطأ": "agentic_evals.live.InvalidPayloadError",
    "اجينتيك_يفالس_موديلس_HTTP_تارجيت": "agentic_evals.models.HTTPTarget",
    "اجينتيك_يفالس_موديلس_بيثون_تارجيت": "agentic_evals.models.PythonTarget",
    "اجينتيك_يفالس_موديلس_تاج_سوماري": "agentic_evals.models.TagSummary",
    "اجينتيك_يفالس_موديلس_تيست_سويت": "agentic_evals.models.TestSuite",
    "اجينتيك_يفالس_موديلس_تيست_سويت_فريد_كاس_يدس": "agentic_evals.models.TestSuite.unique_case_ids",
    "اجينتيك_يفالس_موديلس_تيست_كاس": "agentic_evals.models.TestCase",
    "اجينتيك_يفالس_موديلس_تيست_كاس_ريكوير_يكسبيكتاتيون": "agentic_evals.models.TestCase.require_expectation",
    "اجينتيك_يفالس_موديلس_جودج_سوماري": "agentic_evals.models.JudgeSummary",
    "اجينتيك_يفالس_موديلس_سكور": "agentic_evals.models.Score",
    "اجينتيك_يفالس_موديلس_سكور_افتراضي_متري_إلى_اسم": "agentic_evals.models.Score.default_metric_to_name",
    "اجينتيك_يفالس_موديلس_سكور_سكيب": "agentic_evals.models.Score.skip",
    "اجينتيك_يفالس_موديلس_كاس_يفالواتيون": "agentic_evals.models.CaseEvaluation",
    "اجينتيك_يفالس_موديلس_ليف_تارجيت": "agentic_evals.models.LiveTarget",
    "اجينتيك_يفالس_موديلس_ليف_سوماري": "agentic_evals.models.LiveSummary",
    "اجينتيك_يفالس_موديلس_متري_سوماري": "agentic_evals.models.MetricSummary",
    "اجينتيك_يفالس_موديلس_يفال_تراك": "agentic_evals.models.EvalTrace",
    "اجينتيك_يفالس_موديلس_يفال_سبان": "agentic_evals.models.EvalSpan",
    "اجينتيك_يفالس_موديلس_يفالواتور_إعداد": "agentic_evals.models.EvaluatorConfig",
    "اجينتيك_يفالس_موديلس_يفالواتيون_ريبورت": "agentic_evals.models.EvaluationReport",
    "اجينتيك_يفالس_موديلس_يفالواتيون_سوماري": "agentic_evals.models.EvaluationSummary",
    "اجينتيك_يفالس_موديلس_يفالواتيون_عينة": "agentic_evals.models.EvaluationSample",
    "اجينتيك_يفالس_يفالواتورس_LLM_جودج_يفالواتور": "agentic_evals.evaluators.LLMJudgeEvaluator",
    "اجينتيك_يفالس_يفالواتورس_اسينك_يفالواتور": "agentic_evals.evaluators.AsyncEvaluator",
    "اجينتيك_يفالس_يفالواتورس_اسينك_يفالواتور_ايفالوات": "agentic_evals.evaluators.AsyncEvaluator.aevaluate",
    "اجينتيك_يفالس_يفالواتورس_اسينك_يفالواتور_يفالوات": "agentic_evals.evaluators.AsyncEvaluator.evaluate",
    "اجينتيك_يفالس_يفالواتورس_بوسينيس_رول_يفالواتور": "agentic_evals.evaluators.BusinessRuleEvaluator",
    "اجينتيك_يفالس_يفالواتورس_كالابل_يفالواتور": "agentic_evals.evaluators.CallableEvaluator",
    "اجينتيك_يفالس_يفالواتورس_كالابل_يفالواتور_ايفالوات": "agentic_evals.evaluators.CallableEvaluator.aevaluate",
    "اجينتيك_يفالس_يفالواتورس_كالابل_يفالواتور_يفالوات": "agentic_evals.evaluators.CallableEvaluator.evaluate",
    "اجينتيك_يفالس_يفالواتورس_يفالواتور": "agentic_evals.evaluators.Evaluator",
    "اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري": "agentic_evals.evaluators.EvaluatorRegistry",
    "اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري_جلب": "agentic_evals.evaluators.EvaluatorRegistry.get",
    "اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري_ريجيستير": "agentic_evals.evaluators.EvaluatorRegistry.register",
    "اجينتيك_يفالس_يفالواتورس_يفالواتور_ريجيستري_ناميس": "agentic_evals.evaluators.EvaluatorRegistry.names",
    "اجينتيك_يفالس_يفالواتورس_يفالواتور_يفالوات": "agentic_evals.evaluators.Evaluator.evaluate",
    "اجينتيك_يفالس_يفالواتورس_يفالواتيون_كونتيكست": "agentic_evals.evaluators.EvaluationContext",
    "اجينتيك_يفالس_يوس_AIOS_يفيدينك_يكسبورت": "agentic_evals.aios.AIOSEvidenceExport",
    "اجينتيك_يفالس_يوس_AIOS_يكسبورت_خطأ": "agentic_evals.aios.AIOSExportError",
    "اجينتيك_يفالس_يوس_إلى_يوس_يفيدينك": "agentic_evals.aios.to_aios_evidence",
    "اجينتيك_يفالس_يوس_اتاتش_يوس_يفيدينك": "agentic_evals.aios.attach_aios_evidence",
}

AGENTIC_EVALS_CONSTS = {
    "اجينتيك_يفالس_بويلتين_يفالواتور": "agentic_evals.BUILTIN_EVALUATOR",
    "اجينتيك_يفالس_جودجينج_JUDGE_OK": "agentic_evals.judging.JUDGE_OK",
    "اجينتيك_يفالس_جودجينج_JUDGE_ونافيلابل": "agentic_evals.judging.JUDGE_UNAVAILABLE",
    "اجينتيك_يفالس_رونير_بويلتين_يفالواتور": "agentic_evals.runner.BUILTIN_EVALUATOR",
    "اجينتيك_يفالس_يوس_SPEC_فيرسيون": "agentic_evals.aios.SPEC_VERSION",
    "اجينتيك_يفالس_يوس_يكستينسيون_NAME": "agentic_evals.aios.EXTENSION_NAME",
}

IMPORT_MODULES = ['agentic_evals', 'agentic_evals.aios', 'agentic_evals.cli', 'agentic_evals.cli_commands', 'agentic_evals.containment', 'agentic_evals.evaluators', 'agentic_evals.formatting', 'agentic_evals.gate', 'agentic_evals.judging', 'agentic_evals.live', 'agentic_evals.models', 'agentic_evals.packs.library', 'agentic_evals.packs.loader', 'agentic_evals.reliability', 'agentic_evals.report_contract', 'agentic_evals.runner', 'agentic_evals.scorers.registry', 'agentic_evals.scorers.rubric', 'agentic_evals.scorers.text', 'agentic_evals.scorers.trajectory', 'agentic_evals.simple']
IMPORT_CHECK = r"(?<![\w.])(?:agentic_evals)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTIC_EVALS_HELP = [
    "# agentic_evals - مكتبة agentic_evals للغة APL",
]

_AGENTIC_EVALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentic_evals_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTIC_EVALS_CONSTS:
        return AGENTIC_EVALS_CONSTS[word]
    if word in AGENTIC_EVALS_FUNCS:
        return AGENTIC_EVALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTIC_EVALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTIC_EVALS_TOKEN.sub(_agentic_evals_replace, text)
