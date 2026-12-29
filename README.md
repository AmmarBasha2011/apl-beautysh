Last updated: 2026-12-05

# مكتبة beautysh للغة APL

مكتبة beautysh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `beautysh`.

## التثبيت

```
عمار مكتبة تحميل beautysh
```

أو من داخل مشروعك:

```apl
استورد beautysh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `beautysh`، فلازم تكون متسطبة:

```
pip install beautysh
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 44، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوتيش_أنواع_بيوتيش_إعداد` | `beautysh.types.BeautyshConfig` | دالة |
| `بيوتيش_أنواع_فورماتير_حالة` | `beautysh.types.FormatterState` | دالة |
| `بيوتيش_إعداد_ابلي_إعداد_إلى_ينستانك` | `beautysh.config.apply_config_to_instance` | دالة |
| `بيوتيش_إعداد_حمّل_إعداد_فروم_بيبروجيكت` | `beautysh.config.load_config_from_pyproject` | دالة |
| `بيوتيش_إعداد_حمّل_إعداد_فروم_يديتوركونفيج` | `beautysh.config.load_config_from_editorconfig` | دالة |
| `بيوتيش_إعداد_ميرج_كونفيجس` | `beautysh.config.merge_configs` | دالة |
| `بيوتيش_بارسير_باش_بارسير` | `beautysh.parser.BashParser` | دالة |
| `بيوتيش_بارسير_باش_بارسير_جلب_تيست_ريكورد` | `beautysh.parser.BashParser.get_test_record` | دالة |
| `بيوتيش_بارسير_باش_بارسير_ديتيكت_فونكتيون_ستيل` | `beautysh.parser.BashParser.detect_function_style` | دالة |
| `بيوتيش_بارسير_باش_بارسير_ديتيكت_هيريدوك` | `beautysh.parser.BashParser.detect_heredoc` | دالة |
| `بيوتيش_بارسير_باش_بارسير_ديتيكت_ونكلوسيد_كوت` | `beautysh.parser.BashParser.detect_unclosed_quote` | دالة |
| `بيوتيش_بارسير_باش_بارسير_نورماليز_دو_كاس_أسطر` | `beautysh.parser.BashParser.normalize_do_case_lines` | دالة |
| `بيوتيش_بارسير_باش_بارسير_هل_سطر_كونتينواتيون` | `beautysh.parser.BashParser.is_line_continuation` | دالة |
| `بيوتيش_بارسير_باش_بارسير_هل_هيريدوك_كوتيد` | `beautysh.parser.BashParser.is_heredoc_quoted` | دالة |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير` | `beautysh.transformers.StyleTransformer` | دالة |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_ابلي_فاريابل_ستيل` | `beautysh.transformers.StyleTransformer.apply_variable_style` | دالة |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_تشانج_فونكتيون_ستيل` | `beautysh.transformers.StyleTransformer.change_function_style` | دالة |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_ينسور_سباك_قبل_داوبل_سيميكولون` | `beautysh.transformers.StyleTransformer.ensure_space_before_double_semicolon` | دالة |
| `بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير` | `beautysh.transformers.FunctionStyleParser` | دالة |
| `بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير_بارس_فونكتيون_ستيل` | `beautysh.transformers.FunctionStyleParser.parse_function_style` | دالة |
| `بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير_جلب_ستيل_ناميس` | `beautysh.transformers.FunctionStyleParser.get_style_names` | دالة |
| `بيوتيش_ديف_ديف_فورماتير` | `beautysh.diff.DiffFormatter` | دالة |
| `بيوتيش_ديف_ديف_فورماتير_برينت_ديف` | `beautysh.diff.DiffFormatter.print_diff` | دالة |
| `بيوتيش_ديف_ديف_فورماتير_كولور_ديف` | `beautysh.diff.DiffFormatter.color_diff` | دالة |
| `بيوتيش_فورماتير_باش_فورماتير` | `beautysh.formatter.BashFormatter` | دالة |
| `بيوتيش_فورماتير_باش_فورماتير_بيوتيفي_نص` | `beautysh.formatter.BashFormatter.beautify_string` | دالة |
| `بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل` | `beautysh.function_styles.FunctionStyle` | دالة |
| `بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_ترانسفورم_إلى` | `beautysh.function_styles.FunctionStyle.transform_to` | دالة |
| `بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_ديتيكت` | `beautysh.function_styles.FunctionStyle.detect` | دالة |
| `بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_فروم_اسم` | `beautysh.function_styles.FunctionStyle.from_name` | دالة |
| `بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_فروم_فهرس` | `beautysh.function_styles.FunctionStyle.from_index` | دالة |
| `بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_كل_ناميس` | `beautysh.function_styles.FunctionStyle.all_names` | دالة |
| `بيوتيش_فونكتيون_ستيليس_فونكتيون_ستيل_مطابقات` | `beautysh.function_styles.FunctionStyle.matches` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI` | `beautysh.cli.BeautyshCLI` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_إنشاء_بارسير` | `beautysh.cli.BeautyshCLI.create_parser` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_اقرأ_ملف` | `beautysh.cli.BeautyshCLI.read_file` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_اكتب_ملف` | `beautysh.cli.BeautyshCLI.write_file` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_برينت_هيلب` | `beautysh.cli.BeautyshCLI.print_help` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_بيوتيفي_ملف` | `beautysh.cli.BeautyshCLI.beautify_file` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_جلب_فيرسيون` | `beautysh.cli.BeautyshCLI.get_version` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_حمّل_كونفيجوراتيون` | `beautysh.cli.BeautyshCLI.load_configuration` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_كونفيجور_فورماتير` | `beautysh.cli.BeautyshCLI.configure_formatter` | دالة |
| `بيوتيش_كلي_بيوتيش_CLI_مين` | `beautysh.cli.BeautyshCLI.main` | دالة |
| `بيوتيش_كونستانتس_يندينت_تشانج` | `beautysh.constants.IndentChange` | دالة |
| `بيوتيش_إعداد_TAB_تشاراكتير` | `beautysh.config.TAB_CHARACTER` | ثابت |
| `بيوتيش_ترانسفورميرس_فاريابل_STYLE_براسيس` | `beautysh.transformers.VARIABLE_STYLE_BRACES` | ثابت |
| `بيوتيش_كلي_TAB_تشاراكتير` | `beautysh.cli.TAB_CHARACTER` | ثابت |
| `بيوتيش_كلي_افتراضي_TAB_SIZE` | `beautysh.cli.DEFAULT_TAB_SIZE` | ثابت |
| `بيوتيش_كونستانتس_TAB_تشاراكتير` | `beautysh.constants.TAB_CHARACTER` | ثابت |
| `بيوتيش_كونستانتس_افتراضي_TAB_SIZE` | `beautysh.constants.DEFAULT_TAB_SIZE` | ثابت |
| `بيوتيش_كونستانتس_افتراضي_TAB_نص` | `beautysh.constants.DEFAULT_TAB_STRING` | ثابت |
| `بيوتيش_كونستانتس_فاريابل_STYLE_براسيس` | `beautysh.constants.VARIABLE_STYLE_BRACES` | ثابت |
| `بيوتيش_كونستانتس_فونكتيون_STYLE_FNPAR` | `beautysh.constants.FUNCTION_STYLE_FNPAR` | ثابت |
| `بيوتيش_كونستانتس_فونكتيون_STYLE_بارونلي` | `beautysh.constants.FUNCTION_STYLE_PARONLY` | ثابت |
| `بيوتيش_كونستانتس_فونكتيون_STYLE_فنونلي` | `beautysh.constants.FUNCTION_STYLE_FNONLY` | ثابت |
| `بيوتيش_كونستانتس_يندينت_تشانج_NONE` | `beautysh.constants.IndentChange.NONE` | ثابت |
| `بيوتيش_كونستانتس_يندينت_تشانج_ديكريس` | `beautysh.constants.IndentChange.DECREASE` | ثابت |
| `بيوتيش_كونستانتس_يندينت_تشانج_ينكريس` | `beautysh.constants.IndentChange.INCREASE` | ثابت |
