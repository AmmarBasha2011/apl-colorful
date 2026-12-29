Last updated: 2026-12-04

# مكتبة colorful للغة APL

مكتبة colorful للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `colorful`.

## التثبيت

```
عمار مكتبة تحميل colorful
```

أو من داخل مشروعك:

```apl
استورد colorful
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `colorful`، فلازم تكون متسطبة:

```
pip install colorful
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 31، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كولورفول_انسي_راوند` | `colorful.ansi.round` | دالة |
| `كولورفول_انسي_رجب_إلى_انسي_16` | `colorful.ansi.rgb_to_ansi16` | دالة |
| `كولورفول_انسي_رجب_إلى_انسي_256` | `colorful.ansi.rgb_to_ansi256` | دالة |
| `كولورفول_تيرمينال_ديتيكت_كولور_سوبورت` | `colorful.terminal.detect_color_support` | دالة |
| `كولورفول_كور_ترانسلات_رجب_إلى_انسي_كود` | `colorful.core.translate_rgb_to_ansi_code` | دالة |
| `كولورفول_كور_ترانسلات_ستيل` | `colorful.core.translate_style` | دالة |
| `كولورفول_كور_ترانسلات_كولورنام_إلى_انسي_كود` | `colorful.core.translate_colorname_to_ansi_code` | دالة |
| `كولورفول_كور_ريسولف_موديفير_إلى_انسي_كود` | `colorful.core.resolve_modifier_to_ansi_code` | دالة |
| `كولورفول_كور_ستيل_نص` | `colorful.core.style_string` | دالة |
| `كولورفول_كور_كولورفول` | `colorful.core.Colorful` | دالة |
| `كولورفول_كور_كولورفول_اتريبوت_خطأ` | `colorful.core.ColorfulAttributeError` | دالة |
| `كولورفول_كور_كولورفول_برينت` | `colorful.core.Colorful.print` | دالة |
| `كولورفول_كور_كولورفول_حدّث_باليت` | `colorful.core.Colorful.update_palette` | دالة |
| `كولورفول_كور_كولورفول_خطأ` | `colorful.core.ColorfulError` | دالة |
| `كولورفول_كور_كولورفول_ديسابل` | `colorful.core.Colorful.disable` | دالة |
| `كولورفول_كور_كولورفول_سيتوب` | `colorful.core.Colorful.setup` | دالة |
| `كولورفول_كور_كولورفول_فورمات` | `colorful.core.Colorful.format` | دالة |
| `كولورفول_كور_كولورفول_نص` | `colorful.core.Colorful.str` | دالة |
| `كولورفول_كور_كولورفول_نص_2` | `colorful.core.ColorfulString` | دالة |
| `كولورفول_كور_كولورفول_وس_16_انسي_كولورس` | `colorful.core.Colorful.use_16_ansi_colors` | دالة |
| `كولورفول_كور_كولورفول_وس_256_انسي_كولورس` | `colorful.core.Colorful.use_256_ansi_colors` | دالة |
| `كولورفول_كور_كولورفول_وس_8_انسي_كولورس` | `colorful.core.Colorful.use_8_ansi_colors` | دالة |
| `كولورفول_كور_كولورفول_وس_باليت` | `colorful.core.Colorful.use_palette` | دالة |
| `كولورفول_كور_كولورفول_وس_ستيل` | `colorful.core.Colorful.use_style` | دالة |
| `كولورفول_كور_كولورفول_وس_صحيح_كولورس` | `colorful.core.Colorful.use_true_colors` | دالة |
| `كولورفول_كولورس_بارس_جسون_كولور_ملف` | `colorful.colors.parse_json_color_file` | دالة |
| `كولورفول_كولورس_بارس_رجب_تكست_ملف` | `colorful.colors.parse_rgb_txt_file` | دالة |
| `كولورفول_كولورس_بارس_كولورس` | `colorful.colors.parse_colors` | دالة |
| `كولورفول_كولورس_سانيتيز_كولور_باليت` | `colorful.colors.sanitize_color_palette` | دالة |
| `كولورفول_وتيلس_تشيك_هيكس` | `colorful.utils.check_hex` | دالة |
| `كولورفول_وتيلس_هيكس_إلى_رجب` | `colorful.utils.hex_to_rgb` | دالة |
| `كولورفول_انسي_ANSI_يسكاب_CODE` | `colorful.ansi.ANSI_ESCAPE_CODE` | ثابت |
| `كولورفول_انسي_COLOR_CLOSE_وفسيت` | `colorful.ansi.COLOR_CLOSE_OFFSET` | ثابت |
| `كولورفول_انسي_CSI` | `colorful.ansi.CSI` | ثابت |
| `كولورفول_انسي_NEST_بلاسيهولدير` | `colorful.ansi.NEST_PLACEHOLDER` | ثابت |
| `كولورفول_انسي_باكجراوند_COLOR_وفسيت` | `colorful.ansi.BACKGROUND_COLOR_OFFSET` | ثابت |
| `كولورفول_انسي_فوريجراوند_COLOR_وفسيت` | `colorful.ansi.FOREGROUND_COLOR_OFFSET` | ثابت |
| `كولورفول_انسي_موديفير_RESET_وفسيت` | `colorful.ansi.MODIFIER_RESET_OFFSET` | ثابت |
| `كولورفول_تيرمينال_ANSI_16_كولورس` | `colorful.terminal.ANSI_16_COLORS` | ثابت |
| `كولورفول_تيرمينال_ANSI_256_كولورس` | `colorful.terminal.ANSI_256_COLORS` | ثابت |
| `كولورفول_تيرمينال_ANSI_8_كولورس` | `colorful.terminal.ANSI_8_COLORS` | ثابت |
| `كولورفول_تيرمينال_NO_كولورس` | `colorful.terminal.NO_COLORS` | ثابت |
| `كولورفول_تيرمينال_TRUE_كولورس` | `colorful.terminal.TRUE_COLORS` | ثابت |
| `كولورفول_كور_افتراضي_RGB_TXT_PATH` | `colorful.core.DEFAULT_RGB_TXT_PATH` | ثابت |
| `كولورفول_كور_كولورفول_ANSI_16_كولورس` | `colorful.core.Colorful.ANSI_16_COLORS` | ثابت |
| `كولورفول_كور_كولورفول_ANSI_256_كولورس` | `colorful.core.Colorful.ANSI_256_COLORS` | ثابت |
| `كولورفول_كور_كولورفول_ANSI_8_كولورس` | `colorful.core.Colorful.ANSI_8_COLORS` | ثابت |
| `كولورفول_كور_كولورفول_NO_كولورس` | `colorful.core.Colorful.NO_COLORS` | ثابت |
| `كولورفول_كور_كولورفول_TRUE_كولورس` | `colorful.core.Colorful.TRUE_COLORS` | ثابت |
| `كولورفول_كور_كولورفول_كولورناميس_كولورس` | `colorful.core.Colorful.COLORNAMES_COLORS` | ثابت |
| `كولورفول_كور_كولورناميس_كولورس_PATH` | `colorful.core.COLORNAMES_COLORS_PATH` | ثابت |
