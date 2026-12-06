# مكتبة pyscrypt للغة APL

مكتبة pyscrypt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyscrypt`.

## التثبيت

```
عمار مكتبة تحميل pyscrypt
```

أو من داخل مشروعك:

```apl
استورد pyscrypt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyscrypt`، فلازم تكون متسطبة:

```
pip install pyscrypt
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 24، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسكريبت_ايسكتر_AES` | `pyscrypt.aesctr.AES` | دالة |
| `بيسكريبت_ايسكتر_AES_كاونتير_نمط_من_وبيراتيون` | `pyscrypt.aesctr.AESCounterModeOfOperation` | دالة |
| `بيسكريبت_ايسكتر_AES_كاونتير_نمط_من_وبيراتيون_ديكريبت` | `pyscrypt.aesctr.AESCounterModeOfOperation.decrypt` | دالة |
| `بيسكريبت_ايسكتر_AES_كاونتير_نمط_من_وبيراتيون_ينكريبت` | `pyscrypt.aesctr.AESCounterModeOfOperation.encrypt` | دالة |
| `بيسكريبت_ايسكتر_AES_ينكريبت` | `pyscrypt.aesctr.AES.encrypt` | دالة |
| `بيسكريبت_ايسكتر_تشارس_إلى_بايتات` | `pyscrypt.aesctr.chars_to_bytes` | دالة |
| `بيسكريبت_ايسكتر_جلب_بيت` | `pyscrypt.aesctr.get_byte` | دالة |
| `بيسكريبت_ايسكتر_كومباكت_كلمة` | `pyscrypt.aesctr.compact_word` | دالة |
| `بيسكريبت_ملف_تشيك_بايتات` | `pyscrypt.file.check_bytes` | دالة |
| `بيسكريبت_ملف_جلب_بيت` | `pyscrypt.file.get_byte` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف` | `pyscrypt.file.ScryptFile` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_أغلق` | `pyscrypt.file.ScryptFile.close` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_اقرأ` | `pyscrypt.file.ScryptFile.read` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_اكتب` | `pyscrypt.file.ScryptFile.write` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_ريدلين` | `pyscrypt.file.ScryptFile.readline` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_ريدلينيس` | `pyscrypt.file.ScryptFile.readlines` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_فلوش` | `pyscrypt.file.ScryptFile.flush` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_فيريفي_ملف` | `pyscrypt.file.ScryptFile.verify_file` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_فيلينو` | `pyscrypt.file.ScryptFile.fileno` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_فيناليز` | `pyscrypt.file.ScryptFile.finalize` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_وريتيلينيس` | `pyscrypt.file.ScryptFile.writelines` | دالة |
| `بيسكريبت_ملف_سكريبت_ملف_يساتي` | `pyscrypt.file.ScryptFile.isatty` | دالة |
| `بيسكريبت_ملف_هل_نص` | `pyscrypt.file.is_string` | دالة |
| `بيسكريبت_ملف_ينفاليد_سكريبت_ملف_فورمات` | `pyscrypt.file.InvalidScryptFileFormat` | دالة |
| `بيسكريبت_ملف_BLOCK_SIZE` | `pyscrypt.file.BLOCK_SIZE` | ثابت |
| `بيسكريبت_ملف_CHR0` | `pyscrypt.file.CHR0` | ثابت |
| `بيسكريبت_ملف_MODE_READ` | `pyscrypt.file.MODE_READ` | ثابت |
| `بيسكريبت_ملف_MODE_WRITE` | `pyscrypt.file.MODE_WRITE` | ثابت |
| `بيسكريبت_ملف_سكريبت_ملف_MODE_READ` | `pyscrypt.file.ScryptFile.MODE_READ` | ثابت |
| `بيسكريبت_ملف_سكريبت_ملف_MODE_WRITE` | `pyscrypt.file.ScryptFile.MODE_WRITE` | ثابت |
