# مكتبة vegafusion للغة APL

مكتبة vegafusion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vegafusion`.

## التثبيت

```
عمار مكتبة تحميل vegafusion
```

أو من داخل مشروعك:

```apl
استورد vegafusion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vegafusion`، فلازم تكون متسطبة:

```
pip install vegafusion
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 12، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيجافوسيون_باتشيد_فيرسيون` | `vegafusion.patched_version` | دالة |
| `فيجافوسيون_ترانسفورمير_إلى_ارو_تابل` | `vegafusion.transformer.to_arrow_table` | دالة |
| `فيجافوسيون_ترانسفورمير_إلى_ارو_يبك_بايتات` | `vegafusion.transformer.to_arrow_ipc_bytes` | دالة |
| `فيجافوسيون_ترانسفورمير_إلى_فيثير` | `vegafusion.transformer.to_feather` | دالة |
| `فيجافوسيون_ترانسفورمير_ارو_تابل_إلى_يبك_بايتات` | `vegafusion.transformer.arrow_table_to_ipc_bytes` | دالة |
| `فيجافوسيون_ترانسفورمير_يمبورت_بيارو_ينتيرتشانج` | `vegafusion.transformer.import_pyarrow_interchange` | دالة |
| `فيجافوسيون_لوكال_تز_جلب_لوكال_تز` | `vegafusion.local_tz.get_local_tz` | دالة |
| `فيجافوسيون_لوكال_تز_ضبط_لوكال_تز` | `vegafusion.local_tz.set_local_tz` | دالة |
| `فيجافوسيون_وتيلس_بر_ترانسفورم_سبيك_بلان` | `vegafusion.utils.PreTransformSpecPlan` | دالة |
| `فيجافوسيون_وتيلس_بويلد_بر_ترانسفورم_سبيك_بلان` | `vegafusion.utils.build_pre_transform_spec_plan` | دالة |
| `فيجافوسيون_وتيلس_جلب_كولومن_وساج` | `vegafusion.utils.get_column_usage` | دالة |
| `فيجافوسيون_وتيلس_جلب_ينلين_كولومن_وساج` | `vegafusion.utils.get_inline_column_usage` | دالة |
| `فيجافوسيون_ترانسفورمير_BATCH_SIZE` | `vegafusion.transformer.BATCH_SIZE` | ثابت |
| `فيجافوسيون_ترانسفورمير_TYPE_تشيكينج` | `vegafusion.transformer.TYPE_CHECKING` | ثابت |
