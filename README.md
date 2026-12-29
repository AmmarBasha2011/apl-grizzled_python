Last updated: 2026-12-05

# مكتبة grizzled_python للغة APL

مكتبة grizzled للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `grizzled`.

## التثبيت

```
عمار مكتبة تحميل grizzled_python
```

أو من داخل مشروعك:

```apl
استورد grizzled
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `grizzled`، فلازم تكون متسطبة:

```
pip install grizzled-python
```

## الكلمات اللي بتضيفها

**110 عنصراً عربياً** (الدوال: 105، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جريزليد_بروكسي_فورواردير` | `grizzled.proxy.Forwarder` | دالة |
| `جريزليد_ديكوراتورس_ديبريكاتيد` | `grizzled.decorators.deprecated` | دالة |
| `جريزليد_ديكوراتورس_ونيمبليمينتيد` | `grizzled.decorators.unimplemented` | دالة |
| `جريزليد_سجل_ورابينج_سجل_فورماتير` | `grizzled.log.WrappingLogFormatter` | دالة |
| `جريزليد_سجل_ورابينج_سجل_فورماتير_فورمات` | `grizzled.log.WrappingLogFormatter.format` | دالة |
| `جريزليد_سجل_ينيت_سيمبل_تدفق_تسجيل` | `grizzled.log.init_simple_stream_logging` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة` | `grizzled.collections.dict.LRUList` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_أضف_إلى_رأس` | `grizzled.collections.dict.LRUList.add_to_head` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_احذف` | `grizzled.collections.dict.LRUList.remove` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_احذف_ذيل` | `grizzled.collections.dict.LRUList.remove_tail` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_امسح` | `grizzled.collections.dict.LRUList.clear` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_عناصر` | `grizzled.collections.dict.LRUList.items` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_قيم` | `grizzled.collections.dict.LRUList.values` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_مفاتيح` | `grizzled.collections.dict.LRUList.keys` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_موف_إلى_رأس` | `grizzled.collections.dict.LRUList.move_to_head` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_يتيرفالويس` | `grizzled.collections.dict.LRUList.itervalues` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_يتيركيس` | `grizzled.collections.dict.LRUList.iterkeys` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_يتيريتيمس` | `grizzled.collections.dict.LRUList.iteritems` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قائمة_ينتري` | `grizzled.collections.dict.LRUListEntry` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس` | `grizzled.collections.dict.LRUDict` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_أضف_ريموفال_ليستينير` | `grizzled.collections.dict.LRUDict.add_removal_listener` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_أضف_يجيكتيون_ليستينير` | `grizzled.collections.dict.LRUDict.add_ejection_listener` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_احذف_ليستينير` | `grizzled.collections.dict.LRUDict.remove_listener` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_اسحب` | `grizzled.collections.dict.LRUDict.pop` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_اسحب_عنصراً` | `grizzled.collections.dict.LRUDict.popitem` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_امسح` | `grizzled.collections.dict.LRUDict.clear` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_امسح_ليستينيرس` | `grizzled.collections.dict.LRUDict.clear_listeners` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_جلب` | `grizzled.collections.dict.LRUDict.get` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_جلب_أقصى_كاباسيتي` | `grizzled.collections.dict.LRUDict.get_max_capacity` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_حدّث` | `grizzled.collections.dict.LRUDict.update` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_ضبط_أقصى_كاباسيتي` | `grizzled.collections.dict.LRUDict.set_max_capacity` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_عناصر` | `grizzled.collections.dict.LRUDict.items` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_قيم` | `grizzled.collections.dict.LRUDict.values` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_مفاتيح` | `grizzled.collections.dict.LRUDict.keys` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_يتيرفالويس` | `grizzled.collections.dict.LRUDict.itervalues` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_يتيركيس` | `grizzled.collections.dict.LRUDict.iterkeys` | دالة |
| `جريزليد_كوليكتيونس_قاموس_LRU_قاموس_يتيريتيمس` | `grizzled.collections.dict.LRUDict.iteritems` | دالة |
| `جريزليد_ملف_انسخ` | `grizzled.file.copy` | دالة |
| `جريزليد_ملف_باثسبليت` | `grizzled.file.pathsplit` | دالة |
| `جريزليد_ملف_تاوتش` | `grizzled.file.touch` | دالة |
| `جريزليد_ملف_ريكورسيفيلي_احذف` | `grizzled.file.recursively_remove` | دالة |
| `جريزليد_ملف_قائمة_ريكورسيفيلي` | `grizzled.file.list_recursively` | دالة |
| `جريزليد_ملف_ناتيف_مسار` | `grizzled.file.native_path` | دالة |
| `جريزليد_ملف_ونلينك_كويتلي` | `grizzled.file.unlink_quietly` | دالة |
| `جريزليد_ملف_ونيفيرسال_مسار` | `grizzled.file.universal_path` | دالة |
| `جريزليد_ملف_يجلوب` | `grizzled.file.eglob` | دالة |
| `جريزليد_ملف_ينكلودير_أقصى_نيستينج_يكسيديد_خطأ` | `grizzled.file.includer.MaxNestingExceededError` | دالة |
| `جريزليد_ملف_ينكلودير_بريبروسيس` | `grizzled.file.includer.preprocess` | دالة |
| `جريزليد_ملف_ينكلودير_تضمين_خطأ` | `grizzled.file.includer.IncludeError` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير` | `grizzled.file.includer.Includer` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_أغلق` | `grizzled.file.includer.Includer.close` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_ابحث` | `grizzled.file.includer.Includer.seek` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_اقرأ` | `grizzled.file.includer.Includer.read` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_اكتب` | `grizzled.file.includer.Includer.write` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_ترونكات` | `grizzled.file.includer.Includer.truncate` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_تيل` | `grizzled.file.includer.Includer.tell` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_جيتفالوي` | `grizzled.file.includer.Includer.getvalue` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_ريدلين` | `grizzled.file.includer.Includer.readline` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_ريدلينيس` | `grizzled.file.includer.Includer.readlines` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_فلوش` | `grizzled.file.includer.Includer.flush` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_فيلينو` | `grizzled.file.includer.Includer.fileno` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_وريتيلينيس` | `grizzled.file.includer.Includer.writelines` | دالة |
| `جريزليد_ملف_ينكلودير_ينكلودير_يساتي` | `grizzled.file.includer.Includer.isatty` | دالة |
| `جريزليد_ميسك_اقرأ_فقط` | `grizzled.misc.ReadOnly` | دالة |
| `جريزليد_ميسك_اقرأ_فقط_وبجيكت_خطأ` | `grizzled.misc.ReadOnlyObjectError` | دالة |
| `جريزليد_ميسك_بيتكاونت` | `grizzled.misc.bitcount` | دالة |
| `جريزليد_نص_ستريب_مارجين` | `grizzled.text.strip_margin` | دالة |
| `جريزليد_نص_نص_2_منطقي` | `grizzled.text.str2bool` | دالة |
| `جريزليد_نص_هيكسدومب` | `grizzled.text.hexdump` | دالة |
| `جريزليد_وس_جد_كوماند` | `grizzled.os.find_command` | دالة |
| `جريزليد_وس_دايمون_خطأ` | `grizzled.os.DaemonError` | دالة |
| `جريزليد_وس_دايمونيز` | `grizzled.os.daemonize` | دالة |
| `جريزليد_وس_سباوند` | `grizzled.os.spawnd` | دالة |
| `جريزليد_وس_مسار_سيباراتور` | `grizzled.os.path_separator` | دالة |
| `جريزليد_وس_مسار_يليمينتس` | `grizzled.os.path_elements` | دالة |
| `جريزليد_وس_وركينج_ديريكتوري` | `grizzled.os.working_directory` | دالة |
| `جريزليد_يو_اوتو_فلوش` | `grizzled.io.AutoFlush` | دالة |
| `جريزليد_يو_اوتو_فلوش_ابحث` | `grizzled.io.AutoFlush.seek` | دالة |
| `جريزليد_يو_اوتو_فلوش_اكتب` | `grizzled.io.AutoFlush.write` | دالة |
| `جريزليد_يو_اوتو_فلوش_ترونكات` | `grizzled.io.AutoFlush.truncate` | دالة |
| `جريزليد_يو_اوتو_فلوش_تيل` | `grizzled.io.AutoFlush.tell` | دالة |
| `جريزليد_يو_اوتو_فلوش_فلوش` | `grizzled.io.AutoFlush.flush` | دالة |
| `جريزليد_يو_اوتو_فلوش_فيلينو` | `grizzled.io.AutoFlush.fileno` | دالة |
| `جريزليد_يو_بوشباك_ملف` | `grizzled.io.PushbackFile` | دالة |
| `جريزليد_يو_بوشباك_ملف_أغلق` | `grizzled.io.PushbackFile.close` | دالة |
| `جريزليد_يو_بوشباك_ملف_ابحث` | `grizzled.io.PushbackFile.seek` | دالة |
| `جريزليد_يو_بوشباك_ملف_اقرأ` | `grizzled.io.PushbackFile.read` | دالة |
| `جريزليد_يو_بوشباك_ملف_اكتب` | `grizzled.io.PushbackFile.write` | دالة |
| `جريزليد_يو_بوشباك_ملف_بوشباك` | `grizzled.io.PushbackFile.pushback` | دالة |
| `جريزليد_يو_بوشباك_ملف_ترونكات` | `grizzled.io.PushbackFile.truncate` | دالة |
| `جريزليد_يو_بوشباك_ملف_تيل` | `grizzled.io.PushbackFile.tell` | دالة |
| `جريزليد_يو_بوشباك_ملف_ريدلين` | `grizzled.io.PushbackFile.readline` | دالة |
| `جريزليد_يو_بوشباك_ملف_ريدلينيس` | `grizzled.io.PushbackFile.readlines` | دالة |
| `جريزليد_يو_بوشباك_ملف_فلوش` | `grizzled.io.PushbackFile.flush` | دالة |
| `جريزليد_يو_بوشباك_ملف_فيلينو` | `grizzled.io.PushbackFile.fileno` | دالة |
| `جريزليد_يو_بوشباك_ملف_ونريد` | `grizzled.io.PushbackFile.unread` | دالة |
| `جريزليد_يو_فيليلوك_لوكيد_ملف` | `grizzled.io.filelock.locked_file` | دالة |
| `جريزليد_يو_فيليلوك_ملف_قفل` | `grizzled.io.filelock.FileLock` | دالة |
| `جريزليد_يو_فيليلوك_ملف_قفل_اكوير` | `grizzled.io.filelock.FileLock.acquire` | دالة |
| `جريزليد_يو_فيليلوك_ملف_قفل_ريليس` | `grizzled.io.filelock.FileLock.release` | دالة |
| `جريزليد_يو_مولتي_وريتير` | `grizzled.io.MultiWriter` | دالة |
| `جريزليد_يو_مولتي_وريتير_أغلق` | `grizzled.io.MultiWriter.close` | دالة |
| `جريزليد_يو_مولتي_وريتير_اكتب` | `grizzled.io.MultiWriter.write` | دالة |
| `جريزليد_يو_مولتي_وريتير_فلوش` | `grizzled.io.MultiWriter.flush` | دالة |
| `جريزليد_يو_يكستراكت_ينتو` | `grizzled.io.extract_into` | دالة |
| `جريزليد_نص_كرر_فورمات` | `grizzled.text.REPEAT_FORMAT` | ثابت |
| `جريزليد_وس_MAXFD` | `grizzled.os.MAXFD` | ثابت |
| `جريزليد_وس_NULL_ديفيك` | `grizzled.os.NULL_DEVICE` | ثابت |
| `جريزليد_وس_UMASK` | `grizzled.os.UMASK` | ثابت |
| `جريزليد_وس_وركدير` | `grizzled.os.WORKDIR` | ثابت |
