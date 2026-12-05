"""مولّد تلقائياً — مكتبة grizzled_python لـ APL.

مكتبة grizzled للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grizzled، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRIZZLED_PYTHON_FUNCS = {
    "جريزليد_بروكسي_فورواردير": "grizzled.proxy.Forwarder",
    "جريزليد_ديكوراتورس_ديبريكاتيد": "grizzled.decorators.deprecated",
    "جريزليد_ديكوراتورس_ونيمبليمينتيد": "grizzled.decorators.unimplemented",
    "جريزليد_سجل_ورابينج_سجل_فورماتير": "grizzled.log.WrappingLogFormatter",
    "جريزليد_سجل_ورابينج_سجل_فورماتير_فورمات": "grizzled.log.WrappingLogFormatter.format",
    "جريزليد_سجل_ينيت_سيمبل_تدفق_تسجيل": "grizzled.log.init_simple_stream_logging",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة": "grizzled.collections.dict.LRUList",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_أضف_إلى_رأس": "grizzled.collections.dict.LRUList.add_to_head",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_احذف": "grizzled.collections.dict.LRUList.remove",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_احذف_ذيل": "grizzled.collections.dict.LRUList.remove_tail",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_امسح": "grizzled.collections.dict.LRUList.clear",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_عناصر": "grizzled.collections.dict.LRUList.items",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_قيم": "grizzled.collections.dict.LRUList.values",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_مفاتيح": "grizzled.collections.dict.LRUList.keys",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_موف_إلى_رأس": "grizzled.collections.dict.LRUList.move_to_head",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_يتيرفالويس": "grizzled.collections.dict.LRUList.itervalues",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_يتيركيس": "grizzled.collections.dict.LRUList.iterkeys",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_يتيريتيمس": "grizzled.collections.dict.LRUList.iteritems",
    "جريزليد_كوليكتيونس_قاموس_LRU_قائمة_ينتري": "grizzled.collections.dict.LRUListEntry",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس": "grizzled.collections.dict.LRUDict",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_أضف_ريموفال_ليستينير": "grizzled.collections.dict.LRUDict.add_removal_listener",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_أضف_يجيكتيون_ليستينير": "grizzled.collections.dict.LRUDict.add_ejection_listener",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_احذف_ليستينير": "grizzled.collections.dict.LRUDict.remove_listener",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_اسحب": "grizzled.collections.dict.LRUDict.pop",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_اسحب_عنصراً": "grizzled.collections.dict.LRUDict.popitem",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_امسح": "grizzled.collections.dict.LRUDict.clear",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_امسح_ليستينيرس": "grizzled.collections.dict.LRUDict.clear_listeners",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_جلب": "grizzled.collections.dict.LRUDict.get",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_جلب_أقصى_كاباسيتي": "grizzled.collections.dict.LRUDict.get_max_capacity",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_حدّث": "grizzled.collections.dict.LRUDict.update",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_ضبط_أقصى_كاباسيتي": "grizzled.collections.dict.LRUDict.set_max_capacity",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_عناصر": "grizzled.collections.dict.LRUDict.items",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_قيم": "grizzled.collections.dict.LRUDict.values",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_مفاتيح": "grizzled.collections.dict.LRUDict.keys",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_يتيرفالويس": "grizzled.collections.dict.LRUDict.itervalues",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_يتيركيس": "grizzled.collections.dict.LRUDict.iterkeys",
    "جريزليد_كوليكتيونس_قاموس_LRU_قاموس_يتيريتيمس": "grizzled.collections.dict.LRUDict.iteritems",
    "جريزليد_ملف_انسخ": "grizzled.file.copy",
    "جريزليد_ملف_باثسبليت": "grizzled.file.pathsplit",
    "جريزليد_ملف_تاوتش": "grizzled.file.touch",
    "جريزليد_ملف_ريكورسيفيلي_احذف": "grizzled.file.recursively_remove",
    "جريزليد_ملف_قائمة_ريكورسيفيلي": "grizzled.file.list_recursively",
    "جريزليد_ملف_ناتيف_مسار": "grizzled.file.native_path",
    "جريزليد_ملف_ونلينك_كويتلي": "grizzled.file.unlink_quietly",
    "جريزليد_ملف_ونيفيرسال_مسار": "grizzled.file.universal_path",
    "جريزليد_ملف_يجلوب": "grizzled.file.eglob",
    "جريزليد_ملف_ينكلودير_أقصى_نيستينج_يكسيديد_خطأ": "grizzled.file.includer.MaxNestingExceededError",
    "جريزليد_ملف_ينكلودير_بريبروسيس": "grizzled.file.includer.preprocess",
    "جريزليد_ملف_ينكلودير_تضمين_خطأ": "grizzled.file.includer.IncludeError",
    "جريزليد_ملف_ينكلودير_ينكلودير": "grizzled.file.includer.Includer",
    "جريزليد_ملف_ينكلودير_ينكلودير_أغلق": "grizzled.file.includer.Includer.close",
    "جريزليد_ملف_ينكلودير_ينكلودير_ابحث": "grizzled.file.includer.Includer.seek",
    "جريزليد_ملف_ينكلودير_ينكلودير_اقرأ": "grizzled.file.includer.Includer.read",
    "جريزليد_ملف_ينكلودير_ينكلودير_اكتب": "grizzled.file.includer.Includer.write",
    "جريزليد_ملف_ينكلودير_ينكلودير_ترونكات": "grizzled.file.includer.Includer.truncate",
    "جريزليد_ملف_ينكلودير_ينكلودير_تيل": "grizzled.file.includer.Includer.tell",
    "جريزليد_ملف_ينكلودير_ينكلودير_جيتفالوي": "grizzled.file.includer.Includer.getvalue",
    "جريزليد_ملف_ينكلودير_ينكلودير_ريدلين": "grizzled.file.includer.Includer.readline",
    "جريزليد_ملف_ينكلودير_ينكلودير_ريدلينيس": "grizzled.file.includer.Includer.readlines",
    "جريزليد_ملف_ينكلودير_ينكلودير_فلوش": "grizzled.file.includer.Includer.flush",
    "جريزليد_ملف_ينكلودير_ينكلودير_فيلينو": "grizzled.file.includer.Includer.fileno",
    "جريزليد_ملف_ينكلودير_ينكلودير_وريتيلينيس": "grizzled.file.includer.Includer.writelines",
    "جريزليد_ملف_ينكلودير_ينكلودير_يساتي": "grizzled.file.includer.Includer.isatty",
    "جريزليد_ميسك_اقرأ_فقط": "grizzled.misc.ReadOnly",
    "جريزليد_ميسك_اقرأ_فقط_وبجيكت_خطأ": "grizzled.misc.ReadOnlyObjectError",
    "جريزليد_ميسك_بيتكاونت": "grizzled.misc.bitcount",
    "جريزليد_نص_ستريب_مارجين": "grizzled.text.strip_margin",
    "جريزليد_نص_نص_2_منطقي": "grizzled.text.str2bool",
    "جريزليد_نص_هيكسدومب": "grizzled.text.hexdump",
    "جريزليد_وس_جد_كوماند": "grizzled.os.find_command",
    "جريزليد_وس_دايمون_خطأ": "grizzled.os.DaemonError",
    "جريزليد_وس_دايمونيز": "grizzled.os.daemonize",
    "جريزليد_وس_سباوند": "grizzled.os.spawnd",
    "جريزليد_وس_مسار_سيباراتور": "grizzled.os.path_separator",
    "جريزليد_وس_مسار_يليمينتس": "grizzled.os.path_elements",
    "جريزليد_وس_وركينج_ديريكتوري": "grizzled.os.working_directory",
    "جريزليد_يو_اوتو_فلوش": "grizzled.io.AutoFlush",
    "جريزليد_يو_اوتو_فلوش_ابحث": "grizzled.io.AutoFlush.seek",
    "جريزليد_يو_اوتو_فلوش_اكتب": "grizzled.io.AutoFlush.write",
    "جريزليد_يو_اوتو_فلوش_ترونكات": "grizzled.io.AutoFlush.truncate",
    "جريزليد_يو_اوتو_فلوش_تيل": "grizzled.io.AutoFlush.tell",
    "جريزليد_يو_اوتو_فلوش_فلوش": "grizzled.io.AutoFlush.flush",
    "جريزليد_يو_اوتو_فلوش_فيلينو": "grizzled.io.AutoFlush.fileno",
    "جريزليد_يو_بوشباك_ملف": "grizzled.io.PushbackFile",
    "جريزليد_يو_بوشباك_ملف_أغلق": "grizzled.io.PushbackFile.close",
    "جريزليد_يو_بوشباك_ملف_ابحث": "grizzled.io.PushbackFile.seek",
    "جريزليد_يو_بوشباك_ملف_اقرأ": "grizzled.io.PushbackFile.read",
    "جريزليد_يو_بوشباك_ملف_اكتب": "grizzled.io.PushbackFile.write",
    "جريزليد_يو_بوشباك_ملف_بوشباك": "grizzled.io.PushbackFile.pushback",
    "جريزليد_يو_بوشباك_ملف_ترونكات": "grizzled.io.PushbackFile.truncate",
    "جريزليد_يو_بوشباك_ملف_تيل": "grizzled.io.PushbackFile.tell",
    "جريزليد_يو_بوشباك_ملف_ريدلين": "grizzled.io.PushbackFile.readline",
    "جريزليد_يو_بوشباك_ملف_ريدلينيس": "grizzled.io.PushbackFile.readlines",
    "جريزليد_يو_بوشباك_ملف_فلوش": "grizzled.io.PushbackFile.flush",
    "جريزليد_يو_بوشباك_ملف_فيلينو": "grizzled.io.PushbackFile.fileno",
    "جريزليد_يو_بوشباك_ملف_ونريد": "grizzled.io.PushbackFile.unread",
    "جريزليد_يو_فيليلوك_لوكيد_ملف": "grizzled.io.filelock.locked_file",
    "جريزليد_يو_فيليلوك_ملف_قفل": "grizzled.io.filelock.FileLock",
    "جريزليد_يو_فيليلوك_ملف_قفل_اكوير": "grizzled.io.filelock.FileLock.acquire",
    "جريزليد_يو_فيليلوك_ملف_قفل_ريليس": "grizzled.io.filelock.FileLock.release",
    "جريزليد_يو_مولتي_وريتير": "grizzled.io.MultiWriter",
    "جريزليد_يو_مولتي_وريتير_أغلق": "grizzled.io.MultiWriter.close",
    "جريزليد_يو_مولتي_وريتير_اكتب": "grizzled.io.MultiWriter.write",
    "جريزليد_يو_مولتي_وريتير_فلوش": "grizzled.io.MultiWriter.flush",
    "جريزليد_يو_يكستراكت_ينتو": "grizzled.io.extract_into",
}

GRIZZLED_PYTHON_CONSTS = {
    "جريزليد_نص_كرر_فورمات": "grizzled.text.REPEAT_FORMAT",
    "جريزليد_وس_MAXFD": "grizzled.os.MAXFD",
    "جريزليد_وس_NULL_ديفيك": "grizzled.os.NULL_DEVICE",
    "جريزليد_وس_UMASK": "grizzled.os.UMASK",
    "جريزليد_وس_وركدير": "grizzled.os.WORKDIR",
}

IMPORT_MODULES = ['grizzled', 'grizzled.collections.dict', 'grizzled.decorators', 'grizzled.file', 'grizzled.file.includer', 'grizzled.io', 'grizzled.io.filelock', 'grizzled.log', 'grizzled.misc', 'grizzled.os', 'grizzled.proxy', 'grizzled.text']
IMPORT_CHECK = r"(?<![\w.])(?:grizzled)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRIZZLED_PYTHON_HELP = [
    "# grizzled_python - مكتبة grizzled للغة APL",
]

_GRIZZLED_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grizzled_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRIZZLED_PYTHON_CONSTS:
        return GRIZZLED_PYTHON_CONSTS[word]
    if word in GRIZZLED_PYTHON_FUNCS:
        return GRIZZLED_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRIZZLED_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRIZZLED_PYTHON_TOKEN.sub(_grizzled_python_replace, text)
