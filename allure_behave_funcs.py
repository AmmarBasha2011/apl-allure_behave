"""مولّد تلقائياً — مكتبة allure_behave لـ APL.

مكتبة allure_behave للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية allure_behave، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALLURE_BEHAVE_FUNCS = {
    "الور_بيهاف_فورماتير_الور_فورماتير": "allure_behave.formatter.AllureFormatter",
    "الور_بيهاف_فورماتير_الور_فورماتير_أغلق": "allure_behave.formatter.AllureFormatter.close",
    "الور_بيهاف_فورماتير_الور_فورماتير_أغلق_تدفق": "allure_behave.formatter.AllureFormatter.close_stream",
    "الور_بيهاف_فورماتير_الور_فورماتير_ستيب": "allure_behave.formatter.AllureFormatter.step",
    "الور_بيهاف_فورماتير_الور_فورماتير_طابق": "allure_behave.formatter.AllureFormatter.match",
    "الور_بيهاف_فورماتير_الور_فورماتير_فيتور": "allure_behave.formatter.AllureFormatter.feature",
    "الور_بيهاف_فورماتير_الور_فورماتير_نتيجة": "allure_behave.formatter.AllureFormatter.result",
    "الور_بيهاف_فورماتير_الور_فورماتير_وري": "allure_behave.formatter.AllureFormatter.uri",
    "الور_بيهاف_فورماتير_الور_فورماتير_يوف": "allure_behave.formatter.AllureFormatter.eof",
    "الور_بيهاف_ليستينير_الور_ليستينير": "allure_behave.listener.AllureListener",
    "الور_بيهاف_ليستينير_الور_ليستينير_أضف_ديسكريبتيون": "allure_behave.listener.AllureListener.add_description",
    "الور_بيهاف_ليستينير_الور_ليستينير_أضف_ديسكريبتيون_هتمل": "allure_behave.listener.AllureListener.add_description_html",
    "الور_بيهاف_ليستينير_الور_ليستينير_أضف_لينك": "allure_behave.listener.AllureListener.add_link",
    "الور_بيهاف_ليستينير_الور_ليستينير_إيقاف_بيهاف_ستيب": "allure_behave.listener.AllureListener.stop_behave_step",
    "الور_بيهاف_ليستينير_الور_ليستينير_إيقاف_تيست": "allure_behave.listener.AllureListener.stop_test",
    "الور_بيهاف_ليستينير_الور_ليستينير_إيقاف_ستيب": "allure_behave.listener.AllureListener.stop_step",
    "الور_بيهاف_ليستينير_الور_ليستينير_إيقاف_سيسيون": "allure_behave.listener.AllureListener.stop_session",
    "الور_بيهاف_ليستينير_الور_ليستينير_إيقاف_سيناريو": "allure_behave.listener.AllureListener.stop_scenario",
    "الور_بيهاف_ليستينير_الور_ليستينير_إيقاف_فيتور": "allure_behave.listener.AllureListener.stop_feature",
    "الور_بيهاف_ليستينير_الور_ليستينير_إيقاف_فيكستور": "allure_behave.listener.AllureListener.stop_fixture",
    "الور_بيهاف_ليستينير_الور_ليستينير_اتاتش_بيانات": "allure_behave.listener.AllureListener.attach_data",
    "الور_بيهاف_ليستينير_الور_ليستينير_اتاتش_ملف": "allure_behave.listener.AllureListener.attach_file",
    "الور_بيهاف_ليستينير_الور_ليستينير_بدء_بيهاف_ستيب": "allure_behave.listener.AllureListener.start_behave_step",
    "الور_بيهاف_ليستينير_الور_ليستينير_بدء_تيست": "allure_behave.listener.AllureListener.start_test",
    "الور_بيهاف_ليستينير_الور_ليستينير_بدء_ستيب": "allure_behave.listener.AllureListener.start_step",
    "الور_بيهاف_ليستينير_الور_ليستينير_بدء_سيناريو": "allure_behave.listener.AllureListener.start_scenario",
    "الور_بيهاف_ليستينير_الور_ليستينير_بدء_فيكستور": "allure_behave.listener.AllureListener.start_fixture",
    "الور_بيهاف_ليستينير_الور_ليستينير_بدء_ملف": "allure_behave.listener.AllureListener.start_file",
    "الور_بيهاف_ليستينير_الور_ليستينير_جلوبال_اتاتش_بيانات": "allure_behave.listener.AllureListener.global_attach_data",
    "الور_بيهاف_ليستينير_الور_ليستينير_جلوبال_اتاتش_ملف": "allure_behave.listener.AllureListener.global_attach_file",
    "الور_بيهاف_ليستينير_الور_ليستينير_جلوبال_خطأ": "allure_behave.listener.AllureListener.global_error",
    "الور_بيهاف_ليستينير_الور_ليستينير_ستشيدول_ستيب": "allure_behave.listener.AllureListener.schedule_step",
    "الور_بيهاف_ليستينير_الور_ليستينير_طابق_ستيب": "allure_behave.listener.AllureListener.match_step",
    "الور_بيهاف_ليستينير_الور_ليستينير_فلوش_ستيبس": "allure_behave.listener.AllureListener.flush_steps",
    "الور_بيهاف_ليستينير_جمّع_كونتيكست": "allure_behave.listener.GroupContext",
    "الور_بيهاف_ليستينير_جمّع_كونتيكست_ألحق_تيست": "allure_behave.listener.GroupContext.append_test",
    "الور_بيهاف_ليستينير_جمّع_كونتيكست_كورينت_جمّع": "allure_behave.listener.GroupContext.current_group",
    "الور_بيهاف_ليستينير_جمّع_كونتيكست_يكسيت": "allure_behave.listener.GroupContext.exit",
    "الور_بيهاف_ليستينير_جمّع_كونتيكست_ينتير": "allure_behave.listener.GroupContext.enter",
    "الور_بيهاف_هوكس_الور_ريبورت": "allure_behave.hooks.allure_report",
    "الور_بيهاف_هوكس_الور_هوكس": "allure_behave.hooks.AllureHooks",
    "الور_بيهاف_هوكس_الور_هوكس_بعد_ستيب": "allure_behave.hooks.AllureHooks.after_step",
    "الور_بيهاف_هوكس_الور_هوكس_بعد_سيناريو": "allure_behave.hooks.AllureHooks.after_scenario",
    "الور_بيهاف_هوكس_الور_هوكس_بعد_فيتور": "allure_behave.hooks.AllureHooks.after_feature",
    "الور_بيهاف_هوكس_الور_هوكس_بعد_كل": "allure_behave.hooks.AllureHooks.after_all",
    "الور_بيهاف_هوكس_الور_هوكس_قبل_ستيب": "allure_behave.hooks.AllureHooks.before_step",
    "الور_بيهاف_هوكس_الور_هوكس_قبل_سيناريو": "allure_behave.hooks.AllureHooks.before_scenario",
    "الور_بيهاف_هوكس_الور_هوكس_قبل_فيتور": "allure_behave.hooks.AllureHooks.before_feature",
    "الور_بيهاف_هوكس_غلاف": "allure_behave.hooks.wrapper",
    "الور_بيهاف_وتيلس_جلب_تيتل_مسار": "allure_behave.utils.get_title_path",
    "الور_بيهاف_وتيلس_جلب_ستاتوس": "allure_behave.utils.get_status",
    "الور_بيهاف_وتيلس_جلب_ستاتوس_ديتيلس": "allure_behave.utils.get_status_details",
    "الور_بيهاف_وتيلس_جلب_فولنام": "allure_behave.utils.get_fullname",
    "الور_بيهاف_وتيلس_جلب_هوك_اسم": "allure_behave.utils.get_hook_name",
    "الور_بيهاف_وتيلس_ستيب_تابل": "allure_behave.utils.step_table",
    "الور_بيهاف_وتيلس_ستيب_ستاتوس": "allure_behave.utils.step_status",
    "الور_بيهاف_وتيلس_ستيب_ستاتوس_ديتيلس": "allure_behave.utils.step_status_details",
    "الور_بيهاف_وتيلس_سيناريو_اسم": "allure_behave.utils.scenario_name",
    "الور_بيهاف_وتيلس_سيناريو_باراميتيرس": "allure_behave.utils.scenario_parameters",
    "الور_بيهاف_وتيلس_سيناريو_ستاتوس": "allure_behave.utils.scenario_status",
    "الور_بيهاف_وتيلس_سيناريو_ستاتوس_ديتيلس": "allure_behave.utils.scenario_status_details",
    "الور_بيهاف_وتيلس_سيناريو_لابيلس": "allure_behave.utils.scenario_labels",
    "الور_بيهاف_وتيلس_سيناريو_لينكس": "allure_behave.utils.scenario_links",
    "الور_بيهاف_وتيلس_سيناريو_هيستوري_يد": "allure_behave.utils.scenario_history_id",
    "الور_بيهاف_وتيلس_هل_بلانيد_سيناريو": "allure_behave.utils.is_planned_scenario",
}

ALLURE_BEHAVE_CONSTS = {
    "الور_بيهاف_ليستينير_TEST_PLAN_SKIP_ريسون": "allure_behave.listener.TEST_PLAN_SKIP_REASON",
    "الور_بيهاف_وتيلس_TEST_PLAN_SKIP_ريسون": "allure_behave.utils.TEST_PLAN_SKIP_REASON",
}

IMPORT_MODULES = ['allure_behave', 'allure_behave.formatter', 'allure_behave.hooks', 'allure_behave.listener', 'allure_behave.utils']
IMPORT_CHECK = r"(?<![\w.])(?:allure_behave)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALLURE_BEHAVE_HELP = [
    "# allure_behave - مكتبة allure_behave للغة APL",
]

_ALLURE_BEHAVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _allure_behave_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALLURE_BEHAVE_CONSTS:
        return ALLURE_BEHAVE_CONSTS[word]
    if word in ALLURE_BEHAVE_FUNCS:
        return ALLURE_BEHAVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALLURE_BEHAVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALLURE_BEHAVE_TOKEN.sub(_allure_behave_replace, text)
