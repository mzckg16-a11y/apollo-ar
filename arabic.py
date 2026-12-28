#!/usr/bin/env python3
# Arabic translation for Apollo Save Tool (GPL-3.0, original by bucanero)
import re, shutil, unicodedata as u
T={"Back": "رجوع", "Details": "تفاصيل", "Refresh": "تحديث", "Select": "اختيار", "Exit": "خروج", "Search": "بحث", "HDD Saves": "حفظات الجهاز", "USB Saves": "حفظات الفلاشة", "Trophies": "الكؤوس", "User Tools": "أدوات المستخدم", "Online Database": "حفظات الإنترنت", "PS1 Virtual Memory Card": "ذاكرة PS1", "PS2 Virtual Memory Card": "ذاكرة PS2", "About": "حول", "Options": "خيارات", "Saves": "الحفظات", "Games": "الألعاب", "Tools": "أدوات", "Settings": "الإعدادات", "Cheats": "الأكواد", "Hex Editor": "محرر Hex", "No save-games found": "لا توجد حفظات", "Exit to XMB?": "الخروج للقائمة الرئيسية؟", "Overwrite?": "استبدال؟", "OK": "موافق", "Cancel": "إلغاء", "Filter": "تصفية", "Open": "فتح", "Downloading...": "جاري التحميل...", "Uploading...": "جاري الرفع...", "View Save Details": "تفاصيل الحفظ", "File Backup": "نسخ احتياطي", "Copy save game to USB": "نسخ الحفظ للفلاشة", "Copy Save to USB": "نسخ للفلاشة", "Copy save game to HDD": "نسخ الحفظ للجهاز", "Delete save game": "حذف الحفظ", "Delete Save Game": "حذف الحفظ", "Export Zip to USB": "تصدير Zip للفلاشة", "Export Zip to HDD": "تصدير Zip للجهاز", "Change Account ID": "تغيير معرف الحساب", "Remove Console ID": "إزالة معرف الجهاز", "Remove copy protection": "إزالة حماية النسخ", "Apply Changes & Resign": "تطبيق التغييرات", "Apply Changes": "تطبيق", "Download to USB": "تحميل للفلاشة", "Download to HDD": "تحميل للجهاز", "Export Licenses": "تصدير التراخيص", "Import Licenses": "استيراد التراخيص", "Activate PS3 Account": "تفعيل حساب PS3", "Export Trophies": "تصدير الكؤوس", "Import Trophies": "استيراد الكؤوس", "Copy all Saves to USB": "نسخ كل الحفظات للفلاشة", "Copy all Saves to HDD": "نسخ كل الحفظات للجهاز", "Bulk Save Management": "إدارة كل الحفظات", "Memory Card Management": "إدارة بطاقة الذاكرة", "Start local Web Server": "تشغيل خادم الويب", "Background Music": "موسيقى الخلفية", "Menu Animations": "حركة القوائم", "Sort Saves": "ترتيب الحفظات", "USB Saves Source": "مصدر حفظات الفلاشة", "Version Update Check": "التحقق من التحديثات", "Update Application Data": "تحديث بيانات البرنامج", "Clear Local Cache": "مسح الملفات المؤقتة", "Enable Debug Log": "سجل الأخطاء", "FTP Server": "خادم FTP", "Disabled": "متوقف", "by Name": "بالاسم", "by Type": "بالنوع", "by Title ID": "بمعرف اللعبة", "Saves copied to USB": "تم النسخ للفلاشة", "Saves copied to HDD": "تم النسخ للجهاز", "Download error!": "فشل التحميل!", "Error! Export folder is not available:": "خطأ! مجلد التصدير غير متوفر:", "Error downloading save game from:": "خطأ في تحميل الحفظ من:", "Error extracting save game!": "خطأ في استخراج الحفظ!", "Save game already exists in:": "الحفظ موجود من قبل في:", "Error creating save game folder!": "خطأ في إنشاء مجلد الحفظ!", "Save game successfully downloaded to:": "تم تحميل الحفظ إلى:", "Error! Can't export save game to:": "خطأ! تعذر تصدير الحفظ إلى:", "Zip file successfully saved to:": "تم حفظ ملف Zip في:", "Files successfully copied to:": "تم نسخ الملفات إلى:", "Copying all saves...": "جاري نسخ كل الحفظات...", "Save-game %s already exists! Overwrite?": "الحفظ %s موجود! استبدال؟", "Error! Save-game %s already exists": "خطأ! الحفظ %s موجود من قبل", "Save-game %s copied to HDD": "تم نسخ الحفظ %s للجهاز", "Error! Failed to copy Save-game %s": "خطأ! فشل نسخ الحفظ %s", "Press OK to stop the Server.": "اضغط موافق لإيقاف الخادم", "Web Server listening on:": "خادم الويب يعمل على:", "Error starting Web Server!": "خطأ في تشغيل خادم الويب!", "All files extracted to:": "تم استخراج الملفات إلى:", "Error: %s couldn't be extracted": "خطأ: تعذر استخراج %s", "Licenses successfully saved to:": "تم حفظ التراخيص في:", "Files successfully saved to:": "تم حفظ الملفات في:", "Error! Failed to export Trophies to Zip": "خطأ! فشل تصدير الكؤوس إلى Zip", "Trophies successfully saved to:": "تم حفظ الكؤوس في:", "Error! Trophy folder is not available:": "خطأ! مجلد الكؤوس غير متوفر:", "Trophy successfully copied to:": "تم نسخ الكأس إلى:", "Exporting all VMC saves...": "جاري تصدير حفظات VMC...", "Saves exported to:": "تم تصدير الحفظات إلى:", "Save successfully exported to:": "تم تصدير الحفظ إلى:", "Error exporting save:": "خطأ في تصدير الحفظ:", "File successfully resigned!": "تم إعادة توقيع الملف!", "Error! The account already has an act.dat": "خطأ! الحساب لديه act.dat", "Error! Folder is not available:": "خطأ! المجلد غير متوفر:", "Enter the Account ID": "أدخل معرف الحساب", "Error! Account ID is not valid": "خطأ! معرف الحساب غير صالح", "Error! Fake Account could not be assigned to xRegistry.sys": "خطأ! تعذر تسجيل الحساب الوهمي في xRegistry.sys", "Error! Account could not be activated!": "خطأ! تعذر تفعيل الحساب!", "A system reboot is required": "يلزم إعادة تشغيل الجهاز", "Account successfully activated!": "تم تفعيل الحساب!", "File successfully saved to:": "تم حفظ الملف في:", "Error! Failed to export .%s file": "خطأ! فشل تصدير ملف .%s", "Error! Failed to convert save file": "خطأ! فشل تحويل الحفظ", "File successfully imported to:": "تم استيراد الملف إلى:", "Error! Failed to import PS2 memory card": "خطأ! فشل استيراد ذاكرة PS2", "Error! Failed to export PS2 memory card": "خطأ! فشل تصدير ذاكرة PS2", "Encrypting PS2 CONFIG...": "جاري تشفير PS2 CONFIG...", "Encrypting PS2 ISO...": "جاري تشفير PS2 ISO...", "Decrypting PS2 BIN.ENC...": "جاري فك تشفير PS2 BIN.ENC...", "Copying trophies...": "جاري نسخ الكؤوس...", "Trophy Sets copied to:": "تم نسخ الكؤوس إلى:", "Error! Import folder is not available:": "خطأ! مجلد الاستيراد غير متوفر:", "Error! Account changes couldn't be applied": "خطأ! تعذر تغيير الحساب", "Error! Cheat codes couldn't be applied": "خطأ! تعذر تطبيق الأكواد", "Error! Save %s couldn't be resigned": "خطأ! تعذر توقيع الحفظ %s", "Save %s successfully modified!": "تم تعديل الحفظ %s", "Resigning all saves...": "جاري توقيع كل الحفظات...", "Error: %d Saves couldn't be resigned": "خطأ: تعذر توقيع %d من الحفظات", "All saves successfully resigned!": "تم توقيع كل الحفظات!", "Error! Trophy changes couldn't be applied": "خطأ! تعذر تعديل الكؤوس", "Error! Trophy %s couldn't be resigned": "خطأ! تعذر توقيع الكأس %s", "Trophy %s successfully modified!": "تم تعديل الكأس %s", "Schedule Database rebuild on next boot?": "إعادة بناء قاعدة البيانات عند التشغيل القادم؟", "File was not decrypted:": "لم يتم فك تشفير الملف:", "Save-game is not encrypted:": "الحفظ غير مشفر:", "File successfully decrypted to:": "تم فك تشفير الملف إلى:", "Error! File %s couldn't be decrypted": "خطأ! تعذر فك تشفير %s", "Error! Can't find decrypted save-game file:": "خطأ! لا يوجد الحفظ المفكوك:", "File was not encrypted:": "لم يتم تشفير الملف:", "File successfully encrypted to:": "تم تشفير الملف إلى:", "Error! File %s couldn't be encrypted": "خطأ! تعذر تشفير %s", "Download URL": "رابط التحميل", "File successfully downloaded to:": "تم تحميل الملف إلى:", "Error! File couldn't be downloaded": "خطأ! تعذر تحميل الملف", "Do you want to delete %s?": "هل تريد حذف %s؟", "Save successfully deleted:": "تم حذف الحفظ:", "Error! Couldn't delete save:": "خطأ! تعذر حذف الحفظ:", "Do you want to upload %s?": "هل تريد رفع %s؟", "Save successfully uploaded:": "تم رفع الحفظ:", "Error! Couldn't upload save:": "خطأ! تعذر رفع الحفظ:", "Do you want to upload the selected saves to FTP?": "رفع الحفظات المحددة إلى FTP؟", "Saves uploaded to FTP": "تم رفع الحفظات إلى FTP", "Memory card successfully imported to:": "تم استيراد بطاقة الذاكرة إلى:", "Error importing memory card:": "خطأ في استيراد بطاقة الذاكرة:", "Memory card successfully exported to:": "تم تصدير بطاقة الذاكرة إلى:", "Error exporting memory card:": "خطأ في تصدير بطاقة الذاكرة:", "Successfully imported to VMC:": "تم الاستيراد إلى VMC:", "Error importing save:": "خطأ في استيراد الحفظ:", "Memory card successfully resigned:": "تم توقيع بطاقة الذاكرة:", "Error resigning memory card:": "خطأ في توقيع بطاقة الذاكرة:", "Save successfully imported:": "تم استيراد الحفظ:", "Error! Couldn't import save:": "خطأ! تعذر استيراد الحفظ:", "View Code": "عرض الكود", "Value Down": "إنقاص", "Value Up": "زيادة", "Console details:": "معلومات الجهاز:", "Target File:": "الملف المستهدف:", "Trophy-Sets": "مجموعات الكؤوس", "PS1 Saves": "حفظات PS1", "PS2 Saves": "حفظات PS2", "Patch view": "عرض التعديل", "No data found in folder:": "لا توجد بيانات في المجلد:", "Save changes to %s?": "حفظ التغييرات في %s؟", "Search bytes (hex)": "بحث عن بايتات hex", "Failed to load:": "فشل فتح:", "Upload save backup to FTP": "رفع نسخة الحفظ إلى FTP", "Export save game to Zip": "تصدير الحفظ إلى Zip", "Decrypt save game files": "فك تشفير ملفات الحفظ", "Import decrypted save files": "استيراد ملفات مفكوكة", "Hex Edit save game files": "تعديل ملفات الحفظ Hex", "SFO Patches": "تعديلات SFO", "Change Region Title ID": "تغيير منطقة معرف اللعبة", "Virtual Memory Card": "بطاقة ذاكرة افتراضية", "Resign Memory Card": "توقيع بطاقة الذاكرة", "Export Memory Card to .VM1": "تصدير الذاكرة إلى .VM1", "Import .VM1 file to": "استيراد ملف .VM1 إلى", "View Raw Patch File": "عرض ملف التعديل الأصلي", "Apply Changes & Resign Trophy Set": "تطبيق وإعادة توقيع الكؤوس", "Backup Trophy Set to USB": "نسخ احتياطي للكؤوس إلى USB", "Copy Trophy to USB": "نسخ الكأس إلى USB", "Export Trophy Set to Zip": "تصدير الكؤوس إلى Zip", "Save .Zip to USB": "حفظ .Zip إلى USB", "Save Game Backup": "نسخ احتياطي للحفظ", "Export save game to .MCS format": "تصدير الحفظ بصيغة .MCS", "Copy .MCS Save to USB": "نسخ .MCS إلى USB", "Copy .MCS Save to HDD": "نسخ .MCS إلى الجهاز", "Export save game to .PSV format": "تصدير الحفظ بصيغة .PSV", "Copy .PSV Save to USB": "نسخ .PSV إلى USB", "Copy .PSV Save to HDD": "نسخ .PSV إلى الجهاز", "Export save game to .PSX format": "تصدير الحفظ بصيغة .PSX", "Copy .PSX Save to USB": "نسخ .PSX إلى USB", "Copy .PSX Save to HDD": "نسخ .PSX إلى الجهاز", "Export save game to .PSU format": "تصدير الحفظ بصيغة .PSU", "Export .PSU save to USB": "تصدير .PSU إلى USB", "Export .PSU save to HDD": "تصدير .PSU إلى الجهاز", "Export .PSV save to USB": "تصدير .PSV إلى USB", "Export .PSV save to HDD": "تصدير .PSV إلى الجهاز", "PS2 Classics: Import & Encrypt ISOs": "ألعاب PS2: استيراد وتشفير ISO", "Import PS2 raw memory cards": "استيراد بطاقات PS2 الخام", "Convert PS1 saves to .PSV format": "تحويل حفظات PS1 إلى .PSV", "Convert PS2 saves to .PSV format": "تحويل حفظات PS2 إلى .PSV", "Convert/Resign .PSV saves": "تحويل وتوقيع حفظات .PSV", "PS2 Classics: Export & Decrypt BIN.ENC images": "ألعاب PS2: تصدير وفك BIN.ENC", "Export /dev_flash2": "تصدير /dev_flash2", "Backup /dev_flash2 to USB": "نسخ /dev_flash2 إلى USB", "Save dev_flash2.zip to USB": "حفظ dev_flash2.zip إلى USB", "Extract Archives (RAR, Zip, 7z)": "استخراج الملفات المضغوطة (RAR, Zip, 7z)", "Network Tools (Downloader, Web Server)": "أدوات الشبكة: التحميل وخادم الويب", "Encrypt: ": "تشفير: ", "Decrypt: ": "فك تشفير: ", "Save .ISO to USB": "حفظ .ISO إلى USB", "Save .ISO to HDD": "حفظ .ISO إلى الجهاز", "Import '%s' to .VM2 (HDD)": "استيراد '%s' إلى .VM2", "Extract:": "استخراج:", "Backup All Licenses to .Zip": "نسخ كل التراخيص إلى .Zip", "Export All Licenses as .RAPs": "تصدير كل التراخيص RAP", "Save .RAPs to USB": "حفظ ملفات RAP إلى USB", "Save .RAPs to HDD": "حفظ ملفات RAP إلى الجهاز", "Import All .RAPs as .RIF Licenses": "استيراد كل ملفات RAP كتراخيص RIF", "Save .RAP to USB": "حفظ .RAP إلى USB", "Save .RAP to HDD": "حفظ .RAP إلى الجهاز", "Export Save to .MCS format - USB": "تصدير بصيغة .MCS إلى USB", "Export Save to .PSU format - USB": "تصدير بصيغة .PSU إلى USB", "Resign .PSV Save": "توقيع حفظ .PSV", "Activate PS3 Account (act.dat)": "تفعيل حساب PS3 (act.dat)", "URL link Downloader (http, https, ftp, ftps)": "تحميل من رابط (http, https, ftp, ftps)", "Local Web Server (full system access)": "خادم ويب محلي (وصول كامل)", "Resign & Unlock all Saves": "توقيع وفتح كل الحفظات", "Resign & Unlock selected Saves": "توقيع وفتح الحفظات المحددة", "Copy Saves to USB": "نسخ الحفظات إلى USB", "Copy selected Saves to USB": "نسخ المحدد إلى USB", "Upload selected Saves to FTP": "رفع المحدد إلى FTP", "Copy selected Saves to HDD": "نسخ المحدد إلى الجهاز", "Export selected Saves to USB": "تصدير المحدد إلى USB", "Export all Saves to USB": "تصدير كل الحفظات إلى USB", "Import Saves to Virtual Card": "استيراد الحفظات للبطاقة الافتراضية", "Export Memory Card to .VM2 format": "تصدير الذاكرة بصيغة .VM2", "Save .VM2 Memory Card to USB": "حفظ بطاقة .VM2 إلى USB", "Save .VM2 Memory Card to HDD": "حفظ بطاقة .VM2 إلى الجهاز", "Export Memory Card to .VMC format (No ECC)": "تصدير الذاكرة بصيغة .VMC بدون ECC", "Save .VMC Memory Card to USB": "حفظ بطاقة .VMC إلى USB", "Import a .VM2 file to Memory Card": "استيراد ملف .VM2 إلى البطاقة", "Backup selected Trophies to USB": "نسخ الكؤوس المحددة إلى USB", "Save Trophies to USB": "حفظ الكؤوس إلى USB", "Backup All Trophies to USB": "نسخ كل الكؤوس إلى USB", "Export All Trophies to .Zip": "تصدير كل الكؤوس إلى .Zip", "Online DB": "حفظات الإنترنت", "Auto-detect": "تلقائي", "Fake USB": "فلاشة وهمية", "Set User FTP Server URL": "تعيين رابط خادم FTP", "Online Saves Server": "خادم الحفظات", "Change Online Database URL": "تغيير رابط قاعدة الإنترنت", "Update Account & Console IDs": "تحديث معرف الحساب والجهاز", "Enter the Online Database URL": "أدخل رابط قاعدة الإنترنت", "Online database URL changed to:": "تم تغيير رابط القاعدة إلى:", "Enter the FTP server URL": "أدخل رابط خادم FTP", "FTP server URL changed to:": "تم تغيير رابط FTP إلى:", "Check debug logs for more information": "راجع سجل الأخطاء للمزيد", "Error! Couldn't connect to FTP server": "خطأ! تعذر الاتصال بخادم FTP", "Local cache folder cleaned:": "تم مسح المجلد المؤقت:", "Successfully installed local application data": "تم تثبيت بيانات البرنامج", "New version available! Download update?": "يوجد إصدار جديد! تحميل؟", "Update downloaded to:": "تم تحميل التحديث إلى:", "Debug Logging Disabled": "تم إيقاف سجل الأخطاء", "Debug Logging Enabled!": "تم تشغيل سجل الأخطاء!", "User IDs Updated!": "تم تحديث معرفات المستخدم!", "Extracting files...": "جاري الاستخراج...", "DC Virtual Memory Card": "بطاقة ذاكرة DC", "Dreamcast Saves": "حفظات Dreamcast", "Export save game to .DCI format": "تصدير الحفظ بصيغة .DCI", "Copy .DCI Save to USB": "نسخ .DCI إلى USB", "Copy .DCI Save to HDD": "نسخ .DCI إلى الجهاز", "Export save game to .VMI/.VMS format": "تصدير بصيغة .VMI/.VMS", "Copy .VMI/.VMS Save to USB": "نسخ .VMI/.VMS إلى USB", "Copy .VMI/.VMS Save to HDD": "نسخ .VMI/.VMS إلى الجهاز", "Export Memory Card to raw .BIN": "تصدير الذاكرة بصيغة .BIN", "Export Memory Card to Nexus .DCM": "تصدير الذاكرة بصيغة Nexus .DCM", "Error! Couldn't save changes to:": "خطأ! تعذر حفظ التغييرات في:", "LAN Save Sharing: Connect to a host": "مشاركة الشبكة: الاتصال بجهاز", "LAN Save Sharing: Start host mode": "مشاركة الشبكة: بدء الاستضافة", "Sharing saves on the LAN.": "جاري مشاركة الحفظات على الشبكة", "Host IP:": "عنوان IP للمضيف:", "Other Apollo apps can now connect to this system.": "يمكن للأجهزة الأخرى الاتصال بهذا الجهاز", "Select a host": "اختر المضيف", "Enter host IP manually": "إدخال IP يدويا", "Enter the host's IP address": "أدخل IP المضيف", "Error! Invalid IP address:": "خطأ! عنوان IP غير صالح:", "Error! The host isn't answering:": "خطأ! المضيف لا يستجيب:", "Error! No network connection": "خطأ! لا يوجد اتصال بالشبكة", "Copy Save to HDD (Fake USB)": "نسخ الحفظ إلى الفلاشة الوهمية", "Upload all Saves to FTP": "رفع كل الحفظات إلى FTP"}
def forms(c):
    r={}
    for k in ('ISOLATED','FINAL','INITIAL','MEDIAL'):
        try: r[k]=u.lookup(u.name(c)+' '+k+' FORM')
        except KeyError: pass
    return r
