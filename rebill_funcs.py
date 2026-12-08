"""مولّد تلقائياً — مكتبة rebill لـ APL.

مكتبة rebill للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rebill، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REBILL_FUNCS = {
    "ريبيل_بريسينج_بريك_بوك": "rebill.pricing.PriceBook",
    "ريبيل_بريسينج_بريك_بوك_افتراضي": "rebill.pricing.PriceBook.default",
    "ريبيل_بريسينج_بريك_بوك_بريك": "rebill.pricing.PriceBook.price",
    "ريبيل_بريسينج_بريك_بوك_حمّل": "rebill.pricing.PriceBook.load",
    "ريبيل_بريسينج_بريك_بوك_فروم_قاموس": "rebill.pricing.PriceBook.from_dict",
    "ريبيل_بريسينج_بريك_بوك_كوست": "rebill.pricing.PriceBook.cost",
    "ريبيل_بريسينج_بريك_بوك_لوكوب": "rebill.pricing.PriceBook.lookup",
    "ريبيل_بريسينج_بريك_بوك_ميرجيد": "rebill.pricing.PriceBook.merged",
    "ريبيل_بريسينج_بريك_وساج": "rebill.pricing.price_usage",
    "ريبيل_بريسينج_بيريود": "rebill.pricing.Period",
    "ريبيل_بريسينج_بيريود_تير_فور": "rebill.pricing.Period.tier_for",
    "ريبيل_بريسينج_بيك_ستشيدول": "rebill.pricing.PeakSchedule",
    "ريبيل_بريسينج_بيك_ستشيدول_هل_بيك": "rebill.pricing.PeakSchedule.is_peak",
    "ريبيل_بريسينج_بيك_ستشيدول_هوليديس_ونكنون": "rebill.pricing.PeakSchedule.holidays_unknown",
    "ريبيل_بريسينج_تير": "rebill.pricing.Tier",
    "ريبيل_بريسينج_راتيس": "rebill.pricing.Rates",
    "ريبيل_بريسينج_كوست": "rebill.pricing.Cost",
    "ريبيل_بريسينج_كوست_سكاليد": "rebill.pricing.Cost.scaled",
    "ريبيل_بريسينج_موديل_بريك": "rebill.pricing.ModelPrice",
    "ريبيل_بريسينج_موديل_بريك_بيريود_عند": "rebill.pricing.ModelPrice.period_at",
    "ريبيل_بريسينج_نورماليز_موديل": "rebill.pricing.normalize_model",
    "ريبيل_بوليسيس_اس_تورنس": "rebill.policies.as_turns",
    "ريبيل_بوليسيس_تول_اوتبوت_كاب": "rebill.policies.ToolOutputCap",
    "ريبيل_بوليسيس_ذاكرة_مؤقتة_TTL": "rebill.policies.CacheTTL",
    "ريبيل_بوليسيس_سكال_وساج": "rebill.policies.scale_usage",
    "ريبيل_بوليسيس_سلسلة": "rebill.policies.Chain",
    "ريبيل_بوليسيس_سواب_موديل": "rebill.policies.SwapModel",
    "ريبيل_بوليسيس_سواب_موديل_ابليس": "rebill.policies.SwapModel.applies",
    "ريبيل_بوليسيس_سيرف_اس": "rebill.policies.ServeAs",
    "ريبيل_بوليسيس_كومباكت_عند": "rebill.policies.CompactAt",
    "ريبيل_بيل_بيل": "rebill.bill.bill",
    "ريبيل_بيل_سطر": "rebill.bill.Line",
    "ريبيل_بيل_سطر_أضف": "rebill.bill.Line.add",
    "ريبيل_بيل_سطر_إلى_قاموس": "rebill.bill.Line.to_dict",
    "ريبيل_بيل_كومبار": "rebill.bill.compare",
    "ريبيل_بيل_كومباريسون": "rebill.bill.Comparison",
    "ريبيل_تيميلين_ثريدس": "rebill.timeline.threads",
    "ريبيل_تيميلين_ستيب": "rebill.timeline.Step",
    "ريبيل_جات_بريك_سيد": "rebill.gate.price_side",
    "ريبيل_جات_بريكدون": "rebill.gate.breakdown",
    "ريبيل_جات_بوتستراب": "rebill.gate.bootstrap",
    "ريبيل_جات_جات": "rebill.gate.gate",
    "ريبيل_جات_سيد": "rebill.gate.Side",
    "ريبيل_جات_سيد_قيمة": "rebill.gate.Side.value",
    "ريبيل_جات_شار": "rebill.gate.Share",
    "ريبيل_جات_فيرديكت": "rebill.gate.Verdict",
    "ريبيل_ريبورت_بويلد_ريبورت": "rebill.report.build_report",
    "ريبيل_ريبورت_تشانج": "rebill.report.change",
    "ريبيل_ريبورت_توكينس": "rebill.report.tokens",
    "ريبيل_ريبورت_ريبورت": "rebill.report.Report",
    "ريبيل_ريبورت_ريندير": "rebill.report.render",
    "ريبيل_ريبورت_سبان": "rebill.report.span",
    "ريبيل_ريبورت_سيسيون_ريبورت": "rebill.report.SessionReport",
    "ريبيل_ريبورت_ماركدون": "rebill.report.markdown",
    "ريبيل_ريبورت_موديل_رو": "rebill.report.ModelRow",
    "ريبيل_ريبورت_موني": "rebill.report.money",
    "ريبيل_ريبورت_هتمل": "rebill.report.html",
    "ريبيل_ريبورت_هيلد_ثابت": "rebill.report.held_fixed",
    "ريبيل_ريكورد_افتراضي_دير": "rebill.record.default_dir",
    "ريبيل_ريكورد_بروفيدير_من": "rebill.record.provider_of",
    "ريبيل_ريكورد_تدفق_وساج": "rebill.record.StreamUsage",
    "ريبيل_ريكورد_تدفق_وساج_فيد": "rebill.record.StreamUsage.feed",
    "ريبيل_ريكورد_ريكورد": "rebill.record.record",
    "ريبيل_ريكورد_ريكوردينج": "rebill.record.recording",
    "ريبيل_ريكورد_ريكويستيد_تير": "rebill.record.requested_tier",
    "ريبيل_ريكورد_سيرفيد_تير": "rebill.record.served_tier",
    "ريبيل_ريكورد_ينتري": "rebill.record.entry",
    "ريبيل_سيزينج_حجم_كاليبراتيون": "rebill.sizing.SizeCalibration",
    "ريبيل_سيزينج_راتيوس": "rebill.sizing.ratios",
    "ريبيل_سيزينج_كاليبرات": "rebill.sizing.calibrate",
    "ريبيل_سيزينج_كاليبراتيد": "rebill.sizing.calibrated",
    "ريبيل_سيزينج_كوانتيل": "rebill.sizing.quantile",
    "ريبيل_سيناريوس_بارس_توكينس": "rebill.scenarios.parse_tokens",
    "ريبيل_سيناريوس_بارس_سويب": "rebill.scenarios.parse_sweep",
    "ريبيل_سيناريوس_بويلت": "rebill.scenarios.Built",
    "ريبيل_سيناريوس_بويلد": "rebill.scenarios.build",
    "ريبيل_سيناريوس_حمّل_ملف": "rebill.scenarios.load_file",
    "ريبيل_سيناريوس_سوماري_باوندس": "rebill.scenarios.summary_bounds",
    "ريبيل_سيناريوس_سيتينجس": "rebill.scenarios.Settings",
    "ريبيل_سيناريوس_سيتينجس_ديسكريب": "rebill.scenarios.Settings.describe",
    "ريبيل_سيناريوس_سيتينجس_فروم_مابينج": "rebill.scenarios.Settings.from_mapping",
    "ريبيل_سيناريوس_سيتينجس_ناميس": "rebill.scenarios.Settings.names",
    "ريبيل_سيناريوس_سيناريو": "rebill.scenarios.Scenario",
    "ريبيل_سيناريوس_كوست_مدى": "rebill.scenarios.cost_range",
    "ريبيل_سيناريوس_يستيماتيس": "rebill.scenarios.estimates",
    "ريبيل_سيناريوس_يكسباند": "rebill.scenarios.expand",
    "ريبيل_كاليبرات_بريك_تابل": "rebill.calibrate.price_table",
    "ريبيل_كاليبرات_تشيك": "rebill.calibrate.check",
    "ريبيل_كاليبرات_ديساجريمينت": "rebill.calibrate.Disagreement",
    "ريبيل_كاليبرات_سولف_ليست_سكواريس": "rebill.calibrate.solve_least_squares",
    "ريبيل_كاليبرات_موديل_تشيك": "rebill.calibrate.ModelCheck",
    "ريبيل_كلي_بويلد_بارسير": "rebill.cli.build_parser",
    "ريبيل_كلي_توكين_عدد": "rebill.cli.token_count",
    "ريبيل_كلي_كمد_بريسيس": "rebill.cli.cmd_prices",
    "ريبيل_كلي_كمد_بيل": "rebill.cli.cmd_bill",
    "ريبيل_كلي_كمد_تشيك": "rebill.cli.cmd_check",
    "ريبيل_كلي_كمد_تيميلين": "rebill.cli.cmd_timeline",
    "ريبيل_كلي_كمد_جات": "rebill.cli.cmd_gate",
    "ريبيل_كلي_كمد_ريبورت": "rebill.cli.cmd_report",
    "ريبيل_كلي_كمد_كومبار": "rebill.cli.cmd_compare",
    "ريبيل_كلي_كمد_وهاتيف": "rebill.cli.cmd_whatif",
    "ريبيل_كلي_مين": "rebill.cli.main",
    "ريبيل_كلي_ينبوت_خطأ": "rebill.cli.InputError",
    "ريبيل_موديل_تورن": "rebill.model.Turn",
    "ريبيل_موديل_سيسيون": "rebill.model.Session",
    "ريبيل_موديل_وساج": "rebill.model.Usage",
    "ريبيل_موديل_وساج_مجموع": "rebill.model.Usage.sum",
    "ريبيل_يمبورتيرس_جيميني_كلي_افتراضي_باثس": "rebill.importers.gemini_cli.default_paths",
    "ريبيل_يمبورتيرس_جيميني_كلي_حمّل": "rebill.importers.gemini_cli.load",
    "ريبيل_يمبورتيرس_جيميني_كلي_ريكوردينج_فيليس": "rebill.importers.gemini_cli.recording_files",
    "ريبيل_يمبورتيرس_حمّل_أي": "rebill.importers.load_any",
    "ريبيل_يمبورتيرس_دش_افتراضي_باثس": "rebill.importers.dsh.default_paths",
    "ريبيل_يمبورتيرس_دش_اقرأ_ريكوردس": "rebill.importers.dsh.read_records",
    "ريبيل_يمبورتيرس_دش_جينيراتيون": "rebill.importers.dsh.generation",
    "ريبيل_يمبورتيرس_دش_حمّل": "rebill.importers.dsh.load",
    "ريبيل_يمبورتيرس_دش_سيسيون_فيليس": "rebill.importers.dsh.session_files",
    "ريبيل_يمبورتيرس_دش_كان_ديكود_زستد": "rebill.importers.dsh.can_decode_zstd",
    "ريبيل_يمبورتيرس_دش_كورينت_جينيراتيونس": "rebill.importers.dsh.current_generations",
    "ريبيل_يمبورتيرس_دش_هل_سيسيون_سجل": "rebill.importers.dsh.is_session_log",
    "ريبيل_يمبورتيرس_دش_هل_كومبريسيد": "rebill.importers.dsh.is_compressed",
    "ريبيل_يمبورتيرس_ديتيكت": "rebill.importers.detect",
    "ريبيل_يمبورتيرس_سدك_سجل_افتراضي_باثس": "rebill.importers.sdk_log.default_paths",
    "ريبيل_يمبورتيرس_سدك_سجل_جوجل_نمط": "rebill.importers.sdk_log.google_mode",
    "ريبيل_يمبورتيرس_سدك_سجل_جوجل_وساج": "rebill.importers.sdk_log.google_usage",
    "ريبيل_يمبورتيرس_سدك_سجل_حمّل": "rebill.importers.sdk_log.load",
    "ريبيل_يمبورتيرس_سدك_سجل_وبيني_وساج": "rebill.importers.sdk_log.openai_usage",
    "ريبيل_يمبورتيرس_كلاود_كود_افتراضي_باثس": "rebill.importers.claude_code.default_paths",
    "ريبيل_يمبورتيرس_كلاود_كود_حمّل": "rebill.importers.claude_code.load",
    "ريبيل_يمبورتيرس_كوبيلوت_كلي_افتراضي_باثس": "rebill.importers.copilot_cli.default_paths",
    "ريبيل_يمبورتيرس_كوبيلوت_كلي_حمّل": "rebill.importers.copilot_cli.load",
    "ريبيل_يمبورتيرس_كوبيلوت_كلي_يفينت_فيليس": "rebill.importers.copilot_cli.event_files",
    "ريبيل_يمبورتيرس_كوديكس_افتراضي_باثس": "rebill.importers.codex.default_paths",
    "ريبيل_يمبورتيرس_كوديكس_حمّل": "rebill.importers.codex.load",
    "ريبيل_يمبورتيرس_كوديكس_حمّل_ملف": "rebill.importers.codex.load_file",
    "ريبيل_يمبورتيرس_لوديد": "rebill.importers.Loaded",
    "ريبيل_يمبورتيرس_لوديد_مدّد": "rebill.importers.Loaded.extend",
    "ريبيل_يمبورتيرس_وبينكود_افتراضي_باثس": "rebill.importers.opencode.default_paths",
    "ريبيل_يمبورتيرس_وبينكود_حمّل": "rebill.importers.opencode.load",
    "ريبيل_يمبورتيرس_وبينكود_حمّل_دب": "rebill.importers.opencode.load_db",
    "ريبيل_يمبورتيرس_وبينكود_حمّل_ستوراج": "rebill.importers.opencode.load_storage",
}

REBILL_CONSTS = {
    "ريبيل_بريسينج_PER": "rebill.pricing.PER",
    "ريبيل_بريسينج_ستاندارد": "rebill.pricing.STANDARD",
    "ريبيل_جات_SEED": "rebill.gate.SEED",
    "ريبيل_جات_ريسامبليس": "rebill.gate.RESAMPLES",
    "ريبيل_ريكورد_فورمات": "rebill.record.FORMAT",
    "ريبيل_سيزينج_MIN_سامبليس": "rebill.sizing.MIN_SAMPLES",
    "ريبيل_سيزينج_MIN_يستيمات": "rebill.sizing.MIN_ESTIMATE",
    "ريبيل_كاليبرات_PER": "rebill.calibrate.PER",
    "ريبيل_كلي_JSON_فورمات": "rebill.cli.JSON_FORMAT",
    "ريبيل_موديل_ستاندارد": "rebill.model.STANDARD",
    "ريبيل_يمبورتيرس_جيميني_كلي_AGENT": "rebill.importers.gemini_cli.AGENT",
    "ريبيل_يمبورتيرس_دش_AGENT": "rebill.importers.dsh.AGENT",
    "ريبيل_يمبورتيرس_دش_TYPE_تشيكينج": "rebill.importers.dsh.TYPE_CHECKING",
    "ريبيل_يمبورتيرس_دش_ZSTD_MAGIC": "rebill.importers.dsh.ZSTD_MAGIC",
    "ريبيل_يمبورتيرس_سدك_سجل_AGENT": "rebill.importers.sdk_log.AGENT",
    "ريبيل_يمبورتيرس_سدك_سجل_ستاندارد": "rebill.importers.sdk_log.STANDARD",
    "ريبيل_يمبورتيرس_كلاود_كود_AGENT": "rebill.importers.claude_code.AGENT",
    "ريبيل_يمبورتيرس_كلاود_كود_ستاندارد": "rebill.importers.claude_code.STANDARD",
    "ريبيل_يمبورتيرس_كلاود_كود_سينثيتيك_MODEL": "rebill.importers.claude_code.SYNTHETIC_MODEL",
    "ريبيل_يمبورتيرس_كوبيلوت_كلي_AGENT": "rebill.importers.copilot_cli.AGENT",
    "ريبيل_يمبورتيرس_كوديكس_AGENT": "rebill.importers.codex.AGENT",
    "ريبيل_يمبورتيرس_كوديكس_افتراضي_WRITE_TTL": "rebill.importers.codex.DEFAULT_WRITE_TTL",
    "ريبيل_يمبورتيرس_كوديكس_ستاندارد": "rebill.importers.codex.STANDARD",
    "ريبيل_يمبورتيرس_وبينكود_AGENT": "rebill.importers.opencode.AGENT",
}

IMPORT_MODULES = ['rebill', 'rebill.bill', 'rebill.calibrate', 'rebill.cli', 'rebill.gate', 'rebill.importers', 'rebill.importers.claude_code', 'rebill.importers.codex', 'rebill.importers.copilot_cli', 'rebill.importers.dsh', 'rebill.importers.gemini_cli', 'rebill.importers.opencode', 'rebill.importers.sdk_log', 'rebill.model', 'rebill.policies', 'rebill.pricing', 'rebill.record', 'rebill.report', 'rebill.scenarios', 'rebill.sizing', 'rebill.timeline']
IMPORT_CHECK = r"(?<![\w.])(?:rebill)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REBILL_HELP = [
    "# rebill - مكتبة rebill للغة APL",
]

_REBILL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rebill_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REBILL_CONSTS:
        return REBILL_CONSTS[word]
    if word in REBILL_FUNCS:
        return REBILL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REBILL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REBILL_TOKEN.sub(_rebill_replace, text)
