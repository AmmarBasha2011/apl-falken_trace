Last updated: 2026-12-08

# مكتبة falken_trace للغة APL

مكتبة falken_trace للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `falken_trace`.

## التثبيت

```
عمار مكتبة تحميل falken_trace
```

أو من داخل مشروعك:

```apl
استورد falken_trace
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `falken_trace`، فلازم تكون متسطبة:

```
pip install falken-trace
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 12، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فالكين_تراك_تراسينج_داتادوج_وراب_د_سبان` | `falken_trace.tracing.datadog.wrap_dd_span` | دالة |
| `فالكين_تراك_كومون_إعداد_ينف_فارس_إعداد` | `falken_trace.common.config.EnvVarsConfig` | دالة |
| `فالكين_تراك_كومون_ذاكرة_مؤقتة_جلب_ابي_مسار_تاجس` | `falken_trace.common.cache.get_api_path_tags` | دالة |
| `فالكين_تراك_كومون_ذاكرة_مؤقتة_سبان_تاجس` | `falken_trace.common.cache.SpanTags` | دالة |
| `فالكين_تراك_كومون_ذاكرة_مؤقتة_ضبط_ابي_مسار_تاجس` | `falken_trace.common.cache.set_api_path_tags` | دالة |
| `فالكين_تراك_كومون_وتيلس_جلب_اوتير_فراميس` | `falken_trace.common.utils.get_outer_frames` | دالة |
| `فالكين_تراك_كومون_وتيلس_سطّح_قاموس` | `falken_trace.common.utils.flatten_dict` | دالة |
| `فالكين_تراك_كومون_وتيلس_نورماليز_مسار` | `falken_trace.common.utils.normalize_path` | دالة |
| `فالكين_تراك_كومون_وتيلس_هل_د_تراك_ينابليد` | `falken_trace.common.utils.is_dd_trace_enabled` | دالة |
| `فالكين_تراك_ويب_فاستابي_اتاتش_فونك_بارامس` | `falken_trace.web.fastapi.attach_func_params` | دالة |
| `فالكين_تراك_ويب_فاستابي_وراب_فاستابي_ينتريبوينت_سبان` | `falken_trace.web.fastapi.wrap_fastapi_entrypoint_span` | دالة |
| `فالكين_تراك_ويب_فاستابي_يكستراكت_سبان_تاجس` | `falken_trace.web.fastapi.extract_span_tags` | دالة |
| `فالكين_تراك_تراسينج_داتادوج_TYPE_تشيكينج` | `falken_trace.tracing.datadog.TYPE_CHECKING` | ثابت |
| `فالكين_تراك_كومون_ذاكرة_مؤقتة_CACHE_API_راوتيس_MAX_SIZE` | `falken_trace.common.cache.CACHE_API_ROUTES_MAX_SIZE` | ثابت |
| `فالكين_تراك_كومون_وتيلس_TYPE_تشيكينج` | `falken_trace.common.utils.TYPE_CHECKING` | ثابت |
| `فالكين_تراك_ويب_فاستابي_TYPE_تشيكينج` | `falken_trace.web.fastapi.TYPE_CHECKING` | ثابت |