def shape(s):
    o=[];i=0;prev=False
    while i<len(s):
        c=s[i]; f=forms(c) if '\u0621'<=c<='\u064a' else {}
        if c=='ل' and i+1<len(s) and s[i+1] in 'اأإآ':
            n={'ا':'','أ':' WITH HAMZA ABOVE','إ':' WITH HAMZA BELOW','آ':' WITH MADDA ABOVE'}[s[i+1]]
            o.append(u.lookup('ARABIC LIGATURE LAM WITH ALEF%s %s FORM'%(n,'FINAL' if prev else 'ISOLATED')));prev=False;i+=2;continue
        if not f: o.append(c);prev=False;i+=1;continue
        nxt=i+1<len(s) and '\u0621'<s[i+1]<='\u064a' and 'FINAL' in forms(s[i+1])
        join=nxt and 'INITIAL' in f
        k=('MEDIAL' if join else 'FINAL') if prev and 'FINAL' in f else ('INITIAL' if join else 'ISOLATED')
        o.append(f.get(k,c));prev=join;i+=1
    return ''.join(o)
def visual(s):
    tail = s[len(s.rstrip(' ')):]
    s = shape(s.rstrip(' ')).translate(str.maketrans('()', ')('))
    run = r"['./]*[A-Za-z0-9%][A-Za-z0-9%_./\-']*"
    parts = re.findall(run + r'(?: ' + run + r')*|.', s)
    return ''.join(parts[::-1]) + tail

