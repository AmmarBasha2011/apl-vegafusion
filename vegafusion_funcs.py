"""مولّد تلقائياً — مكتبة vegafusion لـ APL.

مكتبة vegafusion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vegafusion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VEGAFUSION_FUNCS = {
    "فيجافوسيون_باتشيد_فيرسيون": "vegafusion.patched_version",
    "فيجافوسيون_ترانسفورمير_إلى_ارو_تابل": "vegafusion.transformer.to_arrow_table",
    "فيجافوسيون_ترانسفورمير_إلى_ارو_يبك_بايتات": "vegafusion.transformer.to_arrow_ipc_bytes",
    "فيجافوسيون_ترانسفورمير_إلى_فيثير": "vegafusion.transformer.to_feather",
    "فيجافوسيون_ترانسفورمير_ارو_تابل_إلى_يبك_بايتات": "vegafusion.transformer.arrow_table_to_ipc_bytes",
    "فيجافوسيون_ترانسفورمير_يمبورت_بيارو_ينتيرتشانج": "vegafusion.transformer.import_pyarrow_interchange",
    "فيجافوسيون_لوكال_تز_جلب_لوكال_تز": "vegafusion.local_tz.get_local_tz",
    "فيجافوسيون_لوكال_تز_ضبط_لوكال_تز": "vegafusion.local_tz.set_local_tz",
    "فيجافوسيون_وتيلس_بر_ترانسفورم_سبيك_بلان": "vegafusion.utils.PreTransformSpecPlan",
    "فيجافوسيون_وتيلس_بويلد_بر_ترانسفورم_سبيك_بلان": "vegafusion.utils.build_pre_transform_spec_plan",
    "فيجافوسيون_وتيلس_جلب_كولومن_وساج": "vegafusion.utils.get_column_usage",
    "فيجافوسيون_وتيلس_جلب_ينلين_كولومن_وساج": "vegafusion.utils.get_inline_column_usage",
}

VEGAFUSION_CONSTS = {
    "فيجافوسيون_ترانسفورمير_BATCH_SIZE": "vegafusion.transformer.BATCH_SIZE",
    "فيجافوسيون_ترانسفورمير_TYPE_تشيكينج": "vegafusion.transformer.TYPE_CHECKING",
}

IMPORT_MODULES = ['vegafusion', 'vegafusion.local_tz', 'vegafusion.runtime', 'vegafusion.transformer', 'vegafusion.utils']
IMPORT_CHECK = r"(?<![\w.])(?:vegafusion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VEGAFUSION_HELP = [
    "# vegafusion - مكتبة vegafusion للغة APL",
]

_VEGAFUSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vegafusion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VEGAFUSION_CONSTS:
        return VEGAFUSION_CONSTS[word]
    if word in VEGAFUSION_FUNCS:
        return VEGAFUSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VEGAFUSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VEGAFUSION_TOKEN.sub(_vegafusion_replace, text)
