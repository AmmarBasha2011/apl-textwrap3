"""مولّد تلقائياً — مكتبة textwrap3 لـ APL.

مكتبة textwrap3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textwrap3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTWRAP3_FUNCS = {
    "تيكستوراب_3_ديدينت": "textwrap3.dedent",
    "تيكستوراب_3_شورتين": "textwrap3.shorten",
    "تيكستوراب_3_فيل": "textwrap3.fill",
    "تيكستوراب_3_نص_غلاف": "textwrap3.TextWrapper",
    "تيكستوراب_3_نص_غلاف_فيل": "textwrap3.TextWrapper.fill",
    "تيكستوراب_3_نص_غلاف_وراب": "textwrap3.TextWrapper.wrap",
    "تيكستوراب_3_وراب": "textwrap3.wrap",
    "تيكستوراب_3_يندينت": "textwrap3.indent",
}

TEXTWRAP3_CONSTS = {
}

IMPORT_MODULES = ['textwrap3']
IMPORT_CHECK = r"(?<![\w.])(?:textwrap3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTWRAP3_HELP = [
    "# textwrap3 - مكتبة textwrap3 للغة APL",
]

_TEXTWRAP3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textwrap3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTWRAP3_CONSTS:
        return TEXTWRAP3_CONSTS[word]
    if word in TEXTWRAP3_FUNCS:
        return TEXTWRAP3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTWRAP3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTWRAP3_TOKEN.sub(_textwrap3_replace, text)