def edit(path, old, new):
    s = open(path, encoding='utf-8').read()
    assert old in s, 'not found in %s: %s' % (path, old[:40])
    open(path, 'w', encoding='utf-8').write(s.replace(old, new))

C = 'source/ttf_fonts.c'
s = open(C).read()
if 'face[5]' not in s:
    s = s.replace('static FT_Face face[4];', 'static FT_Face face[5];').replace('f_face[4] = {0, 0, 0, 0};', 'f_face[5] = {0, 0, 0, 0, 0};')
    s, a = re.subn(r'( *)if\(f_face\[3\]\) FT_Set_Pixel_Sizes\(face\[3\], ([^;]*)\);',
        lambda m: m.group(0) + '\n' + m.group(1) + 'if(f_face[4]) FT_Set_Pixel_Sizes(face[4], ' + ', '.join('(%s)*9/8' % v.strip() for v in m.group(2).split(',')) + ');', s)
    s, b = re.subn(r'else if\(f_face\[3\] && \(index = FT_Get_Char_Index\(face\[3\], (.*?)\)\)!=0\s*&& !FT_Load_Glyph\(face\[3\], index, FT_LOAD_RENDER \)\) slot = face\[3\]->glyph;',
        lambda m: m.group(0) + '\n    else if(f_face[4] && (index = FT_Get_Char_Index(face[4], ' + m.group(1) + '))!=0 && !FT_Load_Glyph(face[4], index, FT_LOAD_RENDER )) slot = face[4]->glyph;', s)
    print('font code edits', a, b)
    assert a and b
    open(C, 'w').write(s)
    line = 'TTFLoadFont(3, "/dev_flash/data/font/SCE-PS3-YG-R-KOR.TTF", NULL, 0);'
    edit('source/main.c', line, line + '\n\tTTFLoadFont(4, APOLLO_DATA_PATH "arabic.ttf", NULL, 0);')

