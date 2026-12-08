"""مولّد تلقائياً — مكتبة django_party لـ APL.

مكتبة party للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية party، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_PARTY_FUNCS = {
    "بارتي_ابس_بارتي_إعداد": "party.apps.PartyConfig",
    "بارتي_ابس_بارتي_إعداد_ريدي": "party.apps.PartyConfig.ready",
    "بارتي_رباك_سيد_كرم_فيتور_جراوبس": "party.rbac.seed_crm_feature_groups",
    "بارتي_رباك_كونيكت_رباك_سيجنالس": "party.rbac.connect_rbac_signals",
    "بارتي_ميجراتيونس_0002_بارتيفاكت_ميجراتيون": "party.migrations.0002_partyfact.Migration",
    "بارتي_ميجراتيونس_0003_بارتياوتبوكس_ميجراتيون": "party.migrations.0003_partyoutbox.Migration",
}

DJANGO_PARTY_CONSTS = {
}

IMPORT_MODULES = ['party', 'party.apps', 'party.migrations.0002_partyfact', 'party.migrations.0003_partyoutbox', 'party.rbac']
IMPORT_CHECK = r"(?<![\w.])(?:party)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_PARTY_HELP = [
    "# django_party - مكتبة party للغة APL",
]

_DJANGO_PARTY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_party_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_PARTY_CONSTS:
        return DJANGO_PARTY_CONSTS[word]
    if word in DJANGO_PARTY_FUNCS:
        return DJANGO_PARTY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_PARTY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_PARTY_TOKEN.sub(_django_party_replace, text)
