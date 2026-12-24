"""مولّد تلقائياً — مكتبة A4Shape لـ APL.

مكتبة A4Shape للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية A4Shape، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

A4SHAPE_FUNCS = {
    "A_4_شاب_شاب_انيماتيون": "A4Shape.Shape.Animation",
    "A_4_شاب_شاب_انيماتيون_انيماتيون_معلومات": "A4Shape.Shape.Animation.animation_info",
    "A_4_شاب_شاب_انيماتيون_دونلودينج": "A4Shape.Shape.Animation.downloading",
    "A_4_شاب_شاب_انيماتيون_كولورس": "A4Shape.Shape.Animation.colors",
    "A_4_شاب_شاب_انيماتيون_لودينج": "A4Shape.Shape.Animation.loading",
    "A_4_شاب_شاب_انيماتيون_هيلب": "A4Shape.Shape.Animation.help",
    "A_4_شاب_شاب_انيماتيون_وبيركاس_اند_لويركاس_ليتيرس": "A4Shape.Shape.Animation.uppercase_and_lowercase_letters",
    "A_4_شاب_شاب_كولورس": "A4Shape.Shape.Colors",
    "A_4_شاب_شاب_كولورس_كولورينج": "A4Shape.Shape.Colors.coloring",
}

A4SHAPE_CONSTS = {
}

IMPORT_MODULES = ['A4Shape', 'A4Shape.Shape']
IMPORT_CHECK = r"(?<![\w.])(?:A4Shape)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

A4SHAPE_HELP = [
    "# A4Shape - مكتبة A4Shape للغة APL",
]

_A4SHAPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _A4Shape_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in A4SHAPE_CONSTS:
        return A4SHAPE_CONSTS[word]
    if word in A4SHAPE_FUNCS:
        return A4SHAPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def A4SHAPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _A4SHAPE_TOKEN.sub(_A4Shape_replace, text)