D = 'pkgfiles/USRDIR/DATA/'
shutil.copy('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', D + 'arabic.ttf')
P = D + 'lang_es.po'
t = open(P, encoding='utf-8').read()
have = set(re.findall(r'^msgid "(.*)"$', t, re.M))
new = t.split('\n#:')[0].strip() + '\n\n'
n = 0
for a, b in T.items():
    b = visual(b)
    new += 'msgid "%s"\nmsgstr "%s"\n\n' % (a, b)
    n += 1
missing = have - set(T) - {''}
print('left in English:', missing)
open(P, 'w', encoding='utf-8').write(new)
print('translated', n)
import glob

# system dialogs are drawn by the PS3 with its own font (no Arabic): keep their text English
def english_dialogs():
    call = re.compile(r'\b(show_dialog|show_message|init_progress_bar|osk_dialog_get_text)\s*\(')
    count = 0
    for path in glob.glob('source/*.c'):
        s = open(path, encoding='utf-8', errors='surrogateescape').read()
        spans = []
        for m in call.finditer(s):
            depth, i, quote = 1, m.end(), False
            while depth and i < len(s):
                c = s[i]
                if quote:
                    if c == '\\': i += 1
                    elif c == '"': quote = False
                elif c == '"': quote = True
                elif c == '(': depth += 1
                elif c == ')': depth -= 1
                i += 1
            spans.append((m.end(), i))
        for a, b in reversed(spans):
            part, n = re.subn(r'\b_\(("(?:[^"\\]|\\.)*")\)', r'\1', s[a:b])
            count += n
            s = s[:a] + part + s[b:]
        open(path, 'w', encoding='utf-8', errors='surrogateescape').write(s)
    print('dialog texts kept English:', count)

