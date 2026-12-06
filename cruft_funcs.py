"""مولّد تلقائياً — مكتبة cruft لـ APL.

مكتبة cruft للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cruft، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRUFT_FUNCS = {
    "كروفت_يكسيبتيونس_تشانجيسيت_ونيكود_خطأ": "cruft.exceptions.ChangesetUnicodeError",
    "كروفت_يكسيبتيونس_كروفت_الريدي_بريسينت": "cruft.exceptions.CruftAlreadyPresent",
    "كروفت_يكسيبتيونس_كروفت_خطأ": "cruft.exceptions.CruftError",
    "كروفت_يكسيبتيونس_نو_كروفت_فاوند": "cruft.exceptions.NoCruftFound",
    "كروفت_يكسيبتيونس_ونابل_إلى_جد_كوكيكوتير_تيمبلات": "cruft.exceptions.UnableToFindCookiecutterTemplate",
    "كروفت_يكسيبتيونس_ينفاليد_كوكيكوتير_ريبوسيتوري": "cruft.exceptions.InvalidCookiecutterRepository",
}

CRUFT_CONSTS = {
}

IMPORT_MODULES = ['cruft', 'cruft.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:cruft)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRUFT_HELP = [
    "# cruft - مكتبة cruft للغة APL",
]

_CRUFT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cruft_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRUFT_CONSTS:
        return CRUFT_CONSTS[word]
    if word in CRUFT_FUNCS:
        return CRUFT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRUFT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRUFT_TOKEN.sub(_cruft_replace, text)
