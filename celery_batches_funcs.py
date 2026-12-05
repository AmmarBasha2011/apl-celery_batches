"""مولّد تلقائياً — مكتبة celery_batches لـ APL.

مكتبة celery_batches للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية celery_batches، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CELERY_BATCHES_FUNCS = {
    "سيليري_باتشيس_استهلك_كويوي": "celery_batches.consume_queue",
    "سيليري_باتشيس_باتشيس": "celery_batches.Batches",
    "سيليري_باتشيس_باتشيس_ابلي": "celery_batches.Batches.apply",
    "سيليري_باتشيس_باتشيس_ستراتيجي": "celery_batches.Batches.Strategy",
    "سيليري_باتشيس_باتشيس_شغّل": "celery_batches.Batches.run",
    "سيليري_باتشيس_باتشيس_فلوش": "celery_batches.Batches.flush",
    "سيليري_باتشيس_تراك_ابلي_باتشيس_تاسك": "celery_batches.trace.apply_batches_task",
    "سيليري_باتشيس_سيمبل_ريكويست": "celery_batches.SimpleRequest",
    "سيليري_باتشيس_سيمبل_ريكويست_فروم_ريكويست": "celery_batches.SimpleRequest.from_request",
    "سيليري_باتشيس_قسّم": "celery_batches.partition",
}

CELERY_BATCHES_CONSTS = {
    "سيليري_باتشيس_تراك_TYPE_تشيكينج": "celery_batches.trace.TYPE_CHECKING",
    "سيليري_باتشيس_تراك_سوكسيس": "celery_batches.trace.SUCCESS",
    "سيليري_باتشيس_تراك_فيلور": "celery_batches.trace.FAILURE",
}

IMPORT_MODULES = ['celery_batches', 'celery_batches.trace']
IMPORT_CHECK = r"(?<![\w.])(?:celery_batches)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CELERY_BATCHES_HELP = [
    "# celery_batches - مكتبة celery_batches للغة APL",
]

_CELERY_BATCHES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _celery_batches_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CELERY_BATCHES_CONSTS:
        return CELERY_BATCHES_CONSTS[word]
    if word in CELERY_BATCHES_FUNCS:
        return CELERY_BATCHES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CELERY_BATCHES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CELERY_BATCHES_TOKEN.sub(_celery_batches_replace, text)
