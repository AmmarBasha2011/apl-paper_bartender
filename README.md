# مكتبة paper_bartender للغة APL

مكتبة paper_bartender للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `paper_bartender`.

## التثبيت

```
عمار مكتبة تحميل paper_bartender
```

أو من داخل مشروعك:

```apl
استورد paper_bartender
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `paper_bartender`، فلازم تكون متسطبة:

```
pip install paper-bartender
```

## الكلمات اللي بتضيفها

**97 عنصراً عربياً** (الدوال: 88، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بابير_بارتيندير_إعداد_سيتينجس_LLM_بروفيدير` | `paper_bartender.config.settings.LLMProvider` | دالة |
| `بابير_بارتيندير_إعداد_سيتينجس_سيتينجس` | `paper_bartender.config.settings.Settings` | دالة |
| `بابير_بارتيندير_إعداد_سيتينجس_سيتينجس_جلب_بروفيدير` | `paper_bartender.config.settings.Settings.get_provider` | دالة |
| `بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور` | `paper_bartender.storage.json_store.JsonStore` | دالة |
| `بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_امسح` | `paper_bartender.storage.json_store.JsonStore.clear` | دالة |
| `بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_باكوب` | `paper_bartender.storage.json_store.JsonStore.backup` | دالة |
| `بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_حمّل` | `paper_bartender.storage.json_store.JsonStore.load` | دالة |
| `بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_ريستور_باكوب` | `paper_bartender.storage.json_store.JsonStore.restore_backup` | دالة |
| `بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_ساف` | `paper_bartender.storage.json_store.JsonStore.save` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك` | `paper_bartender.services.paper_service.PaperService` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_إنشاء` | `paper_bartender.services.paper_service.PaperService.create` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_احذف` | `paper_bartender.services.paper_service.PaperService.delete` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_ارتشيف` | `paper_bartender.services.paper_service.PaperService.archive` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_جلب_حسب_اسم` | `paper_bartender.services.paper_service.PaperService.get_by_name` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_جلب_حسب_يد` | `paper_bartender.services.paper_service.PaperService.get_by_id` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_حدّث` | `paper_bartender.services.paper_service.PaperService.update` | دالة |
| `بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_قائمة_كل` | `paper_bartender.services.paper_service.PaperService.list_all` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك` | `paper_bartender.services.task_service.TaskService` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_إنشاء` | `paper_bartender.services.task_service.TaskService.create` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_إنشاء_بولك` | `paper_bartender.services.task_service.TaskService.create_bulk` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_احذف_حسب_ميليستون` | `paper_bartender.services.task_service.TaskService.delete_by_milestone` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_بابير_اسم_طبّق` | `paper_bartender.services.task_service.TaskService.get_paper_name_map` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_بيندينج` | `paper_bartender.services.task_service.TaskService.get_pending` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_تودي` | `paper_bartender.services.task_service.TaskService.get_today` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_بابير` | `paper_bartender.services.task_service.TaskService.get_by_paper` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_تاريخ` | `paper_bartender.services.task_service.TaskService.get_by_date` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_ميليستون` | `paper_bartender.services.task_service.TaskService.get_by_milestone` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_يد` | `paper_bartender.services.task_service.TaskService.get_by_id` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_وفيردوي` | `paper_bartender.services.task_service.TaskService.get_overdue` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_حدّث` | `paper_bartender.services.task_service.TaskService.update` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_سكيب` | `paper_bartender.services.task_service.TaskService.skip` | دالة |
| `بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_كومبليت` | `paper_bartender.services.task_service.TaskService.complete` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ديكومبوسيتيون_ديكومبوسيتيون_سيرفيك` | `paper_bartender.services.decomposition.DecompositionService` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ديكومبوسيتيون_ديكومبوسيتيون_سيرفيك_ديكومبوس_بابير` | `paper_bartender.services.decomposition.DecompositionService.decompose_paper` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ديكومبوسيتيون_ديكومبوسيتيون_سيرفيك_ديكومبوس_ميليستون` | `paper_bartender.services.decomposition.DecompositionService.decompose_milestone` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك` | `paper_bartender.services.milestone_service.MilestoneService` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_إنشاء` | `paper_bartender.services.milestone_service.MilestoneService.create` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_احذف` | `paper_bartender.services.milestone_service.MilestoneService.delete` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_جلب_حسب_يد` | `paper_bartender.services.milestone_service.MilestoneService.get_by_id` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_حدّث` | `paper_bartender.services.milestone_service.MilestoneService.update` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_قائمة_بيندينج` | `paper_bartender.services.milestone_service.MilestoneService.list_pending` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_قائمة_حسب_بابير` | `paper_bartender.services.milestone_service.MilestoneService.list_by_paper` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_قائمة_نوت_ديكومبوسيد` | `paper_bartender.services.milestone_service.MilestoneService.list_not_decomposed` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_كومبليت` | `paper_bartender.services.milestone_service.MilestoneService.complete` | دالة |
| `بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_مارك_ديكومبوسيد` | `paper_bartender.services.milestone_service.MilestoneService.mark_decomposed` | دالة |
| `بابير_بارتيندير_سيرفيسيس_نلب_بارسير_NLP_بارسير_سيرفيك` | `paper_bartender.services.nlp_parser.NLPParserService` | دالة |
| `بابير_بارتيندير_سيرفيسيس_نلب_بارسير_NLP_بارسير_سيرفيك_بارس` | `paper_bartender.services.nlp_parser.NLPParserService.parse` | دالة |
| `بابير_بارتيندير_كلي_أضف_أضف_بابير` | `paper_bartender.cli.add.add_paper` | دالة |
| `بابير_بارتيندير_كلي_أضف_أضف_ميليستون` | `paper_bartender.cli.add.add_milestone` | دالة |
| `بابير_بارتيندير_كلي_اب_امسح` | `paper_bartender.cli.app.clear` | دالة |
| `بابير_بارتيندير_كلي_اب_تودي` | `paper_bartender.cli.app.today` | دالة |
| `بابير_بارتيندير_كلي_اب_تيميلين` | `paper_bartender.cli.app.timeline` | دالة |
| `بابير_بارتيندير_كلي_اب_دو_كوماند` | `paper_bartender.cli.app.do_command` | دالة |
| `بابير_بارتيندير_كلي_اب_دون` | `paper_bartender.cli.app.done` | دالة |
| `بابير_بارتيندير_كلي_اب_ديكومبوس` | `paper_bartender.cli.app.decompose` | دالة |
| `بابير_بارتيندير_كلي_اب_ريستور` | `paper_bartender.cli.app.restore` | دالة |
| `بابير_بارتيندير_كلي_اب_سكيب` | `paper_bartender.cli.app.skip` | دالة |
| `بابير_بارتيندير_كلي_اب_شو_تودي` | `paper_bartender.cli.app.show_today` | دالة |
| `بابير_بارتيندير_كلي_اب_شو_كل` | `paper_bartender.cli.app.show_all` | دالة |
| `بابير_بارتيندير_كلي_اب_شو_وبكومينج` | `paper_bartender.cli.app.show_upcoming` | دالة |
| `بابير_بارتيندير_كلي_اب_مين` | `paper_bartender.cli.app.main` | دالة |
| `بابير_بارتيندير_كلي_احذف_احذف_بابير` | `paper_bartender.cli.delete.delete_paper` | دالة |
| `بابير_بارتيندير_كلي_احذف_احذف_ميليستون` | `paper_bartender.cli.delete.delete_milestone` | دالة |
| `بابير_بارتيندير_كلي_قائمة_قائمة_بابيرس` | `paper_bartender.cli.list.list_papers` | دالة |
| `بابير_بارتيندير_كلي_قائمة_قائمة_ميليستونيس` | `paper_bartender.cli.list.list_milestones` | دالة |
| `بابير_بارتيندير_موديلس_بابير_بابير` | `paper_bartender.models.paper.Paper` | دالة |
| `بابير_بارتيندير_موديلس_تاسك_تاسك` | `paper_bartender.models.task.Task` | دالة |
| `بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس` | `paper_bartender.models.task.TaskStatus` | دالة |
| `بابير_بارتيندير_موديلس_ستوراج_ستوراج_بيانات` | `paper_bartender.models.storage.StorageData` | دالة |
| `بابير_بارتيندير_موديلس_ميليستون_ميليستون` | `paper_bartender.models.milestone.Milestone` | دالة |
| `بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس` | `paper_bartender.models.milestone.MilestoneStatus` | دالة |
| `بابير_بارتيندير_وتيلس_بدف_اقرأ_بدف` | `paper_bartender.utils.pdf.read_pdf` | دالة |
| `بابير_بارتيندير_وتيلس_بدف_اناليز_بابير_سيكتيونس` | `paper_bartender.utils.pdf.analyze_paper_sections` | دالة |
| `بابير_بارتيندير_وتيلس_بدف_جلب_بدف_سوماري` | `paper_bartender.utils.pdf.get_pdf_summary` | دالة |
| `بابير_بارتيندير_وتيلس_داتيس_أيام_ونتيل` | `paper_bartender.utils.dates.days_until` | دالة |
| `بابير_بارتيندير_وتيلس_داتيس_بارس_تاريخ` | `paper_bartender.utils.dates.parse_date` | دالة |
| `بابير_بارتيندير_وتيلس_داتيس_فورمات_تاريخ` | `paper_bartender.utils.dates.format_date` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_بابيرس_تابل` | `paper_bartender.utils.display.create_papers_table` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_بروجريس_بار` | `paper_bartender.utils.display.create_progress_bar` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_تاسكس_تابل` | `paper_bartender.utils.display.create_tasks_table` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_ميليستونيس_تابل` | `paper_bartender.utils.display.create_milestones_table` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_يوم_تابل` | `paper_bartender.utils.display.create_day_table` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_برينت_خطأ` | `paper_bartender.utils.display.print_error` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_برينت_سوكسيس` | `paper_bartender.utils.display.print_success` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_برينت_معلومات` | `paper_bartender.utils.display.print_info` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_برينت_وارنينج` | `paper_bartender.utils.display.print_warning` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_جلب_بابير_كولور` | `paper_bartender.utils.display.get_paper_color` | دالة |
| `بابير_بارتيندير_وتيلس_ديسبلي_ستاتوس_ستيل` | `paper_bartender.utils.display.status_style` | دالة |
| `بابير_بارتيندير_إعداد_سيتينجس_LLM_بروفيدير_انثروبيك` | `paper_bartender.config.settings.LLMProvider.ANTHROPIC` | ثابت |
| `بابير_بارتيندير_إعداد_سيتينجس_LLM_بروفيدير_وبيني` | `paper_bartender.config.settings.LLMProvider.OPENAI` | ثابت |
| `بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_IN_بروجريس` | `paper_bartender.models.task.TaskStatus.IN_PROGRESS` | ثابت |
| `بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_بيندينج` | `paper_bartender.models.task.TaskStatus.PENDING` | ثابت |
| `بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_سكيبيد` | `paper_bartender.models.task.TaskStatus.SKIPPED` | ثابت |
| `بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_كومبليتيد` | `paper_bartender.models.task.TaskStatus.COMPLETED` | ثابت |
| `بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس_IN_بروجريس` | `paper_bartender.models.milestone.MilestoneStatus.IN_PROGRESS` | ثابت |
| `بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس_بيندينج` | `paper_bartender.models.milestone.MilestoneStatus.PENDING` | ثابت |
| `بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس_كومبليتيد` | `paper_bartender.models.milestone.MilestoneStatus.COMPLETED` | ثابت |
