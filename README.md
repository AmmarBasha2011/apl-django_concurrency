Last updated: 2026-12-07

# مكتبة django_concurrency للغة APL

مكتبة concurrency للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `concurrency`.

## التثبيت

```
عمار مكتبة تحميل django_concurrency
```

أو من داخل مشروعك:

```apl
استورد concurrency
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `concurrency`، فلازم تكون متسطبة:

```
pip install django-concurrency
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونكورينسي_ابس_كونكورينسي_إعداد` | `concurrency.apps.ConcurrencyConfig` | دالة |
| `كونكورينسي_تريجيرس_أسقط_تريجيرس` | `concurrency.triggers.drop_triggers` | دالة |
| `كونكورينسي_تريجيرس_إنشاء_تريجيرس` | `concurrency.triggers.create_triggers` | دالة |
| `كونكورينسي_تريجيرس_بوستجر_SQL` | `concurrency.triggers.PostgreSQL` | دالة |
| `كونكورينسي_تريجيرس_تريجير_ريجيستري` | `concurrency.triggers.TriggerRegistry` | دالة |
| `كونكورينسي_تريجيرس_تريجير_ريجيستري_ألحق` | `concurrency.triggers.TriggerRegistry.append` | دالة |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري` | `concurrency.triggers.TriggerFactory` | دالة |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_أسقط` | `concurrency.triggers.TriggerFactory.drop` | دالة |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_إنشاء` | `concurrency.triggers.TriggerFactory.create` | دالة |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_جلب_تريجير` | `concurrency.triggers.TriggerFactory.get_trigger` | دالة |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_جلب_قائمة` | `concurrency.triggers.TriggerFactory.get_list` | دالة |
| `كونكورينسي_تريجيرس_جلب_تريجير_اسم` | `concurrency.triggers.get_trigger_name` | دالة |
| `كونكورينسي_تريجيرس_جلب_تريجيرس` | `concurrency.triggers.get_triggers` | دالة |
| `كونكورينسي_تريجيرس_سقليت_3` | `concurrency.triggers.Sqlite3` | دالة |
| `كونكورينسي_تريجيرس_فاكتوري` | `concurrency.triggers.factory` | دالة |
| `كونكورينسي_تريجيرس_مي_SQL` | `concurrency.triggers.MySQL` | دالة |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_ادمين_تيست_ميكسين` | `concurrency.test_utils.ConcurrencyAdminTestMixin` | دالة |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين` | `concurrency.test_utils.ConcurrencyTestMixin` | دالة |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_سافيتي` | `concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_safety` | دالة |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_كونفليكت` | `concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_conflict` | دالة |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_ماناجيمينت` | `concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_management` | دالة |
| `كونكورينسي_عروض_رد_نداء` | `concurrency.views.callback` | دالة |
| `كونكورينسي_عروض_كونفليكت` | `concurrency.views.conflict` | دالة |
| `كونكورينسي_عروض_كونفليكت_ريسبونس` | `concurrency.views.ConflictResponse` | دالة |
| `كونكورينسي_ماناجيمينت_كوماندس_تريجيرس_كوماند` | `concurrency.management.commands.triggers.Command` | دالة |
| `كونكورينسي_ماناجيمينت_كوماندس_تريجيرس_كوماند_أضف_ارجومينتس` | `concurrency.management.commands.triggers.Command.add_arguments` | دالة |
| `كونكورينسي_ماناجيمينت_كوماندس_تريجيرس_كوماند_هاندل` | `concurrency.management.commands.triggers.Command.handle` | دالة |
| `كونكورينسي_وتيلس_جلب_كلاسنام` | `concurrency.utils.get_classname` | دالة |
| `كونكورينسي_وتيلس_ديبريكاتيد` | `concurrency.utils.deprecated` | دالة |
| `كونكورينسي_وتيلس_ريفيتش` | `concurrency.utils.refetch` | دالة |
| `كونكورينسي_وتيلس_سطّح` | `concurrency.utils.flatten` | دالة |
| `كونكورينسي_وتيلس_فقن` | `concurrency.utils.fqn` | دالة |
| `كونكورينسي_يكسيبتيونس_ريكورد_موديفيد_خطأ` | `concurrency.exceptions.RecordModifiedError` | دالة |
| `كونكورينسي_يكسيبتيونس_فيرسيون_تشانجيد_خطأ` | `concurrency.exceptions.VersionChangedError` | دالة |
| `كونكورينسي_يكسيبتيونس_فيرسيون_خطأ` | `concurrency.exceptions.VersionError` | دالة |
| `كونكورينسي_NAME` | `concurrency.NAME` | ثابت |
| `كونكورينسي_فيرسيون` | `concurrency.VERSION` | ثابت |
