"""مولّد تلقائياً — مكتبة tatf لـ APL.

مكتبة truce للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية truce، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TATF_FUNCS = {
    "تروك_اتيستاتيون_TATF_اتيستور": "truce.attestation.TATFAttestor",
    "تروك_اتيستاتيون_TATF_اتيستور_اتيست": "truce.attestation.TATFAttestor.attest",
    "تروك_اتيستاتيون_TATF_اتيستور_فيريفي": "truce.attestation.TATFAttestor.verify",
    "تروك_افكس_AVX_كالكولاتور": "truce.avx.AVXCalculator",
    "تروك_افكس_AVX_كالكولاتور_ريسيت": "truce.avx.AVXCalculator.reset",
    "تروك_افكس_AVX_كالكولاتور_كومبوت": "truce.avx.AVXCalculator.compute",
    "تروك_افكس_AVX_كالكولاتور_ينجيست": "truce.avx.AVXCalculator.ingest",
    "تروك_افكس_AVX_يفينت": "truce.avx.AVXEvent",
    "تروك_سكورير_TATF_سكورير": "truce.scorer.TATFScorer",
    "تروك_سكورير_TATF_سكورير_جلب_باسيلين": "truce.scorer.TATFScorer.get_baseline",
    "تروك_سكورير_TATF_سكورير_ريسيت": "truce.scorer.TATFScorer.reset",
    "تروك_سكورير_TATF_سكورير_سكور": "truce.scorer.TATFScorer.score",
    "تروك_سكورير_TATF_سكورير_كومبوت_انومالي": "truce.scorer.TATFScorer.compute_anomaly",
    "تروك_سكورير_TATF_سكورير_ينجيست": "truce.scorer.TATFScorer.ingest",
    "تروك_موديلس_AVX_ديمينسيونس": "truce.models.AVXDimensions",
    "تروك_موديلس_AVX_سكور": "truce.models.AVXScore",
    "تروك_موديلس_اجينت_باسيلين": "truce.models.AgentBaseline",
    "تروك_موديلس_الفا_سكور": "truce.models.AlphaScore",
    "تروك_موديلس_الفا_كومبونينتس": "truce.models.AlphaComponents",
    "تروك_موديلس_انومالي_ديمينسيونس": "truce.models.AnomalyDimensions",
    "تروك_موديلس_انومالي_سكور": "truce.models.AnomalyScore",
    "تروك_موديلس_ترانساكتيون": "truce.models.Transaction",
    "تروك_موديلس_تروست_تير": "truce.models.TrustTier",
    "تروك_موديلس_راوتينج_ديسيسيون": "truce.models.RoutingDecision",
}

TATF_CONSTS = {
    "تروك_موديلس_تروست_تير_HIGH": "truce.models.TrustTier.HIGH",
    "تروك_موديلس_تروست_تير_LOW": "truce.models.TrustTier.LOW",
    "تروك_موديلس_تروست_تير_كريتيكال": "truce.models.TrustTier.CRITICAL",
    "تروك_موديلس_تروست_تير_موديرات": "truce.models.TrustTier.MODERATE",
    "تروك_موديلس_راوتينج_ديسيسيون_AUTO_PASS": "truce.models.RoutingDecision.AUTO_PASS",
    "تروك_موديلس_راوتينج_ديسيسيون_HARD_BLOCK": "truce.models.RoutingDecision.HARD_BLOCK",
    "تروك_موديلس_راوتينج_ديسيسيون_SOFT_HOLD": "truce.models.RoutingDecision.SOFT_HOLD",
}

IMPORT_MODULES = ['truce', 'truce.attestation', 'truce.avx', 'truce.models', 'truce.scorer']
IMPORT_CHECK = r"(?<![\w.])(?:truce)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TATF_HELP = [
    "# tatf - مكتبة truce للغة APL",
]

_TATF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tatf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TATF_CONSTS:
        return TATF_CONSTS[word]
    if word in TATF_FUNCS:
        return TATF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TATF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TATF_TOKEN.sub(_tatf_replace, text)
