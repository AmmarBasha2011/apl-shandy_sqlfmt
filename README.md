Last updated: 2026-12-04

# مكتبة shandy_sqlfmt للغة APL

مكتبة sqlfmt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlfmt`.

## التثبيت

```
عمار مكتبة تحميل shandy_sqlfmt
```

أو من داخل مشروعك:

```apl
استورد sqlfmt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlfmt`، فلازم تكون متسطبة:

```
pip install shandy-sqlfmt
```

## الكلمات اللي بتضيفها

**180 عنصراً عربياً** (الدوال: 127، الثوابت: 53).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقلفمت_إعداد_حمّل_إعداد_ملف` | `sqlfmt.config.load_config_file` | دالة |
| `سقلفمت_ابي_جلب_ماتشينج_باثس` | `sqlfmt.api.get_matching_paths` | دالة |
| `سقلفمت_ابي_شغّل` | `sqlfmt.api.run` | دالة |
| `سقلفمت_ابي_فورمات_نص` | `sqlfmt.api.format_string` | دالة |
| `سقلفمت_ابي_ينيتياليز_بروجريس_بار` | `sqlfmt.api.initialize_progress_bar` | دالة |
| `سقلفمت_استثناء_إيقاف_روليسيت_ليكسينج` | `sqlfmt.exception.StopRulesetLexing` | دالة |
| `سقلفمت_استثناء_سقلفمت_إعداد_خطأ` | `sqlfmt.exception.SqlfmtConfigError` | دالة |
| `سقلفمت_استثناء_سقلفمت_بارسينج_خطأ` | `sqlfmt.exception.SqlfmtParsingError` | دالة |
| `سقلفمت_استثناء_سقلفمت_براكيت_خطأ` | `sqlfmt.exception.SqlfmtBracketError` | دالة |
| `سقلفمت_استثناء_سقلفمت_خطأ` | `sqlfmt.exception.SqlfmtError` | دالة |
| `سقلفمت_استثناء_سقلفمت_سيجمينت_خطأ` | `sqlfmt.exception.SqlfmtSegmentError` | دالة |
| `سقلفمت_استثناء_سقلفمت_كونترول_فلو_استثناء` | `sqlfmt.exception.SqlfmtControlFlowException` | دالة |
| `سقلفمت_استثناء_سقلفمت_ونيكود_خطأ` | `sqlfmt.exception.SqlfmtUnicodeError` | دالة |
| `سقلفمت_استثناء_سقلفمت_يكويفالينك_خطأ` | `sqlfmt.exception.SqlfmtEquivalenceError` | دالة |
| `سقلفمت_استثناء_كانوت_ميرج_استثناء` | `sqlfmt.exception.CannotMergeException` | دالة |
| `سقلفمت_اكتيونس_أضف_جينجا_كومينت_إلى_بوفير` | `sqlfmt.actions.add_jinja_comment_to_buffer` | دالة |
| `سقلفمت_اكتيونس_أضف_كومينت_إلى_بوفير` | `sqlfmt.actions.add_comment_to_buffer` | دالة |
| `سقلفمت_اكتيونس_أضف_نود_إلى_بوفير` | `sqlfmt.actions.add_node_to_buffer` | دالة |
| `سقلفمت_اكتيونس_جمّع` | `sqlfmt.actions.group` | دالة |
| `سقلفمت_اكتيونس_ريس_سقلفمت_براكيت_خطأ` | `sqlfmt.actions.raise_sqlfmt_bracket_error` | دالة |
| `سقلفمت_اكتيونس_ساف_أضف_نود_إلى_بوفير` | `sqlfmt.actions.safe_add_node_to_buffer` | دالة |
| `سقلفمت_اكتيونس_ليكس_روليسيت` | `sqlfmt.actions.lex_ruleset` | دالة |
| `سقلفمت_اكتيونس_هاندل_بوتينتيالي_نيستيد_توكينس` | `sqlfmt.actions.handle_potentially_nested_tokens` | دالة |
| `سقلفمت_اكتيونس_هاندل_جينجا` | `sqlfmt.actions.handle_jinja` | دالة |
| `سقلفمت_اكتيونس_هاندل_جينجا_بلوك_بدء` | `sqlfmt.actions.handle_jinja_block_start` | دالة |
| `سقلفمت_اكتيونس_هاندل_جينجا_بلوك_كيورد` | `sqlfmt.actions.handle_jinja_block_keyword` | دالة |
| `سقلفمت_اكتيونس_هاندل_جينجا_بلوك_نهاية` | `sqlfmt.actions.handle_jinja_block_end` | دالة |
| `سقلفمت_اكتيونس_هاندل_جينجا_بيانات_بلوك_بدء` | `sqlfmt.actions.handle_jinja_data_block_start` | دالة |
| `سقلفمت_اكتيونس_هاندل_دل_اس` | `sqlfmt.actions.handle_ddl_as` | دالة |
| `سقلفمت_اكتيونس_هاندل_رقم` | `sqlfmt.actions.handle_number` | دالة |
| `سقلفمت_اكتيونس_هاندل_ريسيرفيد_كيورد` | `sqlfmt.actions.handle_reserved_keyword` | دالة |
| `سقلفمت_اكتيونس_هاندل_سيميكولون` | `sqlfmt.actions.handle_semicolon` | دالة |
| `سقلفمت_اكتيونس_هاندل_ضبط_وبيراتور` | `sqlfmt.actions.handle_set_operator` | دالة |
| `سقلفمت_اكتيونس_هاندل_كلوسينج_انجل_براكيت` | `sqlfmt.actions.handle_closing_angle_bracket` | دالة |
| `سقلفمت_اكتيونس_هاندل_نونريسيرفيد_توب_ليفيل_كيورد` | `sqlfmt.actions.handle_nonreserved_top_level_keyword` | دالة |
| `سقلفمت_اكتيونس_هاندل_نيولين` | `sqlfmt.actions.handle_newline` | دالة |
| `سقلفمت_اناليزير_اناليزير` | `sqlfmt.analyzer.Analyzer` | دالة |
| `سقلفمت_اناليزير_اناليزير_اسحب_روليس` | `sqlfmt.analyzer.Analyzer.pop_rules` | دالة |
| `سقلفمت_اناليزير_اناليزير_اكتب_بوفيرس_إلى_كويري` | `sqlfmt.analyzer.Analyzer.write_buffers_to_query` | دالة |
| `سقلفمت_اناليزير_اناليزير_امسح_بوفيرس` | `sqlfmt.analyzer.Analyzer.clear_buffers` | دالة |
| `سقلفمت_اناليزير_اناليزير_بارس_كويري` | `sqlfmt.analyzer.Analyzer.parse_query` | دالة |
| `سقلفمت_اناليزير_اناليزير_بوش_روليس` | `sqlfmt.analyzer.Analyzer.push_rules` | دالة |
| `سقلفمت_اناليزير_اناليزير_جلب_رول` | `sqlfmt.analyzer.Analyzer.get_rule` | دالة |
| `سقلفمت_اناليزير_اناليزير_سيرتش_فور_تيرميناتينج_توكين` | `sqlfmt.analyzer.Analyzer.search_for_terminating_token` | دالة |
| `سقلفمت_اناليزير_اناليزير_ليكس` | `sqlfmt.analyzer.Analyzer.lex` | دالة |
| `سقلفمت_اناليزير_اناليزير_ليكس_واحد` | `sqlfmt.analyzer.Analyzer.lex_one` | دالة |
| `سقلفمت_توكينس_توكين` | `sqlfmt.tokens.Token` | دالة |
| `سقلفمت_توكينس_توكين_فروم_طابق` | `sqlfmt.tokens.Token.from_match` | دالة |
| `سقلفمت_توكينس_توكين_نوع` | `sqlfmt.tokens.TokenType` | دالة |
| `سقلفمت_توكينس_توكين_نوع_دويس_نوت_ضبط_بريف_سقل_كونتيكست` | `sqlfmt.tokens.TokenType.does_not_set_prev_sql_context` | دالة |
| `سقلفمت_توكينس_توكين_نوع_ديفيديس_كويريس` | `sqlfmt.tokens.TokenType.divides_queries` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_أبداً_بريسيديد_حسب_سباك` | `sqlfmt.tokens.TokenType.is_never_preceded_by_space` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_بريسيديد_حسب_سباك_يكسيبت_بعد_افتح_براكيت` | `sqlfmt.tokens.TokenType.is_preceded_by_space_except_after_open_bracket` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_بوسيبل_اسم` | `sqlfmt.tokens.TokenType.is_possible_name` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_جينجا` | `sqlfmt.tokens.TokenType.is_jinja` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_جينجا_ستاتيمينت` | `sqlfmt.tokens.TokenType.is_jinja_statement` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_دائماً_لويركاسيد` | `sqlfmt.tokens.TokenType.is_always_lowercased` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_دائماً_وبيراتور` | `sqlfmt.tokens.TokenType.is_always_operator` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_وبينينج_براكيت` | `sqlfmt.tokens.TokenType.is_opening_bracket` | دالة |
| `سقلفمت_توكينس_توكين_نوع_هل_يكويفالينت_ين_اوتبوت` | `sqlfmt.tokens.TokenType.is_equivalent_in_output` | دالة |
| `سقلفمت_جينجافمت_بلاك_غلاف` | `sqlfmt.jinjafmt.BlackWrapper` | دالة |
| `سقلفمت_جينجافمت_بلاك_غلاف_فورمات_نص` | `sqlfmt.jinjafmt.BlackWrapper.format_string` | دالة |
| `سقلفمت_جينجافمت_جينجا_تاج` | `sqlfmt.jinjafmt.JinjaTag` | دالة |
| `سقلفمت_جينجافمت_جينجا_تاج_أقصى_كود_طول` | `sqlfmt.jinjafmt.JinjaTag.max_code_length` | دالة |
| `سقلفمت_جينجافمت_جينجا_تاج_فروم_نص` | `sqlfmt.jinjafmt.JinjaTag.from_string` | دالة |
| `سقلفمت_جينجافمت_جينجا_فورماتير` | `sqlfmt.jinjafmt.JinjaFormatter` | دالة |
| `سقلفمت_جينجافمت_جينجا_فورماتير_فورمات_سطر` | `sqlfmt.jinjafmt.JinjaFormatter.format_line` | دالة |
| `سقلفمت_دياليكت_بوليجلوت` | `sqlfmt.dialect.Polyglot` | دالة |
| `سقلفمت_دياليكت_بوليجلوت_جلب_روليس` | `sqlfmt.dialect.Polyglot.get_rules` | دالة |
| `سقلفمت_دياليكت_دياليكت` | `sqlfmt.dialect.Dialect` | دالة |
| `سقلفمت_دياليكت_دياليكت_جلب_روليس` | `sqlfmt.dialect.Dialect.get_rules` | دالة |
| `سقلفمت_دياليكت_دياليكت_ينيتياليز_اناليزير` | `sqlfmt.dialect.Dialect.initialize_analyzer` | دالة |
| `سقلفمت_دياليكت_كليك_هاوس` | `sqlfmt.dialect.ClickHouse` | دالة |
| `سقلفمت_ذاكرة_مؤقتة_اكتب_ذاكرة_مؤقتة` | `sqlfmt.cache.write_cache` | دالة |
| `سقلفمت_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة` | `sqlfmt.cache.clear_cache` | دالة |
| `سقلفمت_ذاكرة_مؤقتة_تشيك_ذاكرة_مؤقتة` | `sqlfmt.cache.check_cache` | دالة |
| `سقلفمت_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_ملف` | `sqlfmt.cache.get_cache_file` | دالة |
| `سقلفمت_ذاكرة_مؤقتة_حمّل_ذاكرة_مؤقتة` | `sqlfmt.cache.load_cache` | دالة |
| `سقلفمت_رول_رول` | `sqlfmt.rule.Rule` | دالة |
| `سقلفمت_روليس_كومون_جمّع` | `sqlfmt.rules.common.group` | دالة |
| `سقلفمت_ريبورت_ديسبلي_اوتبوت` | `sqlfmt.report.display_output` | دالة |
| `سقلفمت_ريبورت_ريبورت` | `sqlfmt.report.Report` | دالة |
| `سقلفمت_ريبورت_ريبورت_ديسبلي_ريبورت` | `sqlfmt.report.Report.display_report` | دالة |
| `سقلفمت_ريبورت_ستيل_اوتبوت` | `sqlfmt.report.style_output` | دالة |
| `سقلفمت_ريبورت_سقل_فورمات_نتيجة` | `sqlfmt.report.SqlFormatResult` | دالة |
| `سقلفمت_ريبورت_سقل_فورمات_نتيجة_ميب_برينت_إلى_ستداوت` | `sqlfmt.report.SqlFormatResult.maybe_print_to_stdout` | دالة |
| `سقلفمت_ريبورت_ونستيل_اوتبوت` | `sqlfmt.report.unstyle_output` | دالة |
| `سقلفمت_سبليتير_سطر_سبليتير` | `sqlfmt.splitter.LineSplitter` | دالة |
| `سقلفمت_سبليتير_سطر_سبليتير_قسّم_عند_فهرس` | `sqlfmt.splitter.LineSplitter.split_at_index` | دالة |
| `سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم` | `sqlfmt.splitter.LineSplitter.maybe_split` | دالة |
| `سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم_بعد` | `sqlfmt.splitter.LineSplitter.maybe_split_after` | دالة |
| `سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم_بيتوين_براكيتس` | `sqlfmt.splitter.LineSplitter.maybe_split_between_brackets` | دالة |
| `سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم_قبل` | `sqlfmt.splitter.LineSplitter.maybe_split_before` | دالة |
| `سقلفمت_سطر_سطر` | `sqlfmt.line.Line` | دالة |
| `سقلفمت_سطر_سطر_ريندير_ويث_كومينتس` | `sqlfmt.line.Line.render_with_comments` | دالة |
| `سقلفمت_سطر_سطر_ستارتس_جديد_سيجمينت` | `sqlfmt.line.Line.starts_new_segment` | دالة |
| `سقلفمت_سطر_سطر_فروم_نوديس` | `sqlfmt.line.Line.from_nodes` | دالة |
| `سقلفمت_سطر_سطر_هل_تو_لونج` | `sqlfmt.line.Line.is_too_long` | دالة |
| `سقلفمت_سيجمينت_إنشاء_سيجمينتس_فروم_أسطر` | `sqlfmt.segment.create_segments_from_lines` | دالة |
| `سقلفمت_سيجمينت_سيجمينت` | `sqlfmt.segment.Segment` | دالة |
| `سقلفمت_سيجمينت_سيجمينت_قسّم_بعد` | `sqlfmt.segment.Segment.split_after` | دالة |
| `سقلفمت_كلي_شو_ويلكوم_ميساج` | `sqlfmt.cli.show_welcome_message` | دالة |
| `سقلفمت_كومينت_كومينت` | `sqlfmt.comment.Comment` | دالة |
| `سقلفمت_كومينت_كومينت_ريندير_ستاندالون` | `sqlfmt.comment.Comment.render_standalone` | دالة |
| `سقلفمت_كومينت_كومينت_ريندير_ينلين` | `sqlfmt.comment.Comment.render_inline` | دالة |
| `سقلفمت_كويري_فورماتير_كويري_فورماتير` | `sqlfmt.query_formatter.QueryFormatter` | دالة |
| `سقلفمت_كويري_فورماتير_كويري_فورماتير_فورمات` | `sqlfmt.query_formatter.QueryFormatter.format` | دالة |
| `سقلفمت_كويري_كويري` | `sqlfmt.query.Query` | دالة |
| `سقلفمت_ميرجير_سطر_ميرجير` | `sqlfmt.merger.LineMerger` | دالة |
| `سقلفمت_ميرجير_سطر_ميرجير_إنشاء_ميرجيد_سطر` | `sqlfmt.merger.LineMerger.create_merged_line` | دالة |
| `سقلفمت_ميرجير_سطر_ميرجير_ساف_إنشاء_ميرجيد_سطر` | `sqlfmt.merger.LineMerger.safe_create_merged_line` | دالة |
| `سقلفمت_ميرجير_سطر_ميرجير_ميب_ميرج_أسطر` | `sqlfmt.merger.LineMerger.maybe_merge_lines` | دالة |
| `سقلفمت_نمط_نمط` | `sqlfmt.mode.Mode` | دالة |
| `سقلفمت_نود_جلب_بريفياوس_توكين` | `sqlfmt.node.get_previous_token` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير` | `sqlfmt.node_manager.NodeManager` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_ألحق_نيولين` | `sqlfmt.node_manager.NodeManager.append_newline` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_إنشاء_نود` | `sqlfmt.node_manager.NodeManager.create_node` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_افتح_براكيتس` | `sqlfmt.node_manager.NodeManager.open_brackets` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_ديسابل_فورماتينج` | `sqlfmt.node_manager.NodeManager.disable_formatting` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_ريس_عند_ميسماتشيد_براكيت` | `sqlfmt.node_manager.NodeManager.raise_on_mismatched_bracket` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_ريس_عند_ميسماتشيد_جينجا_تاجس` | `sqlfmt.node_manager.NodeManager.raise_on_mismatched_jinja_tags` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_ستاندارديز_قيمة` | `sqlfmt.node_manager.NodeManager.standardize_value` | دالة |
| `سقلفمت_نود_ماناجير_نود_ماناجير_وهيتيسباك` | `sqlfmt.node_manager.NodeManager.whitespace` | دالة |
| `سقلفمت_نود_نود` | `sqlfmt.node.Node` | دالة |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك` | `sqlfmt.operator_precedence.OperatorPrecedence` | دالة |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_تيرس` | `sqlfmt.operator_precedence.OperatorPrecedence.tiers` | دالة |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_فروم_نود` | `sqlfmt.operator_precedence.OperatorPrecedence.from_node` | دالة |
| `سقلفمت_اكتيونس_MAYBE_وهيتيسباسيس` | `sqlfmt.actions.MAYBE_WHITESPACES` | ثابت |
| `سقلفمت_اكتيونس_TYPE_تشيكينج` | `sqlfmt.actions.TYPE_CHECKING` | ثابت |
| `سقلفمت_رول_MAYBE_وهيتيسباسيس` | `sqlfmt.rule.MAYBE_WHITESPACES` | ثابت |
| `سقلفمت_رول_TYPE_تشيكينج` | `sqlfmt.rule.TYPE_CHECKING` | ثابت |
| `سقلفمت_روليس_ALTER_DROP_فونكتيون` | `sqlfmt.rules.ALTER_DROP_FUNCTION` | ثابت |
| `سقلفمت_روليس_ALTER_واريهاوس` | `sqlfmt.rules.ALTER_WAREHOUSE` | ثابت |
| `سقلفمت_روليس_إنشاء_فونكتيون` | `sqlfmt.rules.CREATE_FUNCTION` | ثابت |
| `سقلفمت_روليس_إنشاء_كلونابل` | `sqlfmt.rules.CREATE_CLONABLE` | ثابت |
| `سقلفمت_روليس_إنشاء_واريهاوس` | `sqlfmt.rules.CREATE_WAREHOUSE` | ثابت |
| `سقلفمت_روليس_براجما_SET_CALL` | `sqlfmt.rules.PRAGMA_SET_CALL` | ثابت |
| `سقلفمت_روليس_براجما_براجما_SET_CALL` | `sqlfmt.rules.pragma.PRAGMA_SET_CALL` | ثابت |
| `سقلفمت_روليس_جينجا_نيولين` | `sqlfmt.rules.jinja.NEWLINE` | ثابت |
| `سقلفمت_روليس_فونكتيون_ALTER_DROP_فونكتيون` | `sqlfmt.rules.function.ALTER_DROP_FUNCTION` | ثابت |
| `سقلفمت_روليس_فونكتيون_إنشاء_فونكتيون` | `sqlfmt.rules.function.CREATE_FUNCTION` | ثابت |
| `سقلفمت_روليس_كلون_إنشاء_كلونابل` | `sqlfmt.rules.clone.CREATE_CLONABLE` | ثابت |
| `سقلفمت_روليس_كور_EOL` | `sqlfmt.rules.core.EOL` | ثابت |
| `سقلفمت_روليس_كور_JINJA_START` | `sqlfmt.rules.core.JINJA_START` | ثابت |
| `سقلفمت_روليس_كور_SQL_كوتيد_EXP` | `sqlfmt.rules.core.SQL_QUOTED_EXP` | ثابت |
| `سقلفمت_روليس_كور_SQL_كومينت` | `sqlfmt.rules.core.SQL_COMMENT` | ثابت |
| `سقلفمت_روليس_كور_نيولين` | `sqlfmt.rules.core.NEWLINE` | ثابت |
| `سقلفمت_روليس_كومون_ALTER_DROP_فونكتيون` | `sqlfmt.rules.common.ALTER_DROP_FUNCTION` | ثابت |
| `سقلفمت_روليس_كومون_ALTER_واريهاوس` | `sqlfmt.rules.common.ALTER_WAREHOUSE` | ثابت |
| `سقلفمت_روليس_كومون_EOL` | `sqlfmt.rules.common.EOL` | ثابت |
| `سقلفمت_روليس_كومون_JINJA_START` | `sqlfmt.rules.common.JINJA_START` | ثابت |
| `سقلفمت_روليس_كومون_SQL_كوتيد_EXP` | `sqlfmt.rules.common.SQL_QUOTED_EXP` | ثابت |
| `سقلفمت_روليس_كومون_SQL_كومينت` | `sqlfmt.rules.common.SQL_COMMENT` | ثابت |
| `سقلفمت_روليس_كومون_SQL_كومينت_START` | `sqlfmt.rules.common.SQL_COMMENT_START` | ثابت |
| `سقلفمت_روليس_كومون_إنشاء_فونكتيون` | `sqlfmt.rules.common.CREATE_FUNCTION` | ثابت |
| `سقلفمت_روليس_كومون_إنشاء_كلونابل` | `sqlfmt.rules.common.CREATE_CLONABLE` | ثابت |
| `سقلفمت_روليس_كومون_إنشاء_واريهاوس` | `sqlfmt.rules.common.CREATE_WAREHOUSE` | ثابت |
| `سقلفمت_روليس_كومون_براجما_SET_CALL` | `sqlfmt.rules.common.PRAGMA_SET_CALL` | ثابت |
| `سقلفمت_روليس_كومون_نيولين` | `sqlfmt.rules.common.NEWLINE` | ثابت |
| `سقلفمت_روليس_واريهاوس_ALTER_واريهاوس` | `sqlfmt.rules.warehouse.ALTER_WAREHOUSE` | ثابت |
| `سقلفمت_روليس_واريهاوس_إنشاء_واريهاوس` | `sqlfmt.rules.warehouse.CREATE_WAREHOUSE` | ثابت |
| `سقلفمت_روليس_ونسوبورتيد_JINJA_START` | `sqlfmt.rules.unsupported.JINJA_START` | ثابت |
| `سقلفمت_روليس_ونسوبورتيد_SQL_كوتيد_EXP` | `sqlfmt.rules.unsupported.SQL_QUOTED_EXP` | ثابت |
| `سقلفمت_روليس_ونسوبورتيد_SQL_كومينت_START` | `sqlfmt.rules.unsupported.SQL_COMMENT_START` | ثابت |
| `سقلفمت_روليس_ونسوبورتيد_نيولين` | `sqlfmt.rules.unsupported.NEWLINE` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_AS` | `sqlfmt.operator_precedence.OperatorPrecedence.AS` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_BOOL_AND` | `sqlfmt.operator_precedence.OperatorPrecedence.BOOL_AND` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_BOOL_NOT` | `sqlfmt.operator_precedence.OperatorPrecedence.BOOL_NOT` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_BOOL_OR` | `sqlfmt.operator_precedence.OperatorPrecedence.BOOL_OR` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_ON` | `sqlfmt.operator_precedence.OperatorPrecedence.ON` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_OTHER` | `sqlfmt.operator_precedence.OperatorPrecedence.OTHER` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_OTHER_TIGHT` | `sqlfmt.operator_precedence.OperatorPrecedence.OTHER_TIGHT` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_اديتيون` | `sqlfmt.operator_precedence.OperatorPrecedence.ADDITION` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_بريسينك` | `sqlfmt.operator_precedence.OperatorPrecedence.PRESENCE` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_داوبل_COLON` | `sqlfmt.operator_precedence.OperatorPrecedence.DOUBLE_COLON` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_سكوار_براكيتس` | `sqlfmt.operator_precedence.OperatorPrecedence.SQUARE_BRACKETS` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_كومباراتورس` | `sqlfmt.operator_precedence.OperatorPrecedence.COMPARATORS` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_مولتيبليكاتيون` | `sqlfmt.operator_precedence.OperatorPrecedence.MULTIPLICATION` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_ميمبيرشيب` | `sqlfmt.operator_precedence.OperatorPrecedence.MEMBERSHIP` | ثابت |
| `سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_يكسبونينت` | `sqlfmt.operator_precedence.OperatorPrecedence.EXPONENT` | ثابت |
