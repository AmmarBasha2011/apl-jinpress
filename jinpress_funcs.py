"""مولّد تلقائياً — مكتبة jinpress لـ APL.

مكتبة jinpress للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jinpress، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JINPRESS_FUNCS = {
    "جينبريس_إعداد_إعداد": "jinpress.config.Config",
    "جينبريس_إعداد_إعداد_إلى_قاموس": "jinpress.config.Config.to_dict",
    "جينبريس_إعداد_إعداد_جلب": "jinpress.config.Config.get",
    "جينبريس_إعداد_إعداد_خطأ": "jinpress.config.ConfigError",
    "جينبريس_بويلدير_بويلد_خطأ": "jinpress.builder.BuildError",
    "جينبريس_بويلدير_بويلدير": "jinpress.builder.Builder",
    "جينبريس_بويلدير_بويلدير_بويلد": "jinpress.builder.Builder.build",
    "جينبريس_بويلدير_بويلدير_جلب_بويلد_معلومات": "jinpress.builder.Builder.get_build_info",
    "جينبريس_تسجيل_إعداد_جلب_لوجير": "jinpress.logging_config.get_logger",
    "جينبريس_تسجيل_إعداد_ديسابل_ديبوج_تسجيل": "jinpress.logging_config.disable_debug_logging",
    "جينبريس_تسجيل_إعداد_سيتوب_تسجيل": "jinpress.logging_config.setup_logging",
    "جينبريس_تسجيل_إعداد_ضبط_سجل_ليفيل": "jinpress.logging_config.set_log_level",
    "جينبريس_تسجيل_إعداد_ينابل_ديبوج_تسجيل": "jinpress.logging_config.enable_debug_logging",
    "جينبريس_ثيم_ينجين_ثيم_خطأ": "jinpress.theme.engine.ThemeError",
    "جينبريس_ثيم_ينجين_ثيم_ينجين": "jinpress.theme.engine.ThemeEngine",
    "جينبريس_ثيم_ينجين_ثيم_ينجين_انسخ_ستاتيك_فيليس": "jinpress.theme.engine.ThemeEngine.copy_static_files",
    "جينبريس_ثيم_ينجين_ثيم_ينجين_جلب_تيمبلات_كونتيكست": "jinpress.theme.engine.ThemeEngine.get_template_context",
    "جينبريس_ثيم_ينجين_ثيم_ينجين_جلب_ستاتيك_فيليس": "jinpress.theme.engine.ThemeEngine.get_static_files",
    "جينبريس_ثيم_ينجين_ثيم_ينجين_ريندير_باج": "jinpress.theme.engine.ThemeEngine.render_page",
    "جينبريس_ثيم_ينجين_ثيم_ينجين_يملك_تيمبلات": "jinpress.theme.engine.ThemeEngine.has_template",
    "جينبريس_رينديرير_جين_بريس_رينديرير": "jinpress.renderer.JinPressRenderer",
    "جينبريس_رينديرير_جين_بريس_رينديرير_فينك": "jinpress.renderer.JinPressRenderer.fence",
    "جينبريس_رينديرير_رينديرير": "jinpress.renderer.Renderer",
    "جينبريس_رينديرير_رينديرير_بروسيس_ملف": "jinpress.renderer.Renderer.process_file",
    "جينبريس_رينديرير_رينديرير_جلب_باج_بيانات": "jinpress.renderer.Renderer.get_page_data",
    "جينبريس_رينديرير_رينديرير_خطأ": "jinpress.renderer.RendererError",
    "جينبريس_رينديرير_رينديرير_ريندير_ماركدون": "jinpress.renderer.Renderer.render_markdown",
    "جينبريس_رينديرير_رينديرير_يكستراكت_فرونت_ماتير": "jinpress.renderer.Renderer.extract_front_matter",
    "جينبريس_سكافولد_سكافولد": "jinpress.scaffold.Scaffold",
    "جينبريس_سكافولد_سكافولد_إنشاء_بروجيكت": "jinpress.scaffold.Scaffold.create_project",
    "جينبريس_سكافولد_سكافولد_تيمبلاتيس": "jinpress.scaffold.ScaffoldTemplates",
    "جينبريس_سكافولد_سكافولد_تيمبلاتيس_جلب_إعداد_تيمبلات": "jinpress.scaffold.ScaffoldTemplates.get_config_template",
    "جينبريس_سكافولد_سكافولد_تيمبلاتيس_جلب_جيتيجنور_تيمبلات": "jinpress.scaffold.ScaffoldTemplates.get_gitignore_template",
    "جينبريس_سكافولد_سكافولد_تيمبلاتيس_جلب_كونتينت_تيمبلاتيس": "jinpress.scaffold.ScaffoldTemplates.get_content_templates",
    "جينبريس_سكافولد_سكافولد_خطأ": "jinpress.scaffold.ScaffoldError",
    "جينبريس_سيرتش_سيرتش_ينديكسير": "jinpress.search.SearchIndexer",
    "جينبريس_سيرتش_سيرتش_ينديكسير_أضف_دوكومينت": "jinpress.search.SearchIndexer.add_document",
    "جينبريس_سيرتش_سيرتش_ينديكسير_امسح": "jinpress.search.SearchIndexer.clear",
    "جينبريس_سيرتش_سيرتش_ينديكسير_جلب_دوكومينت_عدد": "jinpress.search.SearchIndexer.get_document_count",
    "جينبريس_سيرتش_سيرتش_ينديكسير_جينيرات_فهرس": "jinpress.search.SearchIndexer.generate_index",
    "جينبريس_سيرفير_ديف_سيرفير": "jinpress.server.DevServer",
    "جينبريس_سيرفير_ديف_سيرفير_إيقاف": "jinpress.server.DevServer.stop",
    "جينبريس_سيرفير_ديف_سيرفير_بدء": "jinpress.server.DevServer.start",
    "جينبريس_سيرفير_سيرف_سيت": "jinpress.server.serve_site",
    "جينبريس_سيرفير_ليف_ريلود_هاندلير": "jinpress.server.LiveReloadHandler",
    "جينبريس_سيرفير_ليف_ريلود_هاندلير_عند_ديليتيد": "jinpress.server.LiveReloadHandler.on_deleted",
    "جينبريس_سيرفير_ليف_ريلود_هاندلير_عند_كريتيد": "jinpress.server.LiveReloadHandler.on_created",
    "جينبريس_سيرفير_ليف_ريلود_هاندلير_عند_موديفيد": "jinpress.server.LiveReloadHandler.on_modified",
    "جينبريس_كلي_مين": "jinpress.cli.main",
}

JINPRESS_CONSTS = {
}

IMPORT_MODULES = ['jinpress', 'jinpress.builder', 'jinpress.cli', 'jinpress.config', 'jinpress.logging_config', 'jinpress.renderer', 'jinpress.scaffold', 'jinpress.search', 'jinpress.server', 'jinpress.theme.engine']
IMPORT_CHECK = r"(?<![\w.])(?:jinpress)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JINPRESS_HELP = [
    "# jinpress - مكتبة jinpress للغة APL",
]

_JINPRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jinpress_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JINPRESS_CONSTS:
        return JINPRESS_CONSTS[word]
    if word in JINPRESS_FUNCS:
        return JINPRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JINPRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JINPRESS_TOKEN.sub(_jinpress_replace, text)
