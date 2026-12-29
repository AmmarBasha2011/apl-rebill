Last updated: 2026-12-08

# مكتبة rebill للغة APL

مكتبة rebill للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rebill`.

## التثبيت

```
عمار مكتبة تحميل rebill
```

أو من داخل مشروعك:

```apl
استورد rebill
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rebill`، فلازم تكون متسطبة:

```
pip install rebill
```

## الكلمات اللي بتضيفها

**164 عنصراً عربياً** (الدوال: 140، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريبيل_بريسينج_بريك_بوك` | `rebill.pricing.PriceBook` | دالة |
| `ريبيل_بريسينج_بريك_بوك_افتراضي` | `rebill.pricing.PriceBook.default` | دالة |
| `ريبيل_بريسينج_بريك_بوك_بريك` | `rebill.pricing.PriceBook.price` | دالة |
| `ريبيل_بريسينج_بريك_بوك_حمّل` | `rebill.pricing.PriceBook.load` | دالة |
| `ريبيل_بريسينج_بريك_بوك_فروم_قاموس` | `rebill.pricing.PriceBook.from_dict` | دالة |
| `ريبيل_بريسينج_بريك_بوك_كوست` | `rebill.pricing.PriceBook.cost` | دالة |
| `ريبيل_بريسينج_بريك_بوك_لوكوب` | `rebill.pricing.PriceBook.lookup` | دالة |
| `ريبيل_بريسينج_بريك_بوك_ميرجيد` | `rebill.pricing.PriceBook.merged` | دالة |
| `ريبيل_بريسينج_بريك_وساج` | `rebill.pricing.price_usage` | دالة |
| `ريبيل_بريسينج_بيريود` | `rebill.pricing.Period` | دالة |
| `ريبيل_بريسينج_بيريود_تير_فور` | `rebill.pricing.Period.tier_for` | دالة |
| `ريبيل_بريسينج_بيك_ستشيدول` | `rebill.pricing.PeakSchedule` | دالة |
| `ريبيل_بريسينج_بيك_ستشيدول_هل_بيك` | `rebill.pricing.PeakSchedule.is_peak` | دالة |
| `ريبيل_بريسينج_بيك_ستشيدول_هوليديس_ونكنون` | `rebill.pricing.PeakSchedule.holidays_unknown` | دالة |
| `ريبيل_بريسينج_تير` | `rebill.pricing.Tier` | دالة |
| `ريبيل_بريسينج_راتيس` | `rebill.pricing.Rates` | دالة |
| `ريبيل_بريسينج_كوست` | `rebill.pricing.Cost` | دالة |
| `ريبيل_بريسينج_كوست_سكاليد` | `rebill.pricing.Cost.scaled` | دالة |
| `ريبيل_بريسينج_موديل_بريك` | `rebill.pricing.ModelPrice` | دالة |
| `ريبيل_بريسينج_موديل_بريك_بيريود_عند` | `rebill.pricing.ModelPrice.period_at` | دالة |
| `ريبيل_بريسينج_نورماليز_موديل` | `rebill.pricing.normalize_model` | دالة |
| `ريبيل_بوليسيس_اس_تورنس` | `rebill.policies.as_turns` | دالة |
| `ريبيل_بوليسيس_تول_اوتبوت_كاب` | `rebill.policies.ToolOutputCap` | دالة |
| `ريبيل_بوليسيس_ذاكرة_مؤقتة_TTL` | `rebill.policies.CacheTTL` | دالة |
| `ريبيل_بوليسيس_سكال_وساج` | `rebill.policies.scale_usage` | دالة |
| `ريبيل_بوليسيس_سلسلة` | `rebill.policies.Chain` | دالة |
| `ريبيل_بوليسيس_سواب_موديل` | `rebill.policies.SwapModel` | دالة |
| `ريبيل_بوليسيس_سواب_موديل_ابليس` | `rebill.policies.SwapModel.applies` | دالة |
| `ريبيل_بوليسيس_سيرف_اس` | `rebill.policies.ServeAs` | دالة |
| `ريبيل_بوليسيس_كومباكت_عند` | `rebill.policies.CompactAt` | دالة |
| `ريبيل_بيل_بيل` | `rebill.bill.bill` | دالة |
| `ريبيل_بيل_سطر` | `rebill.bill.Line` | دالة |
| `ريبيل_بيل_سطر_أضف` | `rebill.bill.Line.add` | دالة |
| `ريبيل_بيل_سطر_إلى_قاموس` | `rebill.bill.Line.to_dict` | دالة |
| `ريبيل_بيل_كومبار` | `rebill.bill.compare` | دالة |
| `ريبيل_بيل_كومباريسون` | `rebill.bill.Comparison` | دالة |
| `ريبيل_تيميلين_ثريدس` | `rebill.timeline.threads` | دالة |
| `ريبيل_تيميلين_ستيب` | `rebill.timeline.Step` | دالة |
| `ريبيل_جات_بريك_سيد` | `rebill.gate.price_side` | دالة |
| `ريبيل_جات_بريكدون` | `rebill.gate.breakdown` | دالة |
| `ريبيل_جات_بوتستراب` | `rebill.gate.bootstrap` | دالة |
| `ريبيل_جات_جات` | `rebill.gate.gate` | دالة |
| `ريبيل_جات_سيد` | `rebill.gate.Side` | دالة |
| `ريبيل_جات_سيد_قيمة` | `rebill.gate.Side.value` | دالة |
| `ريبيل_جات_شار` | `rebill.gate.Share` | دالة |
| `ريبيل_جات_فيرديكت` | `rebill.gate.Verdict` | دالة |
| `ريبيل_ريبورت_بويلد_ريبورت` | `rebill.report.build_report` | دالة |
| `ريبيل_ريبورت_تشانج` | `rebill.report.change` | دالة |
| `ريبيل_ريبورت_توكينس` | `rebill.report.tokens` | دالة |
| `ريبيل_ريبورت_ريبورت` | `rebill.report.Report` | دالة |
| `ريبيل_ريبورت_ريندير` | `rebill.report.render` | دالة |
| `ريبيل_ريبورت_سبان` | `rebill.report.span` | دالة |
| `ريبيل_ريبورت_سيسيون_ريبورت` | `rebill.report.SessionReport` | دالة |
| `ريبيل_ريبورت_ماركدون` | `rebill.report.markdown` | دالة |
| `ريبيل_ريبورت_موديل_رو` | `rebill.report.ModelRow` | دالة |
| `ريبيل_ريبورت_موني` | `rebill.report.money` | دالة |
| `ريبيل_ريبورت_هتمل` | `rebill.report.html` | دالة |
| `ريبيل_ريبورت_هيلد_ثابت` | `rebill.report.held_fixed` | دالة |
| `ريبيل_ريكورد_افتراضي_دير` | `rebill.record.default_dir` | دالة |
| `ريبيل_ريكورد_بروفيدير_من` | `rebill.record.provider_of` | دالة |
| `ريبيل_ريكورد_تدفق_وساج` | `rebill.record.StreamUsage` | دالة |
| `ريبيل_ريكورد_تدفق_وساج_فيد` | `rebill.record.StreamUsage.feed` | دالة |
| `ريبيل_ريكورد_ريكورد` | `rebill.record.record` | دالة |
| `ريبيل_ريكورد_ريكوردينج` | `rebill.record.recording` | دالة |
| `ريبيل_ريكورد_ريكويستيد_تير` | `rebill.record.requested_tier` | دالة |
| `ريبيل_ريكورد_سيرفيد_تير` | `rebill.record.served_tier` | دالة |
| `ريبيل_ريكورد_ينتري` | `rebill.record.entry` | دالة |
| `ريبيل_سيزينج_حجم_كاليبراتيون` | `rebill.sizing.SizeCalibration` | دالة |
| `ريبيل_سيزينج_راتيوس` | `rebill.sizing.ratios` | دالة |
| `ريبيل_سيزينج_كاليبرات` | `rebill.sizing.calibrate` | دالة |
| `ريبيل_سيزينج_كاليبراتيد` | `rebill.sizing.calibrated` | دالة |
| `ريبيل_سيزينج_كوانتيل` | `rebill.sizing.quantile` | دالة |
| `ريبيل_سيناريوس_بارس_توكينس` | `rebill.scenarios.parse_tokens` | دالة |
| `ريبيل_سيناريوس_بارس_سويب` | `rebill.scenarios.parse_sweep` | دالة |
| `ريبيل_سيناريوس_بويلت` | `rebill.scenarios.Built` | دالة |
| `ريبيل_سيناريوس_بويلد` | `rebill.scenarios.build` | دالة |
| `ريبيل_سيناريوس_حمّل_ملف` | `rebill.scenarios.load_file` | دالة |
| `ريبيل_سيناريوس_سوماري_باوندس` | `rebill.scenarios.summary_bounds` | دالة |
| `ريبيل_سيناريوس_سيتينجس` | `rebill.scenarios.Settings` | دالة |
| `ريبيل_سيناريوس_سيتينجس_ديسكريب` | `rebill.scenarios.Settings.describe` | دالة |
| `ريبيل_سيناريوس_سيتينجس_فروم_مابينج` | `rebill.scenarios.Settings.from_mapping` | دالة |
| `ريبيل_سيناريوس_سيتينجس_ناميس` | `rebill.scenarios.Settings.names` | دالة |
| `ريبيل_سيناريوس_سيناريو` | `rebill.scenarios.Scenario` | دالة |
| `ريبيل_سيناريوس_كوست_مدى` | `rebill.scenarios.cost_range` | دالة |
| `ريبيل_سيناريوس_يستيماتيس` | `rebill.scenarios.estimates` | دالة |
| `ريبيل_سيناريوس_يكسباند` | `rebill.scenarios.expand` | دالة |
| `ريبيل_كاليبرات_بريك_تابل` | `rebill.calibrate.price_table` | دالة |
| `ريبيل_كاليبرات_تشيك` | `rebill.calibrate.check` | دالة |
| `ريبيل_كاليبرات_ديساجريمينت` | `rebill.calibrate.Disagreement` | دالة |
| `ريبيل_كاليبرات_سولف_ليست_سكواريس` | `rebill.calibrate.solve_least_squares` | دالة |
| `ريبيل_كاليبرات_موديل_تشيك` | `rebill.calibrate.ModelCheck` | دالة |
| `ريبيل_كلي_بويلد_بارسير` | `rebill.cli.build_parser` | دالة |
| `ريبيل_كلي_توكين_عدد` | `rebill.cli.token_count` | دالة |
| `ريبيل_كلي_كمد_بريسيس` | `rebill.cli.cmd_prices` | دالة |
| `ريبيل_كلي_كمد_بيل` | `rebill.cli.cmd_bill` | دالة |
| `ريبيل_كلي_كمد_تشيك` | `rebill.cli.cmd_check` | دالة |
| `ريبيل_كلي_كمد_تيميلين` | `rebill.cli.cmd_timeline` | دالة |
| `ريبيل_كلي_كمد_جات` | `rebill.cli.cmd_gate` | دالة |
| `ريبيل_كلي_كمد_ريبورت` | `rebill.cli.cmd_report` | دالة |
| `ريبيل_كلي_كمد_كومبار` | `rebill.cli.cmd_compare` | دالة |
| `ريبيل_كلي_كمد_وهاتيف` | `rebill.cli.cmd_whatif` | دالة |
| `ريبيل_كلي_مين` | `rebill.cli.main` | دالة |
| `ريبيل_كلي_ينبوت_خطأ` | `rebill.cli.InputError` | دالة |
| `ريبيل_موديل_تورن` | `rebill.model.Turn` | دالة |
| `ريبيل_موديل_سيسيون` | `rebill.model.Session` | دالة |
| `ريبيل_موديل_وساج` | `rebill.model.Usage` | دالة |
| `ريبيل_موديل_وساج_مجموع` | `rebill.model.Usage.sum` | دالة |
| `ريبيل_يمبورتيرس_جيميني_كلي_افتراضي_باثس` | `rebill.importers.gemini_cli.default_paths` | دالة |
| `ريبيل_يمبورتيرس_جيميني_كلي_حمّل` | `rebill.importers.gemini_cli.load` | دالة |
| `ريبيل_يمبورتيرس_جيميني_كلي_ريكوردينج_فيليس` | `rebill.importers.gemini_cli.recording_files` | دالة |
| `ريبيل_يمبورتيرس_حمّل_أي` | `rebill.importers.load_any` | دالة |
| `ريبيل_يمبورتيرس_دش_افتراضي_باثس` | `rebill.importers.dsh.default_paths` | دالة |
| `ريبيل_يمبورتيرس_دش_اقرأ_ريكوردس` | `rebill.importers.dsh.read_records` | دالة |
| `ريبيل_يمبورتيرس_دش_جينيراتيون` | `rebill.importers.dsh.generation` | دالة |
| `ريبيل_يمبورتيرس_دش_حمّل` | `rebill.importers.dsh.load` | دالة |
| `ريبيل_يمبورتيرس_دش_سيسيون_فيليس` | `rebill.importers.dsh.session_files` | دالة |
| `ريبيل_يمبورتيرس_دش_كان_ديكود_زستد` | `rebill.importers.dsh.can_decode_zstd` | دالة |
| `ريبيل_يمبورتيرس_دش_كورينت_جينيراتيونس` | `rebill.importers.dsh.current_generations` | دالة |
| `ريبيل_يمبورتيرس_دش_هل_سيسيون_سجل` | `rebill.importers.dsh.is_session_log` | دالة |
| `ريبيل_يمبورتيرس_دش_هل_كومبريسيد` | `rebill.importers.dsh.is_compressed` | دالة |
| `ريبيل_يمبورتيرس_ديتيكت` | `rebill.importers.detect` | دالة |
| `ريبيل_يمبورتيرس_سدك_سجل_افتراضي_باثس` | `rebill.importers.sdk_log.default_paths` | دالة |
| `ريبيل_يمبورتيرس_سدك_سجل_جوجل_نمط` | `rebill.importers.sdk_log.google_mode` | دالة |
| `ريبيل_يمبورتيرس_سدك_سجل_جوجل_وساج` | `rebill.importers.sdk_log.google_usage` | دالة |
| `ريبيل_يمبورتيرس_سدك_سجل_حمّل` | `rebill.importers.sdk_log.load` | دالة |
| `ريبيل_يمبورتيرس_سدك_سجل_وبيني_وساج` | `rebill.importers.sdk_log.openai_usage` | دالة |
| `ريبيل_يمبورتيرس_كلاود_كود_افتراضي_باثس` | `rebill.importers.claude_code.default_paths` | دالة |
| `ريبيل_يمبورتيرس_كلاود_كود_حمّل` | `rebill.importers.claude_code.load` | دالة |
| `ريبيل_يمبورتيرس_كوبيلوت_كلي_افتراضي_باثس` | `rebill.importers.copilot_cli.default_paths` | دالة |
| `ريبيل_يمبورتيرس_كوبيلوت_كلي_حمّل` | `rebill.importers.copilot_cli.load` | دالة |
| `ريبيل_يمبورتيرس_كوبيلوت_كلي_يفينت_فيليس` | `rebill.importers.copilot_cli.event_files` | دالة |
| `ريبيل_يمبورتيرس_كوديكس_افتراضي_باثس` | `rebill.importers.codex.default_paths` | دالة |
| `ريبيل_يمبورتيرس_كوديكس_حمّل` | `rebill.importers.codex.load` | دالة |
| `ريبيل_يمبورتيرس_كوديكس_حمّل_ملف` | `rebill.importers.codex.load_file` | دالة |
| `ريبيل_يمبورتيرس_لوديد` | `rebill.importers.Loaded` | دالة |
| `ريبيل_يمبورتيرس_لوديد_مدّد` | `rebill.importers.Loaded.extend` | دالة |
| `ريبيل_يمبورتيرس_وبينكود_افتراضي_باثس` | `rebill.importers.opencode.default_paths` | دالة |
| `ريبيل_يمبورتيرس_وبينكود_حمّل` | `rebill.importers.opencode.load` | دالة |
| `ريبيل_يمبورتيرس_وبينكود_حمّل_دب` | `rebill.importers.opencode.load_db` | دالة |
| `ريبيل_يمبورتيرس_وبينكود_حمّل_ستوراج` | `rebill.importers.opencode.load_storage` | دالة |
| `ريبيل_بريسينج_PER` | `rebill.pricing.PER` | ثابت |
| `ريبيل_بريسينج_ستاندارد` | `rebill.pricing.STANDARD` | ثابت |
| `ريبيل_جات_SEED` | `rebill.gate.SEED` | ثابت |
| `ريبيل_جات_ريسامبليس` | `rebill.gate.RESAMPLES` | ثابت |
| `ريبيل_ريكورد_فورمات` | `rebill.record.FORMAT` | ثابت |
| `ريبيل_سيزينج_MIN_سامبليس` | `rebill.sizing.MIN_SAMPLES` | ثابت |
| `ريبيل_سيزينج_MIN_يستيمات` | `rebill.sizing.MIN_ESTIMATE` | ثابت |
| `ريبيل_كاليبرات_PER` | `rebill.calibrate.PER` | ثابت |
| `ريبيل_كلي_JSON_فورمات` | `rebill.cli.JSON_FORMAT` | ثابت |
| `ريبيل_موديل_ستاندارد` | `rebill.model.STANDARD` | ثابت |
| `ريبيل_يمبورتيرس_جيميني_كلي_AGENT` | `rebill.importers.gemini_cli.AGENT` | ثابت |
| `ريبيل_يمبورتيرس_دش_AGENT` | `rebill.importers.dsh.AGENT` | ثابت |
| `ريبيل_يمبورتيرس_دش_TYPE_تشيكينج` | `rebill.importers.dsh.TYPE_CHECKING` | ثابت |
| `ريبيل_يمبورتيرس_دش_ZSTD_MAGIC` | `rebill.importers.dsh.ZSTD_MAGIC` | ثابت |
| `ريبيل_يمبورتيرس_سدك_سجل_AGENT` | `rebill.importers.sdk_log.AGENT` | ثابت |
| `ريبيل_يمبورتيرس_سدك_سجل_ستاندارد` | `rebill.importers.sdk_log.STANDARD` | ثابت |
| `ريبيل_يمبورتيرس_كلاود_كود_AGENT` | `rebill.importers.claude_code.AGENT` | ثابت |
| `ريبيل_يمبورتيرس_كلاود_كود_ستاندارد` | `rebill.importers.claude_code.STANDARD` | ثابت |
| `ريبيل_يمبورتيرس_كلاود_كود_سينثيتيك_MODEL` | `rebill.importers.claude_code.SYNTHETIC_MODEL` | ثابت |
| `ريبيل_يمبورتيرس_كوبيلوت_كلي_AGENT` | `rebill.importers.copilot_cli.AGENT` | ثابت |
| `ريبيل_يمبورتيرس_كوديكس_AGENT` | `rebill.importers.codex.AGENT` | ثابت |
| `ريبيل_يمبورتيرس_كوديكس_افتراضي_WRITE_TTL` | `rebill.importers.codex.DEFAULT_WRITE_TTL` | ثابت |
| `ريبيل_يمبورتيرس_كوديكس_ستاندارد` | `rebill.importers.codex.STANDARD` | ثابت |
| `ريبيل_يمبورتيرس_وبينكود_AGENT` | `rebill.importers.opencode.AGENT` | ثابت |
