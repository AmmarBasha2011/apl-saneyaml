"""مولّد تلقائياً — مكتبة saneyaml لـ APL.

مكتبة saneyaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية saneyaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SANEYAML_FUNCS = {
    "سانيامل_أساس_سان_لودير": "saneyaml.BaseSaneLoader",
    "سانيامل_أساس_سان_لودير_نص_لودير": "saneyaml.BaseSaneLoader.string_loader",
    "سانيامل_أساس_سان_لودير_ورديريد_لودير": "saneyaml.BaseSaneLoader.ordered_loader",
    "سانيامل_حمّل": "saneyaml.load",
    "سانيامل_دوب_مفتاح_سان_لودير": "saneyaml.DupeKeySaneLoader",
    "سانيامل_سان_دومبير": "saneyaml.SaneDumper",
    "سانيامل_سان_دومبير_بولين_دومبير": "saneyaml.SaneDumper.boolean_dumper",
    "سانيامل_سان_دومبير_ديتيرمين_بلوك_هينتس": "saneyaml.SaneDumper.determine_block_hints",
    "سانيامل_سان_دومبير_نص_دومبير": "saneyaml.SaneDumper.string_dumper",
    "سانيامل_سان_دومبير_نول_دومبير": "saneyaml.SaneDumper.null_dumper",
    "سانيامل_سان_دومبير_ورديريد_دومبير": "saneyaml.SaneDumper.ordered_dumper",
    "سانيامل_سان_دومبير_يجنور_الياسيس": "saneyaml.SaneDumper.ignore_aliases",
    "سانيامل_سان_لودير": "saneyaml.SaneLoader",
    "سانيامل_فرّغ": "saneyaml.dump",
    "سانيامل_هل_عشري": "saneyaml.is_float",
    "سانيامل_ونسوبورتيد_يامل_فيتور_خطأ": "saneyaml.UnsupportedYamlFeatureError",
    "سانيامل_يندينتينج_يميتير": "saneyaml.IndentingEmitter",
    "سانيامل_يندينتينج_يميتير_ينكريس_يندينت": "saneyaml.IndentingEmitter.increase_indent",
}

SANEYAML_CONSTS = {
    "سانيامل_WIDTH": "saneyaml.WIDTH",
}

IMPORT_MODULES = ['saneyaml']
IMPORT_CHECK = r"(?<![\w.])(?:saneyaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SANEYAML_HELP = [
    "# saneyaml - مكتبة saneyaml للغة APL",
]

_SANEYAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _saneyaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SANEYAML_CONSTS:
        return SANEYAML_CONSTS[word]
    if word in SANEYAML_FUNCS:
        return SANEYAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SANEYAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SANEYAML_TOKEN.sub(_saneyaml_replace, text)
