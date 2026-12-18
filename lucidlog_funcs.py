"""مولّد تلقائياً — مكتبة lucidlog لـ APL.

مكتبة lucidlog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lucidlog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUCIDLOG_FUNCS = {
    "لوسيد_لوج_إعداد_إعداد": "lucidlog.config.Config",
    "لوسيد_لوج_إعداد_افتراضي_إعداد": "lucidlog.config.default_config",
    "لوسيد_لوج_ابي_استثناء": "lucidlog.api.exception",
    "لوسيد_لوج_ابي_امسح_دياجنوستيك_روليس": "lucidlog.api.clear_diagnostic_rules",
    "لوسيد_لوج_ابي_جلب_ريجيستيريد_روليس": "lucidlog.api.get_registered_rules",
    "لوسيد_لوج_ابي_دياجنوس": "lucidlog.api.diagnose",
    "لوسيد_لوج_ابي_ريجيستير_دياجنوستيك_رول": "lucidlog.api.register_diagnostic_rule",
    "لوسيد_لوج_ابي_ريندير_استثناء": "lucidlog.api.render_exception",
    "لوسيد_لوج_ابي_ريندير_دياجنوستيك": "lucidlog.api.render_diagnostic",
    "لوسيد_لوج_ابي_سجل_استثناء": "lucidlog.api.log_exception",
    "لوسيد_لوج_ابي_ونينستال": "lucidlog.api.uninstall",
    "لوسيد_لوج_ابي_ينستال": "lucidlog.api.install",
    "لوسيد_لوج_دياجنوسيس_بويلد_دياجنوستيك": "lucidlog.diagnosis.build_diagnostic",
    "لوسيد_لوج_دياجنوسيس_سيفيريتي_فور_استثناء": "lucidlog.diagnosis.severity_for_exception",
    "لوسيد_لوج_روليس_افتراضي_دياجنوسيس": "lucidlog.rules.default_diagnosis",
    "لوسيد_لوج_روليس_امسح_روليس": "lucidlog.rules.clear_rules",
    "لوسيد_لوج_روليس_دياجنوس_ويث_روليس": "lucidlog.rules.diagnose_with_rules",
    "لوسيد_لوج_روليس_دياجنوستيك_رول": "lucidlog.rules.DiagnosticRule",
    "لوسيد_لوج_روليس_رول_ليك": "lucidlog.rules.RuleLike",
    "لوسيد_لوج_روليس_رول_ليك_دياجنوس": "lucidlog.rules.RuleLike.diagnose",
    "لوسيد_لوج_روليس_رول_ليك_مطابقات": "lucidlog.rules.RuleLike.matches",
    "لوسيد_لوج_روليس_ريجيستير_رول": "lucidlog.rules.register_rule",
    "لوسيد_لوج_روليس_قائمة_روليس": "lucidlog.rules.list_rules",
    "لوسيد_لوج_ريداكتيون_افتراضي_ريداكتيون_باتيرنس": "lucidlog.redaction.default_redaction_patterns",
    "لوسيد_لوج_ريداكتيون_ريداكت_مسار": "lucidlog.redaction.redact_path",
    "لوسيد_لوج_ريداكتيون_ريداكت_نص": "lucidlog.redaction.redact_text",
    "لوسيد_لوج_ريداكتيون_سانيتيز_نص": "lucidlog.redaction.sanitize_text",
    "لوسيد_لوج_ريسبونسيبيليتي_اسيس_تشانج_ريسك": "lucidlog.responsibility.assess_change_risk",
    "لوسيد_لوج_ريسبونسيبيليتي_اناليز_ريسبونسيبيليتي": "lucidlog.responsibility.analyze_responsibility",
    "لوسيد_لوج_ريسبونسيبيليتي_اناليز_ريسبونسيبيليتيس": "lucidlog.responsibility.analyze_responsibilities",
    "لوسيد_لوج_ريسبونسيبيليتي_تشانج_ريسك": "lucidlog.responsibility.ChangeRisk",
    "لوسيد_لوج_ريسبونسيبيليتي_تشانج_ريسك_إلى_قاموس": "lucidlog.responsibility.ChangeRisk.to_dict",
    "لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريجيستري": "lucidlog.responsibility.DeploymentRegistry",
    "لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريجيستري_أضف": "lucidlog.responsibility.DeploymentRegistry.add",
    "لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريجيستري_طابق": "lucidlog.responsibility.DeploymentRegistry.match",
    "لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريكورد": "lucidlog.responsibility.DeploymentRecord",
    "لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريكورد_إلى_قاموس": "lucidlog.responsibility.DeploymentRecord.to_dict",
    "لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_جراف": "lucidlog.responsibility.responsibility_graph",
    "لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_ريبورت": "lucidlog.responsibility.ResponsibilityReport",
    "لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_ريبورت_إلى_قاموس": "lucidlog.responsibility.ResponsibilityReport.to_dict",
    "لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_سكور": "lucidlog.responsibility.ResponsibilityScore",
    "لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_سكور_إلى_قاموس": "lucidlog.responsibility.ResponsibilityScore.to_dict",
    "لوسيد_لوج_ريسبونسيبيليتي_ريكورد_ينسيدينت": "lucidlog.responsibility.record_incident",
    "لوسيد_لوج_ريسبونسيبيليتي_ريندير_ريسبونسيبيليتي_داشبورد": "lucidlog.responsibility.render_responsibility_dashboard",
    "لوسيد_لوج_ريسبونسيبيليتي_ريندير_ريسبونسيبيليتي_ريبورت": "lucidlog.responsibility.render_responsibility_report",
    "لوسيد_لوج_ريسبونسيبيليتي_ونيرشيب_تيميلين_ينتري": "lucidlog.responsibility.OwnershipTimelineEntry",
    "لوسيد_لوج_ريسبونسيبيليتي_ونيرشيب_تيميلين_ينتري_إلى_قاموس": "lucidlog.responsibility.OwnershipTimelineEntry.to_dict",
    "لوسيد_لوج_ريسبونسيبيليتي_ونيرشيب_هيتماب": "lucidlog.responsibility.ownership_heatmap",
    "لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ريكورد": "lucidlog.responsibility.IncidentRecord",
    "لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ريكورد_إلى_قاموس": "lucidlog.responsibility.IncidentRecord.to_dict",
    "لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ستور": "lucidlog.responsibility.IncidentStore",
    "لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ستور_جد_ريلاتيد": "lucidlog.responsibility.IncidentStore.find_related",
    "لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ستور_ريكورد": "lucidlog.responsibility.IncidentStore.record",
    "لوسيد_لوج_ريندير_ريندير_دياجنوستيك": "lucidlog.render.render_diagnostic",
    "لوسيد_لوج_ساورك_اقرأ_ساورك_كونتيكست": "lucidlog.source.read_source_context",
    "لوسيد_لوج_ساورك_شورتين_مسار": "lucidlog.source.shorten_path",
    "لوسيد_لوج_سيرياليزيرس_دياجنوستيك_إلى_جسون": "lucidlog.serializers.diagnostic_to_json",
    "لوسيد_لوج_سيرياليزيرس_دياجنوستيك_إلى_قاموس": "lucidlog.serializers.diagnostic_to_dict",
    "لوسيد_لوج_كابتور_كابتور_استثناء": "lucidlog.capture.capture_exception",
    "لوسيد_لوج_موديلس_استثناء_كونتيكست": "lucidlog.models.ExceptionContext",
    "لوسيد_لوج_موديلس_جيت_ريسبونسيبيليتي": "lucidlog.models.GitResponsibility",
    "لوسيد_لوج_موديلس_جيت_ريسبونسيبيليتي_إلى_قاموس": "lucidlog.models.GitResponsibility.to_dict",
    "لوسيد_لوج_موديلس_دياجنوستيك": "lucidlog.models.Diagnostic",
    "لوسيد_لوج_موديلس_دياجنوستيك_إلى_جسون": "lucidlog.models.Diagnostic.to_json",
    "لوسيد_لوج_موديلس_دياجنوستيك_إلى_قاموس": "lucidlog.models.Diagnostic.to_dict",
    "لوسيد_لوج_موديلس_دياجنوستيك_كاوس": "lucidlog.models.DiagnosticCause",
    "لوسيد_لوج_موديلس_دياجنوسيس": "lucidlog.models.Diagnosis",
    "لوسيد_لوج_موديلس_ساورك_سطر": "lucidlog.models.SourceLine",
    "لوسيد_لوج_موديلس_فرام_معلومات": "lucidlog.models.FrameInfo",
    "لوسيد_لوج_ونيرشيب_كوديونيرس_فور_ملف": "lucidlog.ownership.codeowners_for_file",
    "لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولفير": "lucidlog.ownership.OwnershipResolver",
    "لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولفير_ريسولف": "lucidlog.ownership.OwnershipResolver.resolve",
    "لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولوتيون": "lucidlog.ownership.OwnershipResolution",
    "لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولوتيون_إلى_قاموس": "lucidlog.ownership.OwnershipResolution.to_dict",
    "لوسيد_لوج_ينتيجراتيونس_اسينسيو_ونينستال_اسينسيو_استثناء_هاندلير": "lucidlog.integrations.asyncio.uninstall_asyncio_exception_handler",
    "لوسيد_لوج_ينتيجراتيونس_اسينسيو_ينستال_اسينسيو_استثناء_هاندلير": "lucidlog.integrations.asyncio.install_asyncio_exception_handler",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_بروفيدير_خطأ": "lucidlog.integrations.providers.ProviderError",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_بول_ريكويست_ميتاداتا": "lucidlog.integrations.providers.PullRequestMetadata",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير": "lucidlog.integrations.providers.GitLabProvider",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير_جلب_بول_ريكويستس_فور_كوميت": "lucidlog.integrations.providers.GitLabProvider.get_pull_requests_for_commit",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير_جلب_كوميت": "lucidlog.integrations.providers.GitLabProvider.get_commit",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير_جلب_يسوي": "lucidlog.integrations.providers.GitLabProvider.get_issue",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير": "lucidlog.integrations.providers.GitHubProvider",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير_جلب_بول_ريكويستس_فور_كوميت": "lucidlog.integrations.providers.GitHubProvider.get_pull_requests_for_commit",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير_جلب_كوميت": "lucidlog.integrations.providers.GitHubProvider.get_commit",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير_جلب_يسوي": "lucidlog.integrations.providers.GitHubProvider.get_issue",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير": "lucidlog.integrations.providers.VcsProvider",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير_جلب_بول_ريكويستس_فور_كوميت": "lucidlog.integrations.providers.VcsProvider.get_pull_requests_for_commit",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير_جلب_كوميت": "lucidlog.integrations.providers.VcsProvider.get_commit",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير_جلب_يسوي": "lucidlog.integrations.providers.VcsProvider.get_issue",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_كوميت_ميتاداتا": "lucidlog.integrations.providers.CommitMetadata",
    "لوسيد_لوج_ينتيجراتيونس_بروفيديرس_يسوي_ميتاداتا": "lucidlog.integrations.providers.IssueMetadata",
    "لوسيد_لوج_ينتيجراتيونس_تسجيل_سجل_استثناء": "lucidlog.integrations.logging.log_exception",
    "لوسيد_لوج_ينتيجراتيونس_تسجيل_سجل_استثناء_ويث_دياجنوستيك": "lucidlog.integrations.logging.log_exception_with_diagnostic",
    "لوسيد_لوج_ينتيجراتيونس_ثريدينج_ونينستال_ثريدينج_هوك": "lucidlog.integrations.threading.uninstall_threading_hook",
    "لوسيد_لوج_ينتيجراتيونس_ثريدينج_ينستال_ثريدينج_هوك": "lucidlog.integrations.threading.install_threading_hook",
    "لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_تيمس_ويبهوك_نوتيفير": "lucidlog.integrations.notifications.TeamsWebhookNotifier",
    "لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_تيمس_ويبهوك_نوتيفير_سيند": "lucidlog.integrations.notifications.TeamsWebhookNotifier.send",
    "لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_سلاك_ويبهوك_نوتيفير": "lucidlog.integrations.notifications.SlackWebhookNotifier",
    "لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_سلاك_ويبهوك_نوتيفير_سيند": "lucidlog.integrations.notifications.SlackWebhookNotifier.send",
    "لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_نوتيفيكاتيون_خطأ": "lucidlog.integrations.notifications.NotificationError",
}

LUCIDLOG_CONSTS = {
}

IMPORT_MODULES = ['lucidlog', 'lucidlog.api', 'lucidlog.capture', 'lucidlog.config', 'lucidlog.diagnosis', 'lucidlog.integrations.asyncio', 'lucidlog.integrations.logging', 'lucidlog.integrations.notifications', 'lucidlog.integrations.providers', 'lucidlog.integrations.threading', 'lucidlog.models', 'lucidlog.ownership', 'lucidlog.redaction', 'lucidlog.render', 'lucidlog.responsibility', 'lucidlog.rules', 'lucidlog.serializers', 'lucidlog.source']
IMPORT_CHECK = r"(?<![\w.])(?:lucidlog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUCIDLOG_HELP = [
    "# lucidlog - مكتبة lucidlog للغة APL",
]

_LUCIDLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lucidlog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUCIDLOG_CONSTS:
        return LUCIDLOG_CONSTS[word]
    if word in LUCIDLOG_FUNCS:
        return LUCIDLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUCIDLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUCIDLOG_TOKEN.sub(_lucidlog_replace, text)
