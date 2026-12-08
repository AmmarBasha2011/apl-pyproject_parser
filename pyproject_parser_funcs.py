"""مولّد تلقائياً — مكتبة pyproject_parser لـ APL.

مكتبة pyproject_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyproject_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPROJECT_PARSER_FUNCS = {
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير": "pyproject_parser.parsers.PEP621Parser",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس": "pyproject_parser.parsers.PEP621Parser.parse",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_اسم": "pyproject_parser.parsers.PEP621Parser.parse_name",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_اوثورس": "pyproject_parser.parsers.PEP621Parser.parse_authors",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_جوي_سكريبتس": "pyproject_parser.parsers.PEP621Parser.parse_gui_scripts",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ديبيندينسيس": "pyproject_parser.parsers.PEP621Parser.parse_dependencies",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ديسكريبتيون": "pyproject_parser.parsers.PEP621Parser.parse_description",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ريدم": "pyproject_parser.parsers.PEP621Parser.parse_readme",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ريكويريس_بيثون": "pyproject_parser.parsers.PEP621Parser.parse_requires_python",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_سكريبتس": "pyproject_parser.parsers.PEP621Parser.parse_scripts",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_فيرسيون": "pyproject_parser.parsers.PEP621Parser.parse_version",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_كلاسيفيرس": "pyproject_parser.parsers.PEP621Parser.parse_classifiers",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_كيوردس": "pyproject_parser.parsers.PEP621Parser.parse_keywords",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ليسينس": "pyproject_parser.parsers.PEP621Parser.parse_license",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ليسينس_فيليس": "pyproject_parser.parsers.PEP621Parser.parse_license_files",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_مينتينيرس": "pyproject_parser.parsers.PEP621Parser.parse_maintainers",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_وبتيونال_ديبيندينسيس": "pyproject_parser.parsers.PEP621Parser.parse_optional_dependencies",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ورلس": "pyproject_parser.parsers.PEP621Parser.parse_urls",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_بارس_ينتري_بوينتس": "pyproject_parser.parsers.PEP621Parser.parse_entry_points",
    "بيبروجيكت_بارسير_بارسيرس_PEP_621_بارسير_نورماليز_ريكويريمينت_اسم": "pyproject_parser.parsers.PEP621Parser.normalize_requirement_name",
    "بيبروجيكت_بارسير_بارسيرس_بويلد_سيستيم_بارسير": "pyproject_parser.parsers.BuildSystemParser",
    "بيبروجيكت_بارسير_بارسيرس_بويلد_سيستيم_بارسير_بارس": "pyproject_parser.parsers.BuildSystemParser.parse",
    "بيبروجيكت_بارسير_بارسيرس_بويلد_سيستيم_بارسير_بارس_باكيند_مسار": "pyproject_parser.parsers.BuildSystemParser.parse_backend_path",
    "بيبروجيكت_بارسير_بارسيرس_بويلد_سيستيم_بارسير_بارس_بويلد_باكيند": "pyproject_parser.parsers.BuildSystemParser.parse_build_backend",
    "بيبروجيكت_بارسير_بارسيرس_بويلد_سيستيم_بارسير_بارس_ريكويريس": "pyproject_parser.parsers.BuildSystemParser.parse_requires",
    "بيبروجيكت_بارسير_بارسيرس_بويلد_سيستيم_بارسير_نورماليز_ريكويريمينت_اسم": "pyproject_parser.parsers.BuildSystemParser.normalize_requirement_name",
    "بيبروجيكت_بارسير_بارسيرس_ديبيندينسي_جراوبس_بارسير": "pyproject_parser.parsers.DependencyGroupsParser",
    "بيبروجيكت_بارسير_بارسيرس_ديبيندينسي_جراوبس_بارسير_بارس": "pyproject_parser.parsers.DependencyGroupsParser.parse",
    "بيبروجيكت_بارسير_بارسيرس_ديبيندينسي_جراوبس_بارسير_بارس_جمّع": "pyproject_parser.parsers.DependencyGroupsParser.parse_group",
    "بيبروجيكت_بارسير_بارسيرس_ريكويريد_مفاتيح_إعداد_بارسير": "pyproject_parser.parsers.RequiredKeysConfigParser",
    "بيبروجيكت_بارسير_بارسيرس_ريكويريد_مفاتيح_إعداد_بارسير_اسيرت_تسلسل_نوت_نص": "pyproject_parser.parsers.RequiredKeysConfigParser.assert_sequence_not_str",
    "بيبروجيكت_بارسير_بارسيرس_ريكويريد_مفاتيح_إعداد_بارسير_بارس": "pyproject_parser.parsers.RequiredKeysConfigParser.parse",
    "بيبروجيكت_بارسير_بي_بروجيكت": "pyproject_parser.PyProject",
    "بيبروجيكت_بارسير_بي_بروجيكت_إلى_قاموس": "pyproject_parser.PyProject.to_dict",
    "بيبروجيكت_بارسير_بي_بروجيكت_تومل_ينكودير": "pyproject_parser.PyProjectTomlEncoder",
    "بيبروجيكت_بارسير_بي_بروجيكت_تومل_ينكودير_دومبس": "pyproject_parser.PyProjectTomlEncoder.dumps",
    "بيبروجيكت_بارسير_بي_بروجيكت_تومل_ينكودير_فرّغ_باكاجينج_أنواع": "pyproject_parser.PyProjectTomlEncoder.dump_packaging_types",
    "بيبروجيكت_بارسير_بي_بروجيكت_تومل_ينكودير_فورمات_ليتيرال": "pyproject_parser.PyProjectTomlEncoder.format_literal",
    "بيبروجيكت_بارسير_بي_بروجيكت_تومل_ينكودير_فورمات_ينلين_اري": "pyproject_parser.PyProjectTomlEncoder.format_inline_array",
    "بيبروجيكت_بارسير_بي_بروجيكت_حمّل": "pyproject_parser.PyProject.load",
    "بيبروجيكت_بارسير_بي_بروجيكت_دومبس": "pyproject_parser.PyProject.dumps",
    "بيبروجيكت_بارسير_بي_بروجيكت_ريسولف_فيليس": "pyproject_parser.PyProject.resolve_files",
    "بيبروجيكت_بارسير_بي_بروجيكت_ريفورمات": "pyproject_parser.PyProject.reformat",
    "بيبروجيكت_بارسير_بي_بروجيكت_فروم_قاموس": "pyproject_parser.PyProject.from_dict",
    "بيبروجيكت_بارسير_بي_بروجيكت_فرّغ": "pyproject_parser.PyProject.dump",
    "بيبروجيكت_بارسير_كلاسيس_ريدم": "pyproject_parser.classes.Readme",
    "بيبروجيكت_بارسير_كلاسيس_ريدم_إلى_بيب_621_قاموس": "pyproject_parser.classes.Readme.to_pep621_dict",
    "بيبروجيكت_بارسير_كلاسيس_ريدم_إلى_قاموس": "pyproject_parser.classes.Readme.to_dict",
    "بيبروجيكت_بارسير_كلاسيس_ريدم_ريسولف": "pyproject_parser.classes.Readme.resolve",
    "بيبروجيكت_بارسير_كلاسيس_ريدم_فروم_قاموس": "pyproject_parser.classes.Readme.from_dict",
    "بيبروجيكت_بارسير_كلاسيس_ريدم_فروم_ملف": "pyproject_parser.classes.Readme.from_file",
    "بيبروجيكت_بارسير_كلاسيس_ليسينس": "pyproject_parser.classes.License",
    "بيبروجيكت_بارسير_كلاسيس_ليسينس_إلى_بيب_621_قاموس": "pyproject_parser.classes.License.to_pep621_dict",
    "بيبروجيكت_بارسير_كلاسيس_ليسينس_إلى_بيب_639": "pyproject_parser.classes.License.to_pep639",
    "بيبروجيكت_بارسير_كلاسيس_ليسينس_إلى_قاموس": "pyproject_parser.classes.License.to_dict",
    "بيبروجيكت_بارسير_كلاسيس_ليسينس_ريسولف": "pyproject_parser.classes.License.resolve",
    "بيبروجيكت_بارسير_كلاسيس_ليسينس_فروم_قاموس": "pyproject_parser.classes.License.from_dict",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير": "pyproject_parser.cli.ConfigTracebackHandler",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_فورمات_استثناء": "pyproject_parser.cli.ConfigTracebackHandler.format_exception",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_اتريبوت_خطأ": "pyproject_parser.cli.ConfigTracebackHandler.handle_AttributeError",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_باد_إعداد_خطأ": "pyproject_parser.cli.ConfigTracebackHandler.handle_BadConfigError",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_قيمة_خطأ": "pyproject_parser.cli.ConfigTracebackHandler.handle_ValueError",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_مفتاح_خطأ": "pyproject_parser.cli.ConfigTracebackHandler.handle_KeyError",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_ملف_نوت_فاوند_خطأ": "pyproject_parser.cli.ConfigTracebackHandler.handle_FileNotFoundError",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_نوع_خطأ": "pyproject_parser.cli.ConfigTracebackHandler.handle_TypeError",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_يمبورت_خطأ": "pyproject_parser.cli.ConfigTracebackHandler.handle_ImportError",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_ينفاليد_سبيسيفير": "pyproject_parser.cli.ConfigTracebackHandler.handle_InvalidSpecifier",
    "بيبروجيكت_بارسير_كلي_إعداد_تراسيباك_هاندلير_هاندل_ينفاليد_فيرسيون": "pyproject_parser.cli.ConfigTracebackHandler.handle_InvalidVersion",
    "بيبروجيكت_بارسير_كلي_بريتيفي_ديبريكاتيون_وارنينج": "pyproject_parser.cli.prettify_deprecation_warning",
    "بيبروجيكت_بارسير_كلي_ريسولف_كلاس": "pyproject_parser.cli.resolve_class",
    "بيبروجيكت_بارسير_نوع_هينتس_اوثور": "pyproject_parser.type_hints.Author",
    "بيبروجيكت_بارسير_نوع_هينتس_بروجيكت_قاموس": "pyproject_parser.type_hints.ProjectDict",
    "بيبروجيكت_بارسير_نوع_هينتس_بويلد_سيستيم_قاموس": "pyproject_parser.type_hints.BuildSystemDict",
    "بيبروجيكت_بارسير_نوع_هينتس_تضمين_جمّع_قاموس": "pyproject_parser.type_hints.IncludeGroupDict",
    "بيبروجيكت_بارسير_نوع_هينتس_ريدم_قاموس": "pyproject_parser.type_hints.ReadmeDict",
    "بيبروجيكت_بارسير_وتيلس_بي_بروجيكت_ديبريكاتيون_وارنينج": "pyproject_parser.utils.PyProjectDeprecationWarning",
    "بيبروجيكت_بارسير_وتيلس_ريندير_رست": "pyproject_parser.utils.render_rst",
    "بيبروجيكت_بارسير_وتيلس_ريندير_ريدم": "pyproject_parser.utils.render_readme",
    "بيبروجيكت_بارسير_وتيلس_ريندير_ماركدون": "pyproject_parser.utils.render_markdown",
    "بيبروجيكت_بارسير_وتيلس_يندينت_اربط": "pyproject_parser.utils.indent_join",
    "بيبروجيكت_بارسير_وتيلس_يندينت_ويث_تاب": "pyproject_parser.utils.indent_with_tab",
}

PYPROJECT_PARSER_CONSTS = {
    "بيبروجيكت_بارسير_كلاسيس_TYPE_تشيكينج": "pyproject_parser.classes.TYPE_CHECKING",
    "بيبروجيكت_بارسير_كلي_TYPE_تشيكينج": "pyproject_parser.cli.TYPE_CHECKING",
    "بيبروجيكت_بارسير_وتيلس_TYPE_تشيكينج": "pyproject_parser.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['pyproject_parser', 'pyproject_parser.classes', 'pyproject_parser.cli', 'pyproject_parser.parsers', 'pyproject_parser.type_hints', 'pyproject_parser.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyproject_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPROJECT_PARSER_HELP = [
    "# pyproject_parser - مكتبة pyproject_parser للغة APL",
]

_PYPROJECT_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyproject_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPROJECT_PARSER_CONSTS:
        return PYPROJECT_PARSER_CONSTS[word]
    if word in PYPROJECT_PARSER_FUNCS:
        return PYPROJECT_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPROJECT_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPROJECT_PARSER_TOKEN.sub(_pyproject_parser_replace, text)
