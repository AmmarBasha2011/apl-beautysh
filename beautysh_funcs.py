"""مولّد تلقائياً — مكتبة beautysh لـ APL.

مكتبة beautysh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beautysh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEAUTYSH_FUNCS = {
    "بيوتيش_أنواع_بيوتيش_إعداد": "beautysh.types.BeautyshConfig",
    "بيوتيش_أنواع_فورماتير_حالة": "beautysh.types.FormatterState",
    "بيوتيش_إعداد_ابلي_إعداد_إلى_ينستانك": "beautysh.config.apply_config_to_instance",
    "بيوتيش_إعداد_حمّل_إعداد_فروم_بيبروجيكت": "beautysh.config.load_config_from_pyproject",
    "بيوتيش_إعداد_حمّل_إعداد_فروم_يديتوركونفيج": "beautysh.config.load_config_from_editorconfig",
    "بيوتيش_إعداد_ميرج_كونفيجس": "beautysh.config.merge_configs",
    "بيوتيش_بارسير_باش_بارسير": "beautysh.parser.BashParser",
    "بيوتيش_بارسير_باش_بارسير_جلب_تيست_ريكورد": "beautysh.parser.BashParser.get_test_record",
    "بيوتيش_بارسير_باش_بارسير_ديتيكت_فونكتيون_ستيل": "beautysh.parser.BashParser.detect_function_style",
    "بيوتيش_بارسير_باش_بارسير_ديتيكت_هيريدوك": "beautysh.parser.BashParser.detect_heredoc",
    "بيوتيش_بارسير_باش_بارسير_ديتيكت_ونكلوسيد_كوت": "beautysh.parser.BashParser.detect_unclosed_quote",
    "بيوتيش_بارسير_باش_بارسير_نورماليز_دو_كاس_أسطر": "beautysh.parser.BashParser.normalize_do_case_lines",
    "بيوتيش_بارسير_باش_بارسير_هل_سطر_كونتينواتيون": "beautysh.parser.BashParser.is_line_continuation",
    "بيوتيش_بارسير_باش_بارسير_هل_هيريدوك_كوتيد": "beautysh.parser.BashParser.is_heredoc_quoted",
    "بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير": "beautysh.transformers.StyleTransformer",
    "بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_ابلي_فاريابل_ستيل": "beautysh.transformers.StyleTransformer.apply_variable_style",
    "بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_تشانج_فونكتيون_ستيل": "beautysh.transformers.StyleTransformer.change_function_style",
    "بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_ينسور_سباك_قبل_داوبل_سيميكولون": "beautysh.transformers.StyleTransformer.ensure_space_before_double_semicolon",
    "بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير": "beautysh.transformers.FunctionStyleParser",
    "بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير_بارس_فونكتيون_ستيل": "beautysh.transformers.FunctionStyleParser.parse_function_style",
    "بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير_جلب_ستيل_ناميس": "beautysh.transformers.FunctionStyleParser.get_style_names",
    "بيوتيش_ديف_ديف_فورماتير": "beautysh.diff.DiffFormatter",
    "بيوتيش_ديف_ديف_فورماتير_برينت_ديف": "beautysh.diff.DiffFormatter.print_diff",
    "بيوتيش_ديف_ديف_فورماتير_كولور_ديف": "beautysh.diff.DiffFormatter.color_diff",
    "بيوتيش_فورماتير_باش_فورماتير": "beautysh.formatter.BashFormatter",
    "بيوتيش_فورماتير_باش_فورماتير_بيوتيفي_نص": "beautysh.formatter.BashFormatter.beautify_string",
    "بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل": "beautysh.function_styles.FunctionStyle",
    "بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_ترانسفورم_إلى": "beautysh.function_styles.FunctionStyle.transform_to",
    "بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_ديتيكت": "beautysh.function_styles.FunctionStyle.detect",
    "بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_فروم_اسم": "beautysh.function_styles.FunctionStyle.from_name",
    "بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_فروم_فهرس": "beautysh.function_styles.FunctionStyle.from_index",
    "بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_كل_ناميس": "beautysh.function_styles.FunctionStyle.all_names",
    "بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_مطابقات": "beautysh.function_styles.FunctionStyle.matches",
    "بيوتيش_كلي_بيوتيش_CLI": "beautysh.cli.BeautyshCLI",
    "بيوتيش_كلي_بيوتيش_CLI_إنشاء_بارسير": "beautysh.cli.BeautyshCLI.create_parser",
    "بيوتيش_كلي_بيوتيش_CLI_اقرأ_ملف": "beautysh.cli.BeautyshCLI.read_file",
    "بيوتيش_كلي_بيوتيش_CLI_اكتب_ملف": "beautysh.cli.BeautyshCLI.write_file",
    "بيوتيش_كلي_بيوتيش_CLI_برينت_هيلب": "beautysh.cli.BeautyshCLI.print_help",
    "بيوتيش_كلي_بيوتيش_CLI_بيوتيفي_ملف": "beautysh.cli.BeautyshCLI.beautify_file",
    "بيوتيش_كلي_بيوتيش_CLI_جلب_فيرسيون": "beautysh.cli.BeautyshCLI.get_version",
    "بيوتيش_كلي_بيوتيش_CLI_حمّل_كونفيجوراتيون": "beautysh.cli.BeautyshCLI.load_configuration",
    "بيوتيش_كلي_بيوتيش_CLI_كونفيجور_فورماتير": "beautysh.cli.BeautyshCLI.configure_formatter",
    "بيوتيش_كلي_بيوتيش_CLI_مين": "beautysh.cli.BeautyshCLI.main",
    "بيوتيش_كونستانتس_يندينت_تشانج": "beautysh.constants.IndentChange",
}

BEAUTYSH_CONSTS = {
    "بيوتيش_إعداد_TAB_تشاراكتير": "beautysh.config.TAB_CHARACTER",
    "بيوتيش_ترانسفورميرس_فاريابل_STYLE_براسيس": "beautysh.transformers.VARIABLE_STYLE_BRACES",
    "بيوتيش_كلي_TAB_تشاراكتير": "beautysh.cli.TAB_CHARACTER",
    "بيوتيش_كلي_افتراضي_TAB_SIZE": "beautysh.cli.DEFAULT_TAB_SIZE",
    "بيوتيش_كونستانتس_TAB_تشاراكتير": "beautysh.constants.TAB_CHARACTER",
    "بيوتيش_كونستانتس_افتراضي_TAB_SIZE": "beautysh.constants.DEFAULT_TAB_SIZE",
    "بيوتيش_كونستانتس_افتراضي_TAB_نص": "beautysh.constants.DEFAULT_TAB_STRING",
    "بيوتيش_كونستانتس_فاريابل_STYLE_براسيس": "beautysh.constants.VARIABLE_STYLE_BRACES",
    "بيوتيش_كونستانتس_فونكتيون_STYLE_FNPAR": "beautysh.constants.FUNCTION_STYLE_FNPAR",
    "بيوتيش_كونستانتس_فونكتيون_STYLE_بارونلي": "beautysh.constants.FUNCTION_STYLE_PARONLY",
    "بيوتيش_كونستانتس_فونكتيون_STYLE_فنونلي": "beautysh.constants.FUNCTION_STYLE_FNONLY",
    "بيوتيش_كونستانتس_يندينت_تشانج_NONE": "beautysh.constants.IndentChange.NONE",
    "بيوتيش_كونستانتس_يندينت_تشانج_ديكريس": "beautysh.constants.IndentChange.DECREASE",
    "بيوتيش_كونستانتس_يندينت_تشانج_ينكريس": "beautysh.constants.IndentChange.INCREASE",
}

IMPORT_MODULES = ['beautysh', 'beautysh.cli', 'beautysh.config', 'beautysh.constants', 'beautysh.diff', 'beautysh.formatter', 'beautysh.function_styles', 'beautysh.parser', 'beautysh.transformers', 'beautysh.types']
IMPORT_CHECK = r"(?<![\w.])(?:beautysh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEAUTYSH_HELP = [
    "# beautysh - مكتبة beautysh للغة APL",
]

_BEAUTYSH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beautysh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEAUTYSH_CONSTS:
        return BEAUTYSH_CONSTS[word]
    if word in BEAUTYSH_FUNCS:
        return BEAUTYSH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEAUTYSH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEAUTYSH_TOKEN.sub(_beautysh_replace, text)
