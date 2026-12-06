"""مولّد تلقائياً — مكتبة pyscrypt لـ APL.

مكتبة pyscrypt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyscrypt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSCRYPT_FUNCS = {
    "بيسكريبت_ايسكتر_AES": "pyscrypt.aesctr.AES",
    "بيسكريبت_ايسكتر_AES_كاونتير_نمط_من_وبيراتيون": "pyscrypt.aesctr.AESCounterModeOfOperation",
    "بيسكريبت_ايسكتر_AES_كاونتير_نمط_من_وبيراتيون_ديكريبت": "pyscrypt.aesctr.AESCounterModeOfOperation.decrypt",
    "بيسكريبت_ايسكتر_AES_كاونتير_نمط_من_وبيراتيون_ينكريبت": "pyscrypt.aesctr.AESCounterModeOfOperation.encrypt",
    "بيسكريبت_ايسكتر_AES_ينكريبت": "pyscrypt.aesctr.AES.encrypt",
    "بيسكريبت_ايسكتر_تشارس_إلى_بايتات": "pyscrypt.aesctr.chars_to_bytes",
    "بيسكريبت_ايسكتر_جلب_بيت": "pyscrypt.aesctr.get_byte",
    "بيسكريبت_ايسكتر_كومباكت_كلمة": "pyscrypt.aesctr.compact_word",
    "بيسكريبت_ملف_تشيك_بايتات": "pyscrypt.file.check_bytes",
    "بيسكريبت_ملف_جلب_بيت": "pyscrypt.file.get_byte",
    "بيسكريبت_ملف_سكريبت_ملف": "pyscrypt.file.ScryptFile",
    "بيسكريبت_ملف_سكريبت_ملف_أغلق": "pyscrypt.file.ScryptFile.close",
    "بيسكريبت_ملف_سكريبت_ملف_اقرأ": "pyscrypt.file.ScryptFile.read",
    "بيسكريبت_ملف_سكريبت_ملف_اكتب": "pyscrypt.file.ScryptFile.write",
    "بيسكريبت_ملف_سكريبت_ملف_ريدلين": "pyscrypt.file.ScryptFile.readline",
    "بيسكريبت_ملف_سكريبت_ملف_ريدلينيس": "pyscrypt.file.ScryptFile.readlines",
    "بيسكريبت_ملف_سكريبت_ملف_فلوش": "pyscrypt.file.ScryptFile.flush",
    "بيسكريبت_ملف_سكريبت_ملف_فيريفي_ملف": "pyscrypt.file.ScryptFile.verify_file",
    "بيسكريبت_ملف_سكريبت_ملف_فيلينو": "pyscrypt.file.ScryptFile.fileno",
    "بيسكريبت_ملف_سكريبت_ملف_فيناليز": "pyscrypt.file.ScryptFile.finalize",
    "بيسكريبت_ملف_سكريبت_ملف_وريتيلينيس": "pyscrypt.file.ScryptFile.writelines",
    "بيسكريبت_ملف_سكريبت_ملف_يساتي": "pyscrypt.file.ScryptFile.isatty",
    "بيسكريبت_ملف_هل_نص": "pyscrypt.file.is_string",
    "بيسكريبت_ملف_ينفاليد_سكريبت_ملف_فورمات": "pyscrypt.file.InvalidScryptFileFormat",
}

PYSCRYPT_CONSTS = {
    "بيسكريبت_ملف_BLOCK_SIZE": "pyscrypt.file.BLOCK_SIZE",
    "بيسكريبت_ملف_CHR0": "pyscrypt.file.CHR0",
    "بيسكريبت_ملف_MODE_READ": "pyscrypt.file.MODE_READ",
    "بيسكريبت_ملف_MODE_WRITE": "pyscrypt.file.MODE_WRITE",
    "بيسكريبت_ملف_سكريبت_ملف_MODE_READ": "pyscrypt.file.ScryptFile.MODE_READ",
    "بيسكريبت_ملف_سكريبت_ملف_MODE_WRITE": "pyscrypt.file.ScryptFile.MODE_WRITE",
}

IMPORT_MODULES = ['pyscrypt', 'pyscrypt.aesctr', 'pyscrypt.file', 'pyscrypt.hash']
IMPORT_CHECK = r"(?<![\w.])(?:pyscrypt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSCRYPT_HELP = [
    "# pyscrypt - مكتبة pyscrypt للغة APL",
]

_PYSCRYPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyscrypt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSCRYPT_CONSTS:
        return PYSCRYPT_CONSTS[word]
    if word in PYSCRYPT_FUNCS:
        return PYSCRYPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSCRYPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSCRYPT_TOKEN.sub(_pyscrypt_replace, text)
