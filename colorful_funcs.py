"""مولّد تلقائياً — مكتبة colorful لـ APL.

مكتبة colorful للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colorful، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLORFUL_FUNCS = {
    "كولورفول_انسي_راوند": "colorful.ansi.round",
    "كولورفول_انسي_رجب_إلى_انسي_16": "colorful.ansi.rgb_to_ansi16",
    "كولورفول_انسي_رجب_إلى_انسي_256": "colorful.ansi.rgb_to_ansi256",
    "كولورفول_تيرمينال_ديتيكت_كولور_سوبورت": "colorful.terminal.detect_color_support",
    "كولورفول_كور_ترانسلات_رجب_إلى_انسي_كود": "colorful.core.translate_rgb_to_ansi_code",
    "كولورفول_كور_ترانسلات_ستيل": "colorful.core.translate_style",
    "كولورفول_كور_ترانسلات_كولورنام_إلى_انسي_كود": "colorful.core.translate_colorname_to_ansi_code",
    "كولورفول_كور_ريسولف_موديفير_إلى_انسي_كود": "colorful.core.resolve_modifier_to_ansi_code",
    "كولورفول_كور_ستيل_نص": "colorful.core.style_string",
    "كولورفول_كور_كولورفول": "colorful.core.Colorful",
    "كولورفول_كور_كولورفول_اتريبوت_خطأ": "colorful.core.ColorfulAttributeError",
    "كولورفول_كور_كولورفول_برينت": "colorful.core.Colorful.print",
    "كولورفول_كور_كولورفول_حدّث_باليت": "colorful.core.Colorful.update_palette",
    "كولورفول_كور_كولورفول_خطأ": "colorful.core.ColorfulError",
    "كولورفول_كور_كولورفول_ديسابل": "colorful.core.Colorful.disable",
    "كولورفول_كور_كولورفول_سيتوب": "colorful.core.Colorful.setup",
    "كولورفول_كور_كولورفول_فورمات": "colorful.core.Colorful.format",
    "كولورفول_كور_كولورفول_نص": "colorful.core.Colorful.str",
    "كولورفول_كور_كولورفول_نص_2": "colorful.core.ColorfulString",
    "كولورفول_كور_كولورفول_وس_16_انسي_كولورس": "colorful.core.Colorful.use_16_ansi_colors",
    "كولورفول_كور_كولورفول_وس_256_انسي_كولورس": "colorful.core.Colorful.use_256_ansi_colors",
    "كولورفول_كور_كولورفول_وس_8_انسي_كولورس": "colorful.core.Colorful.use_8_ansi_colors",
    "كولورفول_كور_كولورفول_وس_باليت": "colorful.core.Colorful.use_palette",
    "كولورفول_كور_كولورفول_وس_ستيل": "colorful.core.Colorful.use_style",
    "كولورفول_كور_كولورفول_وس_صحيح_كولورس": "colorful.core.Colorful.use_true_colors",
    "كولورفول_كولورس_بارس_جسون_كولور_ملف": "colorful.colors.parse_json_color_file",
    "كولورفول_كولورس_بارس_رجب_تكست_ملف": "colorful.colors.parse_rgb_txt_file",
    "كولورفول_كولورس_بارس_كولورس": "colorful.colors.parse_colors",
    "كولورفول_كولورس_سانيتيز_كولور_باليت": "colorful.colors.sanitize_color_palette",
    "كولورفول_وتيلس_تشيك_هيكس": "colorful.utils.check_hex",
    "كولورفول_وتيلس_هيكس_إلى_رجب": "colorful.utils.hex_to_rgb",
}

COLORFUL_CONSTS = {
    "كولورفول_انسي_ANSI_يسكاب_CODE": "colorful.ansi.ANSI_ESCAPE_CODE",
    "كولورفول_انسي_COLOR_CLOSE_وفسيت": "colorful.ansi.COLOR_CLOSE_OFFSET",
    "كولورفول_انسي_CSI": "colorful.ansi.CSI",
    "كولورفول_انسي_NEST_بلاسيهولدير": "colorful.ansi.NEST_PLACEHOLDER",
    "كولورفول_انسي_باكجراوند_COLOR_وفسيت": "colorful.ansi.BACKGROUND_COLOR_OFFSET",
    "كولورفول_انسي_فوريجراوند_COLOR_وفسيت": "colorful.ansi.FOREGROUND_COLOR_OFFSET",
    "كولورفول_انسي_موديفير_RESET_وفسيت": "colorful.ansi.MODIFIER_RESET_OFFSET",
    "كولورفول_تيرمينال_ANSI_16_كولورس": "colorful.terminal.ANSI_16_COLORS",
    "كولورفول_تيرمينال_ANSI_256_كولورس": "colorful.terminal.ANSI_256_COLORS",
    "كولورفول_تيرمينال_ANSI_8_كولورس": "colorful.terminal.ANSI_8_COLORS",
    "كولورفول_تيرمينال_NO_كولورس": "colorful.terminal.NO_COLORS",
    "كولورفول_تيرمينال_TRUE_كولورس": "colorful.terminal.TRUE_COLORS",
    "كولورفول_كور_افتراضي_RGB_TXT_PATH": "colorful.core.DEFAULT_RGB_TXT_PATH",
    "كولورفول_كور_كولورفول_ANSI_16_كولورس": "colorful.core.Colorful.ANSI_16_COLORS",
    "كولورفول_كور_كولورفول_ANSI_256_كولورس": "colorful.core.Colorful.ANSI_256_COLORS",
    "كولورفول_كور_كولورفول_ANSI_8_كولورس": "colorful.core.Colorful.ANSI_8_COLORS",
    "كولورفول_كور_كولورفول_NO_كولورس": "colorful.core.Colorful.NO_COLORS",
    "كولورفول_كور_كولورفول_TRUE_كولورس": "colorful.core.Colorful.TRUE_COLORS",
    "كولورفول_كور_كولورفول_كولورناميس_كولورس": "colorful.core.Colorful.COLORNAMES_COLORS",
    "كولورفول_كور_كولورناميس_كولورس_PATH": "colorful.core.COLORNAMES_COLORS_PATH",
}

IMPORT_MODULES = ['colorful', 'colorful.ansi', 'colorful.colors', 'colorful.core', 'colorful.terminal', 'colorful.utils']
IMPORT_CHECK = r"(?<![\w.])(?:colorful)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLORFUL_HELP = [
    "# colorful - مكتبة colorful للغة APL",
]

_COLORFUL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colorful_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLORFUL_CONSTS:
        return COLORFUL_CONSTS[word]
    if word in COLORFUL_FUNCS:
        return COLORFUL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLORFUL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLORFUL_TOKEN.sub(_colorful_replace, text)
