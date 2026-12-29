Last updated: 2026-12-18

# مكتبة lucidlog للغة APL

مكتبة lucidlog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lucidlog`.

## التثبيت

```
عمار مكتبة تحميل lucidlog
```

أو من داخل مشروعك:

```apl
استورد lucidlog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lucidlog`، فلازم تكون متسطبة:

```
pip install lucidlog
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 101، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوسيد_لوج_إعداد_إعداد` | `lucidlog.config.Config` | دالة |
| `لوسيد_لوج_إعداد_افتراضي_إعداد` | `lucidlog.config.default_config` | دالة |
| `لوسيد_لوج_ابي_استثناء` | `lucidlog.api.exception` | دالة |
| `لوسيد_لوج_ابي_امسح_دياجنوستيك_روليس` | `lucidlog.api.clear_diagnostic_rules` | دالة |
| `لوسيد_لوج_ابي_جلب_ريجيستيريد_روليس` | `lucidlog.api.get_registered_rules` | دالة |
| `لوسيد_لوج_ابي_دياجنوس` | `lucidlog.api.diagnose` | دالة |
| `لوسيد_لوج_ابي_ريجيستير_دياجنوستيك_رول` | `lucidlog.api.register_diagnostic_rule` | دالة |
| `لوسيد_لوج_ابي_ريندير_استثناء` | `lucidlog.api.render_exception` | دالة |
| `لوسيد_لوج_ابي_ريندير_دياجنوستيك` | `lucidlog.api.render_diagnostic` | دالة |
| `لوسيد_لوج_ابي_سجل_استثناء` | `lucidlog.api.log_exception` | دالة |
| `لوسيد_لوج_ابي_ونينستال` | `lucidlog.api.uninstall` | دالة |
| `لوسيد_لوج_ابي_ينستال` | `lucidlog.api.install` | دالة |
| `لوسيد_لوج_دياجنوسيس_بويلد_دياجنوستيك` | `lucidlog.diagnosis.build_diagnostic` | دالة |
| `لوسيد_لوج_دياجنوسيس_سيفيريتي_فور_استثناء` | `lucidlog.diagnosis.severity_for_exception` | دالة |
| `لوسيد_لوج_روليس_افتراضي_دياجنوسيس` | `lucidlog.rules.default_diagnosis` | دالة |
| `لوسيد_لوج_روليس_امسح_روليس` | `lucidlog.rules.clear_rules` | دالة |
| `لوسيد_لوج_روليس_دياجنوس_ويث_روليس` | `lucidlog.rules.diagnose_with_rules` | دالة |
| `لوسيد_لوج_روليس_دياجنوستيك_رول` | `lucidlog.rules.DiagnosticRule` | دالة |
| `لوسيد_لوج_روليس_رول_ليك` | `lucidlog.rules.RuleLike` | دالة |
| `لوسيد_لوج_روليس_رول_ليك_دياجنوس` | `lucidlog.rules.RuleLike.diagnose` | دالة |
| `لوسيد_لوج_روليس_رول_ليك_مطابقات` | `lucidlog.rules.RuleLike.matches` | دالة |
| `لوسيد_لوج_روليس_ريجيستير_رول` | `lucidlog.rules.register_rule` | دالة |
| `لوسيد_لوج_روليس_قائمة_روليس` | `lucidlog.rules.list_rules` | دالة |
| `لوسيد_لوج_ريداكتيون_افتراضي_ريداكتيون_باتيرنس` | `lucidlog.redaction.default_redaction_patterns` | دالة |
| `لوسيد_لوج_ريداكتيون_ريداكت_مسار` | `lucidlog.redaction.redact_path` | دالة |
| `لوسيد_لوج_ريداكتيون_ريداكت_نص` | `lucidlog.redaction.redact_text` | دالة |
| `لوسيد_لوج_ريداكتيون_سانيتيز_نص` | `lucidlog.redaction.sanitize_text` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_اسيس_تشانج_ريسك` | `lucidlog.responsibility.assess_change_risk` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_اناليز_ريسبونسيبيليتي` | `lucidlog.responsibility.analyze_responsibility` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_اناليز_ريسبونسيبيليتيس` | `lucidlog.responsibility.analyze_responsibilities` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_تشانج_ريسك` | `lucidlog.responsibility.ChangeRisk` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_تشانج_ريسك_إلى_قاموس` | `lucidlog.responsibility.ChangeRisk.to_dict` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريجيستري` | `lucidlog.responsibility.DeploymentRegistry` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريجيستري_أضف` | `lucidlog.responsibility.DeploymentRegistry.add` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريجيستري_طابق` | `lucidlog.responsibility.DeploymentRegistry.match` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريكورد` | `lucidlog.responsibility.DeploymentRecord` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ديبلويمينت_ريكورد_إلى_قاموس` | `lucidlog.responsibility.DeploymentRecord.to_dict` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_جراف` | `lucidlog.responsibility.responsibility_graph` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_ريبورت` | `lucidlog.responsibility.ResponsibilityReport` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_ريبورت_إلى_قاموس` | `lucidlog.responsibility.ResponsibilityReport.to_dict` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_سكور` | `lucidlog.responsibility.ResponsibilityScore` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريسبونسيبيليتي_سكور_إلى_قاموس` | `lucidlog.responsibility.ResponsibilityScore.to_dict` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريكورد_ينسيدينت` | `lucidlog.responsibility.record_incident` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريندير_ريسبونسيبيليتي_داشبورد` | `lucidlog.responsibility.render_responsibility_dashboard` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ريندير_ريسبونسيبيليتي_ريبورت` | `lucidlog.responsibility.render_responsibility_report` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ونيرشيب_تيميلين_ينتري` | `lucidlog.responsibility.OwnershipTimelineEntry` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ونيرشيب_تيميلين_ينتري_إلى_قاموس` | `lucidlog.responsibility.OwnershipTimelineEntry.to_dict` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ونيرشيب_هيتماب` | `lucidlog.responsibility.ownership_heatmap` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ريكورد` | `lucidlog.responsibility.IncidentRecord` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ريكورد_إلى_قاموس` | `lucidlog.responsibility.IncidentRecord.to_dict` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ستور` | `lucidlog.responsibility.IncidentStore` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ستور_جد_ريلاتيد` | `lucidlog.responsibility.IncidentStore.find_related` | دالة |
| `لوسيد_لوج_ريسبونسيبيليتي_ينسيدينت_ستور_ريكورد` | `lucidlog.responsibility.IncidentStore.record` | دالة |
| `لوسيد_لوج_ريندير_ريندير_دياجنوستيك` | `lucidlog.render.render_diagnostic` | دالة |
| `لوسيد_لوج_ساورك_اقرأ_ساورك_كونتيكست` | `lucidlog.source.read_source_context` | دالة |
| `لوسيد_لوج_ساورك_شورتين_مسار` | `lucidlog.source.shorten_path` | دالة |
| `لوسيد_لوج_سيرياليزيرس_دياجنوستيك_إلى_جسون` | `lucidlog.serializers.diagnostic_to_json` | دالة |
| `لوسيد_لوج_سيرياليزيرس_دياجنوستيك_إلى_قاموس` | `lucidlog.serializers.diagnostic_to_dict` | دالة |
| `لوسيد_لوج_كابتور_كابتور_استثناء` | `lucidlog.capture.capture_exception` | دالة |
| `لوسيد_لوج_موديلس_استثناء_كونتيكست` | `lucidlog.models.ExceptionContext` | دالة |
| `لوسيد_لوج_موديلس_جيت_ريسبونسيبيليتي` | `lucidlog.models.GitResponsibility` | دالة |
| `لوسيد_لوج_موديلس_جيت_ريسبونسيبيليتي_إلى_قاموس` | `lucidlog.models.GitResponsibility.to_dict` | دالة |
| `لوسيد_لوج_موديلس_دياجنوستيك` | `lucidlog.models.Diagnostic` | دالة |
| `لوسيد_لوج_موديلس_دياجنوستيك_إلى_جسون` | `lucidlog.models.Diagnostic.to_json` | دالة |
| `لوسيد_لوج_موديلس_دياجنوستيك_إلى_قاموس` | `lucidlog.models.Diagnostic.to_dict` | دالة |
| `لوسيد_لوج_موديلس_دياجنوستيك_كاوس` | `lucidlog.models.DiagnosticCause` | دالة |
| `لوسيد_لوج_موديلس_دياجنوسيس` | `lucidlog.models.Diagnosis` | دالة |
| `لوسيد_لوج_موديلس_ساورك_سطر` | `lucidlog.models.SourceLine` | دالة |
| `لوسيد_لوج_موديلس_فرام_معلومات` | `lucidlog.models.FrameInfo` | دالة |
| `لوسيد_لوج_ونيرشيب_كوديونيرس_فور_ملف` | `lucidlog.ownership.codeowners_for_file` | دالة |
| `لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولفير` | `lucidlog.ownership.OwnershipResolver` | دالة |
| `لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولفير_ريسولف` | `lucidlog.ownership.OwnershipResolver.resolve` | دالة |
| `لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولوتيون` | `lucidlog.ownership.OwnershipResolution` | دالة |
| `لوسيد_لوج_ونيرشيب_ونيرشيب_ريسولوتيون_إلى_قاموس` | `lucidlog.ownership.OwnershipResolution.to_dict` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_اسينسيو_ونينستال_اسينسيو_استثناء_هاندلير` | `lucidlog.integrations.asyncio.uninstall_asyncio_exception_handler` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_اسينسيو_ينستال_اسينسيو_استثناء_هاندلير` | `lucidlog.integrations.asyncio.install_asyncio_exception_handler` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_بروفيدير_خطأ` | `lucidlog.integrations.providers.ProviderError` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_بول_ريكويست_ميتاداتا` | `lucidlog.integrations.providers.PullRequestMetadata` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير` | `lucidlog.integrations.providers.GitLabProvider` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير_جلب_بول_ريكويستس_فور_كوميت` | `lucidlog.integrations.providers.GitLabProvider.get_pull_requests_for_commit` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير_جلب_كوميت` | `lucidlog.integrations.providers.GitLabProvider.get_commit` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_لاب_بروفيدير_جلب_يسوي` | `lucidlog.integrations.providers.GitLabProvider.get_issue` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير` | `lucidlog.integrations.providers.GitHubProvider` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير_جلب_بول_ريكويستس_فور_كوميت` | `lucidlog.integrations.providers.GitHubProvider.get_pull_requests_for_commit` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير_جلب_كوميت` | `lucidlog.integrations.providers.GitHubProvider.get_commit` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_جيت_هوب_بروفيدير_جلب_يسوي` | `lucidlog.integrations.providers.GitHubProvider.get_issue` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير` | `lucidlog.integrations.providers.VcsProvider` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير_جلب_بول_ريكويستس_فور_كوميت` | `lucidlog.integrations.providers.VcsProvider.get_pull_requests_for_commit` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير_جلب_كوميت` | `lucidlog.integrations.providers.VcsProvider.get_commit` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_فكس_بروفيدير_جلب_يسوي` | `lucidlog.integrations.providers.VcsProvider.get_issue` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_كوميت_ميتاداتا` | `lucidlog.integrations.providers.CommitMetadata` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_بروفيديرس_يسوي_ميتاداتا` | `lucidlog.integrations.providers.IssueMetadata` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_تسجيل_سجل_استثناء` | `lucidlog.integrations.logging.log_exception` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_تسجيل_سجل_استثناء_ويث_دياجنوستيك` | `lucidlog.integrations.logging.log_exception_with_diagnostic` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_ثريدينج_ونينستال_ثريدينج_هوك` | `lucidlog.integrations.threading.uninstall_threading_hook` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_ثريدينج_ينستال_ثريدينج_هوك` | `lucidlog.integrations.threading.install_threading_hook` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_تيمس_ويبهوك_نوتيفير` | `lucidlog.integrations.notifications.TeamsWebhookNotifier` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_تيمس_ويبهوك_نوتيفير_سيند` | `lucidlog.integrations.notifications.TeamsWebhookNotifier.send` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_سلاك_ويبهوك_نوتيفير` | `lucidlog.integrations.notifications.SlackWebhookNotifier` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_سلاك_ويبهوك_نوتيفير_سيند` | `lucidlog.integrations.notifications.SlackWebhookNotifier.send` | دالة |
| `لوسيد_لوج_ينتيجراتيونس_نوتيفيكاتيونس_نوتيفيكاتيون_خطأ` | `lucidlog.integrations.notifications.NotificationError` | دالة |