english_dialogs()

# ---- joined letters and always-Arabic interface ----
def join_and_language():
    main = 'source/main.c'
    s = open(main, encoding='utf-8', errors='surrogateescape').read()
    old = 'snprintf(path, sizeof(path), APOLLO_DATA_PATH "lang_%s.po", get_user_language());'
    if old in s:
        s = s.replace(old, 'snprintf(path, sizeof(path), APOLLO_DATA_PATH "lang_es.po");  /* Arabic, whatever the system language */')
        open(main, 'w', encoding='utf-8', errors='surrogateescape').write(s)

    c = 'source/ttf_fonts.c'
    s = open(c, encoding='utf-8', errors='surrogateescape').read()
    if 'ar_joins' in s:
        return
    # presentation forms that connect to the glyph on their right
    joins = [n for n in range(0xFB50, 0xFF00) if 'FINAL FORM' in u.name(chr(n), '') or 'MEDIAL FORM' in u.name(chr(n), '')]
    table = ('static int ar_joins(u32 c)\n{\n    static const u16 t[] = {%s};\n    unsigned i;\n'
             '    for (i = 0; i < sizeof(t) / sizeof(t[0]); i++) if (t[i] == c) return 1;\n    return 0;\n}\n\n') % ','.join(map(str, joins))
    s = s.replace('int display_ttf_string(', table + 'int display_ttf_string(', 1)

    old = 'u32 cx =(ttf_font_datas[l].width * sw / 32) + 1;'
    assert old in s
    s = s.replace(old, old + '''
        if (ttf_font_datas[l].ttf >= 0xFB50 && ttf_font_datas[l].ttf <= 0xFEFF)
        {   /* Arabic: joined letters touch, the others keep a small gap */
            cx = ttf_font_datas[l].width * sw / 32;
            if (!ar_joins(ttf_font_datas[l].ttf)) cx += 2;
        }''')

    # the glyph cell is 32x32: keep the Arabic face small enough that no letter is cut
    old = 'FT_Set_Pixel_Sizes(face[4], (TTF_UX)*9/8, (TTF_UY)*9/8);'
    assert old in s
    s = s.replace(old, 'FT_Set_Pixel_Sizes(face[4], TTF_UX, TTF_UY + 2);')
    old = 'ttf_font_datas[l].width = slot->bitmap.width;'
    assert old in s
    s = s.replace(old, 'ttf_font_datas[l].width = slot->bitmap.width > 32 ? 32 : slot->bitmap.width;')
    # only the few very wide letters are narrowed to fit the cell
    old = 'int y_correction = TTF_UY - 1 - slot->bitmap_top;'
    assert old in s
    s = s.replace(old, '''if (f_face[4] && slot == face[4]->glyph && slot->bitmap.width > 32) {
                    FT_Set_Pixel_Sizes(face[4], TTF_UX * 32 / slot->bitmap.width - 1, TTF_UY + 2);
                    FT_Load_Glyph(face[4], index, FT_LOAD_RENDER);
                }

                ''' + old)
    open(c, 'w', encoding='utf-8', errors='surrogateescape').write(s)
    print('letters joined, Arabic always on')

join_and_language()
