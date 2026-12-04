"""مولّد تلقائياً — مكتبة shandy_sqlfmt لـ APL.

مكتبة sqlfmt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlfmt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHANDY_SQLFMT_FUNCS = {
    "سقلفمت_إعداد_حمّل_إعداد_ملف": "sqlfmt.config.load_config_file",
    "سقلفمت_ابي_جلب_ماتشينج_باثس": "sqlfmt.api.get_matching_paths",
    "سقلفمت_ابي_شغّل": "sqlfmt.api.run",
    "سقلفمت_ابي_فورمات_نص": "sqlfmt.api.format_string",
    "سقلفمت_ابي_ينيتياليز_بروجريس_بار": "sqlfmt.api.initialize_progress_bar",
    "سقلفمت_استثناء_إيقاف_روليسيت_ليكسينج": "sqlfmt.exception.StopRulesetLexing",
    "سقلفمت_استثناء_سقلفمت_إعداد_خطأ": "sqlfmt.exception.SqlfmtConfigError",
    "سقلفمت_استثناء_سقلفمت_بارسينج_خطأ": "sqlfmt.exception.SqlfmtParsingError",
    "سقلفمت_استثناء_سقلفمت_براكيت_خطأ": "sqlfmt.exception.SqlfmtBracketError",
    "سقلفمت_استثناء_سقلفمت_خطأ": "sqlfmt.exception.SqlfmtError",
    "سقلفمت_استثناء_سقلفمت_سيجمينت_خطأ": "sqlfmt.exception.SqlfmtSegmentError",
    "سقلفمت_استثناء_سقلفمت_كونترول_فلو_استثناء": "sqlfmt.exception.SqlfmtControlFlowException",
    "سقلفمت_استثناء_سقلفمت_ونيكود_خطأ": "sqlfmt.exception.SqlfmtUnicodeError",
    "سقلفمت_استثناء_سقلفمت_يكويفالينك_خطأ": "sqlfmt.exception.SqlfmtEquivalenceError",
    "سقلفمت_استثناء_كانوت_ميرج_استثناء": "sqlfmt.exception.CannotMergeException",
    "سقلفمت_اكتيونس_أضف_جينجا_كومينت_إلى_بوفير": "sqlfmt.actions.add_jinja_comment_to_buffer",
    "سقلفمت_اكتيونس_أضف_كومينت_إلى_بوفير": "sqlfmt.actions.add_comment_to_buffer",
    "سقلفمت_اكتيونس_أضف_نود_إلى_بوفير": "sqlfmt.actions.add_node_to_buffer",
    "سقلفمت_اكتيونس_جمّع": "sqlfmt.actions.group",
    "سقلفمت_اكتيونس_ريس_سقلفمت_براكيت_خطأ": "sqlfmt.actions.raise_sqlfmt_bracket_error",
    "سقلفمت_اكتيونس_ساف_أضف_نود_إلى_بوفير": "sqlfmt.actions.safe_add_node_to_buffer",
    "سقلفمت_اكتيونس_ليكس_روليسيت": "sqlfmt.actions.lex_ruleset",
    "سقلفمت_اكتيونس_هاندل_بوتينتيالي_نيستيد_توكينس": "sqlfmt.actions.handle_potentially_nested_tokens",
    "سقلفمت_اكتيونس_هاندل_جينجا": "sqlfmt.actions.handle_jinja",
    "سقلفمت_اكتيونس_هاندل_جينجا_بلوك_بدء": "sqlfmt.actions.handle_jinja_block_start",
    "سقلفمت_اكتيونس_هاندل_جينجا_بلوك_كيورد": "sqlfmt.actions.handle_jinja_block_keyword",
    "سقلفمت_اكتيونس_هاندل_جينجا_بلوك_نهاية": "sqlfmt.actions.handle_jinja_block_end",
    "سقلفمت_اكتيونس_هاندل_جينجا_بيانات_بلوك_بدء": "sqlfmt.actions.handle_jinja_data_block_start",
    "سقلفمت_اكتيونس_هاندل_دل_اس": "sqlfmt.actions.handle_ddl_as",
    "سقلفمت_اكتيونس_هاندل_رقم": "sqlfmt.actions.handle_number",
    "سقلفمت_اكتيونس_هاندل_ريسيرفيد_كيورد": "sqlfmt.actions.handle_reserved_keyword",
    "سقلفمت_اكتيونس_هاندل_سيميكولون": "sqlfmt.actions.handle_semicolon",
    "سقلفمت_اكتيونس_هاندل_ضبط_وبيراتور": "sqlfmt.actions.handle_set_operator",
    "سقلفمت_اكتيونس_هاندل_كلوسينج_انجل_براكيت": "sqlfmt.actions.handle_closing_angle_bracket",
    "سقلفمت_اكتيونس_هاندل_نونريسيرفيد_توب_ليفيل_كيورد": "sqlfmt.actions.handle_nonreserved_top_level_keyword",
    "سقلفمت_اكتيونس_هاندل_نيولين": "sqlfmt.actions.handle_newline",
    "سقلفمت_اناليزير_اناليزير": "sqlfmt.analyzer.Analyzer",
    "سقلفمت_اناليزير_اناليزير_اسحب_روليس": "sqlfmt.analyzer.Analyzer.pop_rules",
    "سقلفمت_اناليزير_اناليزير_اكتب_بوفيرس_إلى_كويري": "sqlfmt.analyzer.Analyzer.write_buffers_to_query",
    "سقلفمت_اناليزير_اناليزير_امسح_بوفيرس": "sqlfmt.analyzer.Analyzer.clear_buffers",
    "سقلفمت_اناليزير_اناليزير_بارس_كويري": "sqlfmt.analyzer.Analyzer.parse_query",
    "سقلفمت_اناليزير_اناليزير_بوش_روليس": "sqlfmt.analyzer.Analyzer.push_rules",
    "سقلفمت_اناليزير_اناليزير_جلب_رول": "sqlfmt.analyzer.Analyzer.get_rule",
    "سقلفمت_اناليزير_اناليزير_سيرتش_فور_تيرميناتينج_توكين": "sqlfmt.analyzer.Analyzer.search_for_terminating_token",
    "سقلفمت_اناليزير_اناليزير_ليكس": "sqlfmt.analyzer.Analyzer.lex",
    "سقلفمت_اناليزير_اناليزير_ليكس_واحد": "sqlfmt.analyzer.Analyzer.lex_one",
    "سقلفمت_توكينس_توكين": "sqlfmt.tokens.Token",
    "سقلفمت_توكينس_توكين_فروم_طابق": "sqlfmt.tokens.Token.from_match",
    "سقلفمت_توكينس_توكين_نوع": "sqlfmt.tokens.TokenType",
    "سقلفمت_توكينس_توكين_نوع_دويس_نوت_ضبط_بريف_سقل_كونتيكست": "sqlfmt.tokens.TokenType.does_not_set_prev_sql_context",
    "سقلفمت_توكينس_توكين_نوع_ديفيديس_كويريس": "sqlfmt.tokens.TokenType.divides_queries",
    "سقلفمت_توكينس_توكين_نوع_هل_أبداً_بريسيديد_حسب_سباك": "sqlfmt.tokens.TokenType.is_never_preceded_by_space",
    "سقلفمت_توكينس_توكين_نوع_هل_بريسيديد_حسب_سباك_يكسيبت_بعد_افتح_براكيت": "sqlfmt.tokens.TokenType.is_preceded_by_space_except_after_open_bracket",
    "سقلفمت_توكينس_توكين_نوع_هل_بوسيبل_اسم": "sqlfmt.tokens.TokenType.is_possible_name",
    "سقلفمت_توكينس_توكين_نوع_هل_جينجا": "sqlfmt.tokens.TokenType.is_jinja",
    "سقلفمت_توكينس_توكين_نوع_هل_جينجا_ستاتيمينت": "sqlfmt.tokens.TokenType.is_jinja_statement",
    "سقلفمت_توكينس_توكين_نوع_هل_دائماً_لويركاسيد": "sqlfmt.tokens.TokenType.is_always_lowercased",
    "سقلفمت_توكينس_توكين_نوع_هل_دائماً_وبيراتور": "sqlfmt.tokens.TokenType.is_always_operator",
    "سقلفمت_توكينس_توكين_نوع_هل_وبينينج_براكيت": "sqlfmt.tokens.TokenType.is_opening_bracket",
    "سقلفمت_توكينس_توكين_نوع_هل_يكويفالينت_ين_اوتبوت": "sqlfmt.tokens.TokenType.is_equivalent_in_output",
    "سقلفمت_جينجافمت_بلاك_غلاف": "sqlfmt.jinjafmt.BlackWrapper",
    "سقلفمت_جينجافمت_بلاك_غلاف_فورمات_نص": "sqlfmt.jinjafmt.BlackWrapper.format_string",
    "سقلفمت_جينجافمت_جينجا_تاج": "sqlfmt.jinjafmt.JinjaTag",
    "سقلفمت_جينجافمت_جينجا_تاج_أقصى_كود_طول": "sqlfmt.jinjafmt.JinjaTag.max_code_length",
    "سقلفمت_جينجافمت_جينجا_تاج_فروم_نص": "sqlfmt.jinjafmt.JinjaTag.from_string",
    "سقلفمت_جينجافمت_جينجا_فورماتير": "sqlfmt.jinjafmt.JinjaFormatter",
    "سقلفمت_جينجافمت_جينجا_فورماتير_فورمات_سطر": "sqlfmt.jinjafmt.JinjaFormatter.format_line",
    "سقلفمت_دياليكت_بوليجلوت": "sqlfmt.dialect.Polyglot",
    "سقلفمت_دياليكت_بوليجلوت_جلب_روليس": "sqlfmt.dialect.Polyglot.get_rules",
    "سقلفمت_دياليكت_دياليكت": "sqlfmt.dialect.Dialect",
    "سقلفمت_دياليكت_دياليكت_جلب_روليس": "sqlfmt.dialect.Dialect.get_rules",
    "سقلفمت_دياليكت_دياليكت_ينيتياليز_اناليزير": "sqlfmt.dialect.Dialect.initialize_analyzer",
    "سقلفمت_دياليكت_كليك_هاوس": "sqlfmt.dialect.ClickHouse",
    "سقلفمت_ذاكرة_مؤقتة_اكتب_ذاكرة_مؤقتة": "sqlfmt.cache.write_cache",
    "سقلفمت_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة": "sqlfmt.cache.clear_cache",
    "سقلفمت_ذاكرة_مؤقتة_تشيك_ذاكرة_مؤقتة": "sqlfmt.cache.check_cache",
    "سقلفمت_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_ملف": "sqlfmt.cache.get_cache_file",
    "سقلفمت_ذاكرة_مؤقتة_حمّل_ذاكرة_مؤقتة": "sqlfmt.cache.load_cache",
    "سقلفمت_رول_رول": "sqlfmt.rule.Rule",
    "سقلفمت_روليس_كومون_جمّع": "sqlfmt.rules.common.group",
    "سقلفمت_ريبورت_ديسبلي_اوتبوت": "sqlfmt.report.display_output",
    "سقلفمت_ريبورت_ريبورت": "sqlfmt.report.Report",
    "سقلفمت_ريبورت_ريبورت_ديسبلي_ريبورت": "sqlfmt.report.Report.display_report",
    "سقلفمت_ريبورت_ستيل_اوتبوت": "sqlfmt.report.style_output",
    "سقلفمت_ريبورت_سقل_فورمات_نتيجة": "sqlfmt.report.SqlFormatResult",
    "سقلفمت_ريبورت_سقل_فورمات_نتيجة_ميب_برينت_إلى_ستداوت": "sqlfmt.report.SqlFormatResult.maybe_print_to_stdout",
    "سقلفمت_ريبورت_ونستيل_اوتبوت": "sqlfmt.report.unstyle_output",
    "سقلفمت_سبليتير_سطر_سبليتير": "sqlfmt.splitter.LineSplitter",
    "سقلفمت_سبليتير_سطر_سبليتير_قسّم_عند_فهرس": "sqlfmt.splitter.LineSplitter.split_at_index",
    "سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم": "sqlfmt.splitter.LineSplitter.maybe_split",
    "سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم_بعد": "sqlfmt.splitter.LineSplitter.maybe_split_after",
    "سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم_بيتوين_براكيتس": "sqlfmt.splitter.LineSplitter.maybe_split_between_brackets",
    "سقلفمت_سبليتير_سطر_سبليتير_ميب_قسّم_قبل": "sqlfmt.splitter.LineSplitter.maybe_split_before",
    "سقلفمت_سطر_سطر": "sqlfmt.line.Line",
    "سقلفمت_سطر_سطر_ريندير_ويث_كومينتس": "sqlfmt.line.Line.render_with_comments",
    "سقلفمت_سطر_سطر_ستارتس_جديد_سيجمينت": "sqlfmt.line.Line.starts_new_segment",
    "سقلفمت_سطر_سطر_فروم_نوديس": "sqlfmt.line.Line.from_nodes",
    "سقلفمت_سطر_سطر_هل_تو_لونج": "sqlfmt.line.Line.is_too_long",
    "سقلفمت_سيجمينت_إنشاء_سيجمينتس_فروم_أسطر": "sqlfmt.segment.create_segments_from_lines",
    "سقلفمت_سيجمينت_سيجمينت": "sqlfmt.segment.Segment",
    "سقلفمت_سيجمينت_سيجمينت_قسّم_بعد": "sqlfmt.segment.Segment.split_after",
    "سقلفمت_كلي_شو_ويلكوم_ميساج": "sqlfmt.cli.show_welcome_message",
    "سقلفمت_كومينت_كومينت": "sqlfmt.comment.Comment",
    "سقلفمت_كومينت_كومينت_ريندير_ستاندالون": "sqlfmt.comment.Comment.render_standalone",
    "سقلفمت_كومينت_كومينت_ريندير_ينلين": "sqlfmt.comment.Comment.render_inline",
    "سقلفمت_كويري_فورماتير_كويري_فورماتير": "sqlfmt.query_formatter.QueryFormatter",
    "سقلفمت_كويري_فورماتير_كويري_فورماتير_فورمات": "sqlfmt.query_formatter.QueryFormatter.format",
    "سقلفمت_كويري_كويري": "sqlfmt.query.Query",
    "سقلفمت_ميرجير_سطر_ميرجير": "sqlfmt.merger.LineMerger",
    "سقلفمت_ميرجير_سطر_ميرجير_إنشاء_ميرجيد_سطر": "sqlfmt.merger.LineMerger.create_merged_line",
    "سقلفمت_ميرجير_سطر_ميرجير_ساف_إنشاء_ميرجيد_سطر": "sqlfmt.merger.LineMerger.safe_create_merged_line",
    "سقلفمت_ميرجير_سطر_ميرجير_ميب_ميرج_أسطر": "sqlfmt.merger.LineMerger.maybe_merge_lines",
    "سقلفمت_نمط_نمط": "sqlfmt.mode.Mode",
    "سقلفمت_نود_جلب_بريفياوس_توكين": "sqlfmt.node.get_previous_token",
    "سقلفمت_نود_ماناجير_نود_ماناجير": "sqlfmt.node_manager.NodeManager",
    "سقلفمت_نود_ماناجير_نود_ماناجير_ألحق_نيولين": "sqlfmt.node_manager.NodeManager.append_newline",
    "سقلفمت_نود_ماناجير_نود_ماناجير_إنشاء_نود": "sqlfmt.node_manager.NodeManager.create_node",
    "سقلفمت_نود_ماناجير_نود_ماناجير_افتح_براكيتس": "sqlfmt.node_manager.NodeManager.open_brackets",
    "سقلفمت_نود_ماناجير_نود_ماناجير_ديسابل_فورماتينج": "sqlfmt.node_manager.NodeManager.disable_formatting",
    "سقلفمت_نود_ماناجير_نود_ماناجير_ريس_عند_ميسماتشيد_براكيت": "sqlfmt.node_manager.NodeManager.raise_on_mismatched_bracket",
    "سقلفمت_نود_ماناجير_نود_ماناجير_ريس_عند_ميسماتشيد_جينجا_تاجس": "sqlfmt.node_manager.NodeManager.raise_on_mismatched_jinja_tags",
    "سقلفمت_نود_ماناجير_نود_ماناجير_ستاندارديز_قيمة": "sqlfmt.node_manager.NodeManager.standardize_value",
    "سقلفمت_نود_ماناجير_نود_ماناجير_وهيتيسباك": "sqlfmt.node_manager.NodeManager.whitespace",
    "سقلفمت_نود_نود": "sqlfmt.node.Node",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك": "sqlfmt.operator_precedence.OperatorPrecedence",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_تيرس": "sqlfmt.operator_precedence.OperatorPrecedence.tiers",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_فروم_نود": "sqlfmt.operator_precedence.OperatorPrecedence.from_node",
}

SHANDY_SQLFMT_CONSTS = {
    "سقلفمت_اكتيونس_MAYBE_وهيتيسباسيس": "sqlfmt.actions.MAYBE_WHITESPACES",
    "سقلفمت_اكتيونس_TYPE_تشيكينج": "sqlfmt.actions.TYPE_CHECKING",
    "سقلفمت_رول_MAYBE_وهيتيسباسيس": "sqlfmt.rule.MAYBE_WHITESPACES",
    "سقلفمت_رول_TYPE_تشيكينج": "sqlfmt.rule.TYPE_CHECKING",
    "سقلفمت_روليس_ALTER_DROP_فونكتيون": "sqlfmt.rules.ALTER_DROP_FUNCTION",
    "سقلفمت_روليس_ALTER_واريهاوس": "sqlfmt.rules.ALTER_WAREHOUSE",
    "سقلفمت_روليس_إنشاء_فونكتيون": "sqlfmt.rules.CREATE_FUNCTION",
    "سقلفمت_روليس_إنشاء_كلونابل": "sqlfmt.rules.CREATE_CLONABLE",
    "سقلفمت_روليس_إنشاء_واريهاوس": "sqlfmt.rules.CREATE_WAREHOUSE",
    "سقلفمت_روليس_براجما_SET_CALL": "sqlfmt.rules.PRAGMA_SET_CALL",
    "سقلفمت_روليس_براجما_براجما_SET_CALL": "sqlfmt.rules.pragma.PRAGMA_SET_CALL",
    "سقلفمت_روليس_جينجا_نيولين": "sqlfmt.rules.jinja.NEWLINE",
    "سقلفمت_روليس_فونكتيون_ALTER_DROP_فونكتيون": "sqlfmt.rules.function.ALTER_DROP_FUNCTION",
    "سقلفمت_روليس_فونكتيون_إنشاء_فونكتيون": "sqlfmt.rules.function.CREATE_FUNCTION",
    "سقلفمت_روليس_كلون_إنشاء_كلونابل": "sqlfmt.rules.clone.CREATE_CLONABLE",
    "سقلفمت_روليس_كور_EOL": "sqlfmt.rules.core.EOL",
    "سقلفمت_روليس_كور_JINJA_START": "sqlfmt.rules.core.JINJA_START",
    "سقلفمت_روليس_كور_SQL_كوتيد_EXP": "sqlfmt.rules.core.SQL_QUOTED_EXP",
    "سقلفمت_روليس_كور_SQL_كومينت": "sqlfmt.rules.core.SQL_COMMENT",
    "سقلفمت_روليس_كور_نيولين": "sqlfmt.rules.core.NEWLINE",
    "سقلفمت_روليس_كومون_ALTER_DROP_فونكتيون": "sqlfmt.rules.common.ALTER_DROP_FUNCTION",
    "سقلفمت_روليس_كومون_ALTER_واريهاوس": "sqlfmt.rules.common.ALTER_WAREHOUSE",
    "سقلفمت_روليس_كومون_EOL": "sqlfmt.rules.common.EOL",
    "سقلفمت_روليس_كومون_JINJA_START": "sqlfmt.rules.common.JINJA_START",
    "سقلفمت_روليس_كومون_SQL_كوتيد_EXP": "sqlfmt.rules.common.SQL_QUOTED_EXP",
    "سقلفمت_روليس_كومون_SQL_كومينت": "sqlfmt.rules.common.SQL_COMMENT",
    "سقلفمت_روليس_كومون_SQL_كومينت_START": "sqlfmt.rules.common.SQL_COMMENT_START",
    "سقلفمت_روليس_كومون_إنشاء_فونكتيون": "sqlfmt.rules.common.CREATE_FUNCTION",
    "سقلفمت_روليس_كومون_إنشاء_كلونابل": "sqlfmt.rules.common.CREATE_CLONABLE",
    "سقلفمت_روليس_كومون_إنشاء_واريهاوس": "sqlfmt.rules.common.CREATE_WAREHOUSE",
    "سقلفمت_روليس_كومون_براجما_SET_CALL": "sqlfmt.rules.common.PRAGMA_SET_CALL",
    "سقلفمت_روليس_كومون_نيولين": "sqlfmt.rules.common.NEWLINE",
    "سقلفمت_روليس_واريهاوس_ALTER_واريهاوس": "sqlfmt.rules.warehouse.ALTER_WAREHOUSE",
    "سقلفمت_روليس_واريهاوس_إنشاء_واريهاوس": "sqlfmt.rules.warehouse.CREATE_WAREHOUSE",
    "سقلفمت_روليس_ونسوبورتيد_JINJA_START": "sqlfmt.rules.unsupported.JINJA_START",
    "سقلفمت_روليس_ونسوبورتيد_SQL_كوتيد_EXP": "sqlfmt.rules.unsupported.SQL_QUOTED_EXP",
    "سقلفمت_روليس_ونسوبورتيد_SQL_كومينت_START": "sqlfmt.rules.unsupported.SQL_COMMENT_START",
    "سقلفمت_روليس_ونسوبورتيد_نيولين": "sqlfmt.rules.unsupported.NEWLINE",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_AS": "sqlfmt.operator_precedence.OperatorPrecedence.AS",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_BOOL_AND": "sqlfmt.operator_precedence.OperatorPrecedence.BOOL_AND",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_BOOL_NOT": "sqlfmt.operator_precedence.OperatorPrecedence.BOOL_NOT",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_BOOL_OR": "sqlfmt.operator_precedence.OperatorPrecedence.BOOL_OR",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_ON": "sqlfmt.operator_precedence.OperatorPrecedence.ON",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_OTHER": "sqlfmt.operator_precedence.OperatorPrecedence.OTHER",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_OTHER_TIGHT": "sqlfmt.operator_precedence.OperatorPrecedence.OTHER_TIGHT",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_اديتيون": "sqlfmt.operator_precedence.OperatorPrecedence.ADDITION",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_بريسينك": "sqlfmt.operator_precedence.OperatorPrecedence.PRESENCE",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_داوبل_COLON": "sqlfmt.operator_precedence.OperatorPrecedence.DOUBLE_COLON",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_سكوار_براكيتس": "sqlfmt.operator_precedence.OperatorPrecedence.SQUARE_BRACKETS",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_كومباراتورس": "sqlfmt.operator_precedence.OperatorPrecedence.COMPARATORS",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_مولتيبليكاتيون": "sqlfmt.operator_precedence.OperatorPrecedence.MULTIPLICATION",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_ميمبيرشيب": "sqlfmt.operator_precedence.OperatorPrecedence.MEMBERSHIP",
    "سقلفمت_وبيراتور_بريسيدينك_وبيراتور_بريسيدينك_يكسبونينت": "sqlfmt.operator_precedence.OperatorPrecedence.EXPONENT",
}

IMPORT_MODULES = ['sqlfmt', 'sqlfmt.actions', 'sqlfmt.analyzer', 'sqlfmt.api', 'sqlfmt.cache', 'sqlfmt.cli', 'sqlfmt.comment', 'sqlfmt.config', 'sqlfmt.dialect', 'sqlfmt.exception', 'sqlfmt.jinjafmt', 'sqlfmt.line', 'sqlfmt.merger', 'sqlfmt.mode', 'sqlfmt.node', 'sqlfmt.node_manager', 'sqlfmt.operator_precedence', 'sqlfmt.query', 'sqlfmt.query_formatter', 'sqlfmt.report', 'sqlfmt.rule', 'sqlfmt.rules', 'sqlfmt.rules.clone', 'sqlfmt.rules.common', 'sqlfmt.rules.core', 'sqlfmt.rules.function', 'sqlfmt.rules.jinja', 'sqlfmt.rules.pragma', 'sqlfmt.rules.unsupported', 'sqlfmt.rules.warehouse', 'sqlfmt.segment', 'sqlfmt.splitter', 'sqlfmt.tokens']
IMPORT_CHECK = r"(?<![\w.])(?:sqlfmt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHANDY_SQLFMT_HELP = [
    "# shandy_sqlfmt - مكتبة sqlfmt للغة APL",
]

_SHANDY_SQLFMT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shandy_sqlfmt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHANDY_SQLFMT_CONSTS:
        return SHANDY_SQLFMT_CONSTS[word]
    if word in SHANDY_SQLFMT_FUNCS:
        return SHANDY_SQLFMT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHANDY_SQLFMT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHANDY_SQLFMT_TOKEN.sub(_shandy_sqlfmt_replace, text)
