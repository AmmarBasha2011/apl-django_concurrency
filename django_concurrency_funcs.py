"""مولّد تلقائياً — مكتبة django_concurrency لـ APL.

مكتبة concurrency للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية concurrency، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CONCURRENCY_FUNCS = {
    "كونكورينسي_ابس_كونكورينسي_إعداد": "concurrency.apps.ConcurrencyConfig",
    "كونكورينسي_تريجيرس_أسقط_تريجيرس": "concurrency.triggers.drop_triggers",
    "كونكورينسي_تريجيرس_إنشاء_تريجيرس": "concurrency.triggers.create_triggers",
    "كونكورينسي_تريجيرس_بوستجر_SQL": "concurrency.triggers.PostgreSQL",
    "كونكورينسي_تريجيرس_تريجير_ريجيستري": "concurrency.triggers.TriggerRegistry",
    "كونكورينسي_تريجيرس_تريجير_ريجيستري_ألحق": "concurrency.triggers.TriggerRegistry.append",
    "كونكورينسي_تريجيرس_تريجير_فاكتوري": "concurrency.triggers.TriggerFactory",
    "كونكورينسي_تريجيرس_تريجير_فاكتوري_أسقط": "concurrency.triggers.TriggerFactory.drop",
    "كونكورينسي_تريجيرس_تريجير_فاكتوري_إنشاء": "concurrency.triggers.TriggerFactory.create",
    "كونكورينسي_تريجيرس_تريجير_فاكتوري_جلب_تريجير": "concurrency.triggers.TriggerFactory.get_trigger",
    "كونكورينسي_تريجيرس_تريجير_فاكتوري_جلب_قائمة": "concurrency.triggers.TriggerFactory.get_list",
    "كونكورينسي_تريجيرس_جلب_تريجير_اسم": "concurrency.triggers.get_trigger_name",
    "كونكورينسي_تريجيرس_جلب_تريجيرس": "concurrency.triggers.get_triggers",
    "كونكورينسي_تريجيرس_سقليت_3": "concurrency.triggers.Sqlite3",
    "كونكورينسي_تريجيرس_فاكتوري": "concurrency.triggers.factory",
    "كونكورينسي_تريجيرس_مي_SQL": "concurrency.triggers.MySQL",
    "كونكورينسي_تيست_وتيلس_كونكورينسي_ادمين_تيست_ميكسين": "concurrency.test_utils.ConcurrencyAdminTestMixin",
    "كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين": "concurrency.test_utils.ConcurrencyTestMixin",
    "كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_سافيتي": "concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_safety",
    "كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_كونفليكت": "concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_conflict",
    "كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_ماناجيمينت": "concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_management",
    "كونكورينسي_عروض_رد_نداء": "concurrency.views.callback",
    "كونكورينسي_عروض_كونفليكت": "concurrency.views.conflict",
    "كونكورينسي_عروض_كونفليكت_ريسبونس": "concurrency.views.ConflictResponse",
    "كونكورينسي_ماناجيمينت_كوماندس_تريجيرس_كوماند": "concurrency.management.commands.triggers.Command",
    "كونكورينسي_ماناجيمينت_كوماندس_تريجيرس_كوماند_أضف_ارجومينتس": "concurrency.management.commands.triggers.Command.add_arguments",
    "كونكورينسي_ماناجيمينت_كوماندس_تريجيرس_كوماند_هاندل": "concurrency.management.commands.triggers.Command.handle",
    "كونكورينسي_وتيلس_جلب_كلاسنام": "concurrency.utils.get_classname",
    "كونكورينسي_وتيلس_ديبريكاتيد": "concurrency.utils.deprecated",
    "كونكورينسي_وتيلس_ريفيتش": "concurrency.utils.refetch",
    "كونكورينسي_وتيلس_سطّح": "concurrency.utils.flatten",
    "كونكورينسي_وتيلس_فقن": "concurrency.utils.fqn",
    "كونكورينسي_يكسيبتيونس_ريكورد_موديفيد_خطأ": "concurrency.exceptions.RecordModifiedError",
    "كونكورينسي_يكسيبتيونس_فيرسيون_تشانجيد_خطأ": "concurrency.exceptions.VersionChangedError",
    "كونكورينسي_يكسيبتيونس_فيرسيون_خطأ": "concurrency.exceptions.VersionError",
}

DJANGO_CONCURRENCY_CONSTS = {
    "كونكورينسي_NAME": "concurrency.NAME",
    "كونكورينسي_فيرسيون": "concurrency.VERSION",
}

IMPORT_MODULES = ['concurrency', 'concurrency.apps', 'concurrency.exceptions', 'concurrency.management.commands.triggers', 'concurrency.test_utils', 'concurrency.triggers', 'concurrency.utils', 'concurrency.views']
IMPORT_CHECK = r"(?<![\w.])(?:concurrency)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CONCURRENCY_HELP = [
    "# django_concurrency - مكتبة concurrency للغة APL",
]

_DJANGO_CONCURRENCY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_concurrency_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CONCURRENCY_CONSTS:
        return DJANGO_CONCURRENCY_CONSTS[word]
    if word in DJANGO_CONCURRENCY_FUNCS:
        return DJANGO_CONCURRENCY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CONCURRENCY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CONCURRENCY_TOKEN.sub(_django_concurrency_replace, text)
