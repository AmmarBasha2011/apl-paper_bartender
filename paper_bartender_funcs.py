"""مولّد تلقائياً — مكتبة paper_bartender لـ APL.

مكتبة paper_bartender للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paper_bartender، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAPER_BARTENDER_FUNCS = {
    "بابير_بارتيندير_إعداد_سيتينجس_LLM_بروفيدير": "paper_bartender.config.settings.LLMProvider",
    "بابير_بارتيندير_إعداد_سيتينجس_سيتينجس": "paper_bartender.config.settings.Settings",
    "بابير_بارتيندير_إعداد_سيتينجس_سيتينجس_جلب_بروفيدير": "paper_bartender.config.settings.Settings.get_provider",
    "بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور": "paper_bartender.storage.json_store.JsonStore",
    "بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_امسح": "paper_bartender.storage.json_store.JsonStore.clear",
    "بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_باكوب": "paper_bartender.storage.json_store.JsonStore.backup",
    "بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_حمّل": "paper_bartender.storage.json_store.JsonStore.load",
    "بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_ريستور_باكوب": "paper_bartender.storage.json_store.JsonStore.restore_backup",
    "بابير_بارتيندير_ستوراج_جسون_ستور_جسون_ستور_ساف": "paper_bartender.storage.json_store.JsonStore.save",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك": "paper_bartender.services.paper_service.PaperService",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_إنشاء": "paper_bartender.services.paper_service.PaperService.create",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_احذف": "paper_bartender.services.paper_service.PaperService.delete",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_ارتشيف": "paper_bartender.services.paper_service.PaperService.archive",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_جلب_حسب_اسم": "paper_bartender.services.paper_service.PaperService.get_by_name",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_جلب_حسب_يد": "paper_bartender.services.paper_service.PaperService.get_by_id",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_حدّث": "paper_bartender.services.paper_service.PaperService.update",
    "بابير_بارتيندير_سيرفيسيس_بابير_سيرفيك_بابير_سيرفيك_قائمة_كل": "paper_bartender.services.paper_service.PaperService.list_all",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك": "paper_bartender.services.task_service.TaskService",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_إنشاء": "paper_bartender.services.task_service.TaskService.create",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_إنشاء_بولك": "paper_bartender.services.task_service.TaskService.create_bulk",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_احذف_حسب_ميليستون": "paper_bartender.services.task_service.TaskService.delete_by_milestone",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_بابير_اسم_طبّق": "paper_bartender.services.task_service.TaskService.get_paper_name_map",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_بيندينج": "paper_bartender.services.task_service.TaskService.get_pending",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_تودي": "paper_bartender.services.task_service.TaskService.get_today",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_بابير": "paper_bartender.services.task_service.TaskService.get_by_paper",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_تاريخ": "paper_bartender.services.task_service.TaskService.get_by_date",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_ميليستون": "paper_bartender.services.task_service.TaskService.get_by_milestone",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_حسب_يد": "paper_bartender.services.task_service.TaskService.get_by_id",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_جلب_وفيردوي": "paper_bartender.services.task_service.TaskService.get_overdue",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_حدّث": "paper_bartender.services.task_service.TaskService.update",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_سكيب": "paper_bartender.services.task_service.TaskService.skip",
    "بابير_بارتيندير_سيرفيسيس_تاسك_سيرفيك_تاسك_سيرفيك_كومبليت": "paper_bartender.services.task_service.TaskService.complete",
    "بابير_بارتيندير_سيرفيسيس_ديكومبوسيتيون_ديكومبوسيتيون_سيرفيك": "paper_bartender.services.decomposition.DecompositionService",
    "بابير_بارتيندير_سيرفيسيس_ديكومبوسيتيون_ديكومبوسيتيون_سيرفيك_ديكومبوس_بابير": "paper_bartender.services.decomposition.DecompositionService.decompose_paper",
    "بابير_بارتيندير_سيرفيسيس_ديكومبوسيتيون_ديكومبوسيتيون_سيرفيك_ديكومبوس_ميليستون": "paper_bartender.services.decomposition.DecompositionService.decompose_milestone",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك": "paper_bartender.services.milestone_service.MilestoneService",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_إنشاء": "paper_bartender.services.milestone_service.MilestoneService.create",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_احذف": "paper_bartender.services.milestone_service.MilestoneService.delete",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_جلب_حسب_يد": "paper_bartender.services.milestone_service.MilestoneService.get_by_id",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_حدّث": "paper_bartender.services.milestone_service.MilestoneService.update",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_قائمة_بيندينج": "paper_bartender.services.milestone_service.MilestoneService.list_pending",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_قائمة_حسب_بابير": "paper_bartender.services.milestone_service.MilestoneService.list_by_paper",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_قائمة_نوت_ديكومبوسيد": "paper_bartender.services.milestone_service.MilestoneService.list_not_decomposed",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_كومبليت": "paper_bartender.services.milestone_service.MilestoneService.complete",
    "بابير_بارتيندير_سيرفيسيس_ميليستون_سيرفيك_ميليستون_سيرفيك_مارك_ديكومبوسيد": "paper_bartender.services.milestone_service.MilestoneService.mark_decomposed",
    "بابير_بارتيندير_سيرفيسيس_نلب_بارسير_NLP_بارسير_سيرفيك": "paper_bartender.services.nlp_parser.NLPParserService",
    "بابير_بارتيندير_سيرفيسيس_نلب_بارسير_NLP_بارسير_سيرفيك_بارس": "paper_bartender.services.nlp_parser.NLPParserService.parse",
    "بابير_بارتيندير_كلي_أضف_أضف_بابير": "paper_bartender.cli.add.add_paper",
    "بابير_بارتيندير_كلي_أضف_أضف_ميليستون": "paper_bartender.cli.add.add_milestone",
    "بابير_بارتيندير_كلي_اب_امسح": "paper_bartender.cli.app.clear",
    "بابير_بارتيندير_كلي_اب_تودي": "paper_bartender.cli.app.today",
    "بابير_بارتيندير_كلي_اب_تيميلين": "paper_bartender.cli.app.timeline",
    "بابير_بارتيندير_كلي_اب_دو_كوماند": "paper_bartender.cli.app.do_command",
    "بابير_بارتيندير_كلي_اب_دون": "paper_bartender.cli.app.done",
    "بابير_بارتيندير_كلي_اب_ديكومبوس": "paper_bartender.cli.app.decompose",
    "بابير_بارتيندير_كلي_اب_ريستور": "paper_bartender.cli.app.restore",
    "بابير_بارتيندير_كلي_اب_سكيب": "paper_bartender.cli.app.skip",
    "بابير_بارتيندير_كلي_اب_شو_تودي": "paper_bartender.cli.app.show_today",
    "بابير_بارتيندير_كلي_اب_شو_كل": "paper_bartender.cli.app.show_all",
    "بابير_بارتيندير_كلي_اب_شو_وبكومينج": "paper_bartender.cli.app.show_upcoming",
    "بابير_بارتيندير_كلي_اب_مين": "paper_bartender.cli.app.main",
    "بابير_بارتيندير_كلي_احذف_احذف_بابير": "paper_bartender.cli.delete.delete_paper",
    "بابير_بارتيندير_كلي_احذف_احذف_ميليستون": "paper_bartender.cli.delete.delete_milestone",
    "بابير_بارتيندير_كلي_قائمة_قائمة_بابيرس": "paper_bartender.cli.list.list_papers",
    "بابير_بارتيندير_كلي_قائمة_قائمة_ميليستونيس": "paper_bartender.cli.list.list_milestones",
    "بابير_بارتيندير_موديلس_بابير_بابير": "paper_bartender.models.paper.Paper",
    "بابير_بارتيندير_موديلس_تاسك_تاسك": "paper_bartender.models.task.Task",
    "بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس": "paper_bartender.models.task.TaskStatus",
    "بابير_بارتيندير_موديلس_ستوراج_ستوراج_بيانات": "paper_bartender.models.storage.StorageData",
    "بابير_بارتيندير_موديلس_ميليستون_ميليستون": "paper_bartender.models.milestone.Milestone",
    "بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس": "paper_bartender.models.milestone.MilestoneStatus",
    "بابير_بارتيندير_وتيلس_بدف_اقرأ_بدف": "paper_bartender.utils.pdf.read_pdf",
    "بابير_بارتيندير_وتيلس_بدف_اناليز_بابير_سيكتيونس": "paper_bartender.utils.pdf.analyze_paper_sections",
    "بابير_بارتيندير_وتيلس_بدف_جلب_بدف_سوماري": "paper_bartender.utils.pdf.get_pdf_summary",
    "بابير_بارتيندير_وتيلس_داتيس_أيام_ونتيل": "paper_bartender.utils.dates.days_until",
    "بابير_بارتيندير_وتيلس_داتيس_بارس_تاريخ": "paper_bartender.utils.dates.parse_date",
    "بابير_بارتيندير_وتيلس_داتيس_فورمات_تاريخ": "paper_bartender.utils.dates.format_date",
    "بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_بابيرس_تابل": "paper_bartender.utils.display.create_papers_table",
    "بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_بروجريس_بار": "paper_bartender.utils.display.create_progress_bar",
    "بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_تاسكس_تابل": "paper_bartender.utils.display.create_tasks_table",
    "بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_ميليستونيس_تابل": "paper_bartender.utils.display.create_milestones_table",
    "بابير_بارتيندير_وتيلس_ديسبلي_إنشاء_يوم_تابل": "paper_bartender.utils.display.create_day_table",
    "بابير_بارتيندير_وتيلس_ديسبلي_برينت_خطأ": "paper_bartender.utils.display.print_error",
    "بابير_بارتيندير_وتيلس_ديسبلي_برينت_سوكسيس": "paper_bartender.utils.display.print_success",
    "بابير_بارتيندير_وتيلس_ديسبلي_برينت_معلومات": "paper_bartender.utils.display.print_info",
    "بابير_بارتيندير_وتيلس_ديسبلي_برينت_وارنينج": "paper_bartender.utils.display.print_warning",
    "بابير_بارتيندير_وتيلس_ديسبلي_جلب_بابير_كولور": "paper_bartender.utils.display.get_paper_color",
    "بابير_بارتيندير_وتيلس_ديسبلي_ستاتوس_ستيل": "paper_bartender.utils.display.status_style",
}

PAPER_BARTENDER_CONSTS = {
    "بابير_بارتيندير_إعداد_سيتينجس_LLM_بروفيدير_انثروبيك": "paper_bartender.config.settings.LLMProvider.ANTHROPIC",
    "بابير_بارتيندير_إعداد_سيتينجس_LLM_بروفيدير_وبيني": "paper_bartender.config.settings.LLMProvider.OPENAI",
    "بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_IN_بروجريس": "paper_bartender.models.task.TaskStatus.IN_PROGRESS",
    "بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_بيندينج": "paper_bartender.models.task.TaskStatus.PENDING",
    "بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_سكيبيد": "paper_bartender.models.task.TaskStatus.SKIPPED",
    "بابير_بارتيندير_موديلس_تاسك_تاسك_ستاتوس_كومبليتيد": "paper_bartender.models.task.TaskStatus.COMPLETED",
    "بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس_IN_بروجريس": "paper_bartender.models.milestone.MilestoneStatus.IN_PROGRESS",
    "بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس_بيندينج": "paper_bartender.models.milestone.MilestoneStatus.PENDING",
    "بابير_بارتيندير_موديلس_ميليستون_ميليستون_ستاتوس_كومبليتيد": "paper_bartender.models.milestone.MilestoneStatus.COMPLETED",
}

IMPORT_MODULES = ['paper_bartender', 'paper_bartender.cli.add', 'paper_bartender.cli.app', 'paper_bartender.cli.delete', 'paper_bartender.cli.list', 'paper_bartender.config.settings', 'paper_bartender.models.milestone', 'paper_bartender.models.paper', 'paper_bartender.models.storage', 'paper_bartender.models.task', 'paper_bartender.services.decomposition', 'paper_bartender.services.milestone_service', 'paper_bartender.services.nlp_parser', 'paper_bartender.services.paper_service', 'paper_bartender.services.task_service', 'paper_bartender.storage.json_store', 'paper_bartender.utils.dates', 'paper_bartender.utils.display', 'paper_bartender.utils.pdf']
IMPORT_CHECK = r"(?<![\w.])(?:paper_bartender)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAPER_BARTENDER_HELP = [
    "# paper_bartender - مكتبة paper_bartender للغة APL",
]

_PAPER_BARTENDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paper_bartender_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAPER_BARTENDER_CONSTS:
        return PAPER_BARTENDER_CONSTS[word]
    if word in PAPER_BARTENDER_FUNCS:
        return PAPER_BARTENDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAPER_BARTENDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAPER_BARTENDER_TOKEN.sub(_paper_bartender_replace, text)
