Last updated: 2026-12-08

# مكتبة jinpress للغة APL

مكتبة jinpress للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jinpress`.

## التثبيت

```
عمار مكتبة تحميل jinpress
```

أو من داخل مشروعك:

```apl
استورد jinpress
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jinpress`، فلازم تكون متسطبة:

```
pip install jinpress
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 49، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جينبريس_إعداد_إعداد` | `jinpress.config.Config` | دالة |
| `جينبريس_إعداد_إعداد_إلى_قاموس` | `jinpress.config.Config.to_dict` | دالة |
| `جينبريس_إعداد_إعداد_جلب` | `jinpress.config.Config.get` | دالة |
| `جينبريس_إعداد_إعداد_خطأ` | `jinpress.config.ConfigError` | دالة |
| `جينبريس_بويلدير_بويلد_خطأ` | `jinpress.builder.BuildError` | دالة |
| `جينبريس_بويلدير_بويلدير` | `jinpress.builder.Builder` | دالة |
| `جينبريس_بويلدير_بويلدير_بويلد` | `jinpress.builder.Builder.build` | دالة |
| `جينبريس_بويلدير_بويلدير_جلب_بويلد_معلومات` | `jinpress.builder.Builder.get_build_info` | دالة |
| `جينبريس_تسجيل_إعداد_جلب_لوجير` | `jinpress.logging_config.get_logger` | دالة |
| `جينبريس_تسجيل_إعداد_ديسابل_ديبوج_تسجيل` | `jinpress.logging_config.disable_debug_logging` | دالة |
| `جينبريس_تسجيل_إعداد_سيتوب_تسجيل` | `jinpress.logging_config.setup_logging` | دالة |
| `جينبريس_تسجيل_إعداد_ضبط_سجل_ليفيل` | `jinpress.logging_config.set_log_level` | دالة |
| `جينبريس_تسجيل_إعداد_ينابل_ديبوج_تسجيل` | `jinpress.logging_config.enable_debug_logging` | دالة |
| `جينبريس_ثيم_ينجين_ثيم_خطأ` | `jinpress.theme.engine.ThemeError` | دالة |
| `جينبريس_ثيم_ينجين_ثيم_ينجين` | `jinpress.theme.engine.ThemeEngine` | دالة |
| `جينبريس_ثيم_ينجين_ثيم_ينجين_انسخ_ستاتيك_فيليس` | `jinpress.theme.engine.ThemeEngine.copy_static_files` | دالة |
| `جينبريس_ثيم_ينجين_ثيم_ينجين_جلب_تيمبلات_كونتيكست` | `jinpress.theme.engine.ThemeEngine.get_template_context` | دالة |
| `جينبريس_ثيم_ينجين_ثيم_ينجين_جلب_ستاتيك_فيليس` | `jinpress.theme.engine.ThemeEngine.get_static_files` | دالة |
| `جينبريس_ثيم_ينجين_ثيم_ينجين_ريندير_باج` | `jinpress.theme.engine.ThemeEngine.render_page` | دالة |
| `جينبريس_ثيم_ينجين_ثيم_ينجين_يملك_تيمبلات` | `jinpress.theme.engine.ThemeEngine.has_template` | دالة |
| `جينبريس_رينديرير_جين_بريس_رينديرير` | `jinpress.renderer.JinPressRenderer` | دالة |
| `جينبريس_رينديرير_جين_بريس_رينديرير_فينك` | `jinpress.renderer.JinPressRenderer.fence` | دالة |
| `جينبريس_رينديرير_رينديرير` | `jinpress.renderer.Renderer` | دالة |
| `جينبريس_رينديرير_رينديرير_بروسيس_ملف` | `jinpress.renderer.Renderer.process_file` | دالة |
| `جينبريس_رينديرير_رينديرير_جلب_باج_بيانات` | `jinpress.renderer.Renderer.get_page_data` | دالة |
| `جينبريس_رينديرير_رينديرير_خطأ` | `jinpress.renderer.RendererError` | دالة |
| `جينبريس_رينديرير_رينديرير_ريندير_ماركدون` | `jinpress.renderer.Renderer.render_markdown` | دالة |
| `جينبريس_رينديرير_رينديرير_يكستراكت_فرونت_ماتير` | `jinpress.renderer.Renderer.extract_front_matter` | دالة |
| `جينبريس_سكافولد_سكافولد` | `jinpress.scaffold.Scaffold` | دالة |
| `جينبريس_سكافولد_سكافولد_إنشاء_بروجيكت` | `jinpress.scaffold.Scaffold.create_project` | دالة |
| `جينبريس_سكافولد_سكافولد_تيمبلاتيس` | `jinpress.scaffold.ScaffoldTemplates` | دالة |
| `جينبريس_سكافولد_سكافولد_تيمبلاتيس_جلب_إعداد_تيمبلات` | `jinpress.scaffold.ScaffoldTemplates.get_config_template` | دالة |
| `جينبريس_سكافولد_سكافولد_تيمبلاتيس_جلب_جيتيجنور_تيمبلات` | `jinpress.scaffold.ScaffoldTemplates.get_gitignore_template` | دالة |
| `جينبريس_سكافولد_سكافولد_تيمبلاتيس_جلب_كونتينت_تيمبلاتيس` | `jinpress.scaffold.ScaffoldTemplates.get_content_templates` | دالة |
| `جينبريس_سكافولد_سكافولد_خطأ` | `jinpress.scaffold.ScaffoldError` | دالة |
| `جينبريس_سيرتش_سيرتش_ينديكسير` | `jinpress.search.SearchIndexer` | دالة |
| `جينبريس_سيرتش_سيرتش_ينديكسير_أضف_دوكومينت` | `jinpress.search.SearchIndexer.add_document` | دالة |
| `جينبريس_سيرتش_سيرتش_ينديكسير_امسح` | `jinpress.search.SearchIndexer.clear` | دالة |
| `جينبريس_سيرتش_سيرتش_ينديكسير_جلب_دوكومينت_عدد` | `jinpress.search.SearchIndexer.get_document_count` | دالة |
| `جينبريس_سيرتش_سيرتش_ينديكسير_جينيرات_فهرس` | `jinpress.search.SearchIndexer.generate_index` | دالة |
| `جينبريس_سيرفير_ديف_سيرفير` | `jinpress.server.DevServer` | دالة |
| `جينبريس_سيرفير_ديف_سيرفير_إيقاف` | `jinpress.server.DevServer.stop` | دالة |
| `جينبريس_سيرفير_ديف_سيرفير_بدء` | `jinpress.server.DevServer.start` | دالة |
| `جينبريس_سيرفير_سيرف_سيت` | `jinpress.server.serve_site` | دالة |
| `جينبريس_سيرفير_ليف_ريلود_هاندلير` | `jinpress.server.LiveReloadHandler` | دالة |
| `جينبريس_سيرفير_ليف_ريلود_هاندلير_عند_ديليتيد` | `jinpress.server.LiveReloadHandler.on_deleted` | دالة |
| `جينبريس_سيرفير_ليف_ريلود_هاندلير_عند_كريتيد` | `jinpress.server.LiveReloadHandler.on_created` | دالة |
| `جينبريس_سيرفير_ليف_ريلود_هاندلير_عند_موديفيد` | `jinpress.server.LiveReloadHandler.on_modified` | دالة |
| `جينبريس_كلي_مين` | `jinpress.cli.main` | دالة |
