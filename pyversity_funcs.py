"""مولّد تلقائياً — مكتبة pyversity لـ APL.

مكتبة pyversity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyversity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVERSITY_FUNCS = {
    "بيفيرسيتي_بيفيرسيتي_ديفيرسيفي": "pyversity.pyversity.diversify",
    "بيفيرسيتي_داتاتيبيس_ديفيرسيفيكاتيون_نتيجة": "pyversity.datatypes.DiversificationResult",
    "بيفيرسيتي_داتاتيبيس_ستراتيجي": "pyversity.datatypes.Strategy",
    "بيفيرسيتي_داتاتيبيس_متري": "pyversity.datatypes.Metric",
    "بيفيرسيتي_ستراتيجيس_وتيلس_جريدي_سيليكت": "pyversity.strategies.utils.greedy_select",
    "بيفيرسيتي_وتيلس_بريبار_ينبوتس": "pyversity.utils.prepare_inputs",
    "بيفيرسيتي_وتيلس_بيرويس_سيميلاريتي": "pyversity.utils.pairwise_similarity",
    "بيفيرسيتي_وتيلس_فيكتور_سيميلاريتي": "pyversity.utils.vector_similarity",
    "بيفيرسيتي_وتيلس_نورماليز_روس": "pyversity.utils.normalize_rows",
}

PYVERSITY_CONSTS = {
    "بيفيرسيتي_داتاتيبيس_ستراتيجي_COVER": "pyversity.datatypes.Strategy.COVER",
    "بيفيرسيتي_داتاتيبيس_ستراتيجي_DPP": "pyversity.datatypes.Strategy.DPP",
    "بيفيرسيتي_داتاتيبيس_ستراتيجي_MMR": "pyversity.datatypes.Strategy.MMR",
    "بيفيرسيتي_داتاتيبيس_ستراتيجي_MSD": "pyversity.datatypes.Strategy.MSD",
    "بيفيرسيتي_داتاتيبيس_ستراتيجي_SSD": "pyversity.datatypes.Strategy.SSD",
    "بيفيرسيتي_داتاتيبيس_متري_DOT": "pyversity.datatypes.Metric.DOT",
    "بيفيرسيتي_داتاتيبيس_متري_كوسين": "pyversity.datatypes.Metric.COSINE",
    "بيفيرسيتي_وتيلس_EPS32": "pyversity.utils.EPS32",
}

IMPORT_MODULES = ['pyversity', 'pyversity.datatypes', 'pyversity.pyversity', 'pyversity.strategies.cover', 'pyversity.strategies.dpp', 'pyversity.strategies.mmr', 'pyversity.strategies.msd', 'pyversity.strategies.ssd', 'pyversity.strategies.utils', 'pyversity.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyversity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVERSITY_HELP = [
    "# pyversity - مكتبة pyversity للغة APL",
]

_PYVERSITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyversity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVERSITY_CONSTS:
        return PYVERSITY_CONSTS[word]
    if word in PYVERSITY_FUNCS:
        return PYVERSITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVERSITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVERSITY_TOKEN.sub(_pyversity_replace, text)
