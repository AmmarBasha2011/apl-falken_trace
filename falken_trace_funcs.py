"""مولّد تلقائياً — مكتبة falken_trace لـ APL.

مكتبة falken_trace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية falken_trace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FALKEN_TRACE_FUNCS = {
    "فالكين_تراك_تراسينج_داتادوج_وراب_د_سبان": "falken_trace.tracing.datadog.wrap_dd_span",
    "فالكين_تراك_كومون_إعداد_ينف_فارس_إعداد": "falken_trace.common.config.EnvVarsConfig",
    "فالكين_تراك_كومون_ذاكرة_مؤقتة_جلب_ابي_مسار_تاجس": "falken_trace.common.cache.get_api_path_tags",
    "فالكين_تراك_كومون_ذاكرة_مؤقتة_سبان_تاجس": "falken_trace.common.cache.SpanTags",
    "فالكين_تراك_كومون_ذاكرة_مؤقتة_ضبط_ابي_مسار_تاجس": "falken_trace.common.cache.set_api_path_tags",
    "فالكين_تراك_كومون_وتيلس_جلب_اوتير_فراميس": "falken_trace.common.utils.get_outer_frames",
    "فالكين_تراك_كومون_وتيلس_سطّح_قاموس": "falken_trace.common.utils.flatten_dict",
    "فالكين_تراك_كومون_وتيلس_نورماليز_مسار": "falken_trace.common.utils.normalize_path",
    "فالكين_تراك_كومون_وتيلس_هل_د_تراك_ينابليد": "falken_trace.common.utils.is_dd_trace_enabled",
    "فالكين_تراك_ويب_فاستابي_اتاتش_فونك_بارامس": "falken_trace.web.fastapi.attach_func_params",
    "فالكين_تراك_ويب_فاستابي_وراب_فاستابي_ينتريبوينت_سبان": "falken_trace.web.fastapi.wrap_fastapi_entrypoint_span",
    "فالكين_تراك_ويب_فاستابي_يكستراكت_سبان_تاجس": "falken_trace.web.fastapi.extract_span_tags",
}

FALKEN_TRACE_CONSTS = {
    "فالكين_تراك_تراسينج_داتادوج_TYPE_تشيكينج": "falken_trace.tracing.datadog.TYPE_CHECKING",
    "فالكين_تراك_كومون_ذاكرة_مؤقتة_CACHE_API_راوتيس_MAX_SIZE": "falken_trace.common.cache.CACHE_API_ROUTES_MAX_SIZE",
    "فالكين_تراك_كومون_وتيلس_TYPE_تشيكينج": "falken_trace.common.utils.TYPE_CHECKING",
    "فالكين_تراك_ويب_فاستابي_TYPE_تشيكينج": "falken_trace.web.fastapi.TYPE_CHECKING",
}

IMPORT_MODULES = ['falken_trace', 'falken_trace.common.cache', 'falken_trace.common.config', 'falken_trace.common.utils', 'falken_trace.tracing.datadog', 'falken_trace.web.fastapi']
IMPORT_CHECK = r"(?<![\w.])(?:falken_trace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FALKEN_TRACE_HELP = [
    "# falken_trace - مكتبة falken_trace للغة APL",
]

_FALKEN_TRACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _falken_trace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FALKEN_TRACE_CONSTS:
        return FALKEN_TRACE_CONSTS[word]
    if word in FALKEN_TRACE_FUNCS:
        return FALKEN_TRACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FALKEN_TRACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FALKEN_TRACE_TOKEN.sub(_falken_trace_replace, text)
