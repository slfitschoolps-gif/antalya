# دليل النشر على PythonAnywhere 🚀

دليل شامل لرفع تطبيق إدارة محل الزهور على منصة PythonAnywhere

---

## 📋 المتطلبات الأولية

- حساب مجاني على [PythonAnywhere](https://www.pythonanywhere.com)
- ملفات المشروع جاهزة
- معرفة أساسية بـ Git (اختياري)

---

## 🎯 الخطوة 1: إنشاء حساب PythonAnywhere

1. اذهب إلى [www.pythonanywhere.com](https://www.pythonanywhere.com)
2. انقر على **"Start running Python online in less than a minute!"**
3. اختر **Beginner Account** (مجاني)
4. أكمل التسجيل

---

## 📤 الخطوة 2: رفع الملفات

### الطريقة الأولى: استخدام Git (موصى بها)

1. افتح **Bash Console** من لوحة التحكم
2. استنسخ المشروع:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git antalya-cicik
   cd antalya-cicik
   ```

### الطريقة الثانية: رفع يدوي

1. افتح **Files** من القائمة
2. انتقل إلى `/home/YOUR_USERNAME/`
3. أنشئ مجلد جديد: `antalya-cicik`
4. ارفع جميع ملفات المشروع:
   - `app.py`
   - `requirements.txt`
   - `wsgi_configuration.py`
   - `init_db.py`
   - مجلد `templates/`
   - مجلد `static/`
   - جميع الملفات الأخرى

---

## 🔧 الخطوة 3: تثبيت المكتبات

1. افتح **Bash Console**
2. انتقل إلى مجلد المشروع:
   ```bash
   cd ~/antalya-cicik
   ```
3. ثبّت المكتبات المطلوبة:
   ```bash
   pip3 install --user -r requirements.txt
   ```

---

## 🌐 الخطوة 4: إنشاء Web App

1. اذهب إلى تبويب **Web**
2. انقر على **"Add a new web app"**
3. اختر **"Manual configuration"**
4. اختر **Python 3.10** (أو أحدث)
5. انقر **Next**

---

## ⚙️ الخطوة 5: تكوين WSGI

1. في صفحة Web، انزل إلى قسم **Code**
2. انقر على رابط ملف WSGI (مثل: `/var/www/YOUR_USERNAME_pythonanywhere_com_wsgi.py`)
3. **احذف** كل المحتوى الموجود
4. افتح ملف `wsgi_configuration.py` من مشروعك
5. **انسخ** محتواه بالكامل
6. **الصق** في ملف WSGI
7. **عدّل** المسارات:
   ```python
   project_home = '/home/YOUR_USERNAME/antalya-cicik'
   ```
   استبدل `YOUR_USERNAME` باسم المستخدم الخاص بك
8. **عدّل** SECRET_KEY:
   ```python
   os.environ['SECRET_KEY'] = 'اكتب-هنا-نص-عشوائي-طويل-ومعقد'
   ```
9. احفظ الملف

---

## 🗄️ الخطوة 6: تهيئة قاعدة البيانات

1. افتح **Bash Console** جديد
2. انتقل إلى مجلد المشروع:
   ```bash
   cd ~/antalya-cicik
   ```
3. شغّل سكريبت التهيئة:
   ```bash
   python3 init_db.py
   ```
4. يجب أن ترى رسالة نجاح ✅

---

## 🎨 الخطوة 7: تكوين الملفات الثابتة (Static Files)

1. ارجع إلى تبويب **Web**
2. انزل إلى قسم **Static files**
3. أضف مسار جديد:
   - **URL:** `/static/`
   - **Directory:** `/home/YOUR_USERNAME/antalya-cicik/static/`
   
   استبدل `YOUR_USERNAME` باسم المستخدم الخاص بك

---

## 🚀 الخطوة 8: تشغيل الموقع

1. في أعلى صفحة **Web**، انقر على الزر الأخضر **"Reload YOUR_USERNAME.pythonanywhere.com"**
2. انتظر بضع ثوانٍ
3. انقر على رابط موقعك: `https://YOUR_USERNAME.pythonanywhere.com`

---

## 🔐 تسجيل الدخول الأول

استخدم البيانات الافتراضية:
- **اسم المستخدم:** `admin`
- **كلمة المرور:** `admin123`

> ⚠️ **مهم جداً:** غيّر كلمة المرور فوراً بعد أول تسجيل دخول!

---

## 🐛 حل المشاكل الشائعة

### المشكلة: الموقع لا يعمل (Error 500)

**الحل:**
1. اذهب إلى تبويب **Web**
2. انقر على **"Error log"**
3. اقرأ آخر الأخطاء
4. تأكد من:
   - المسارات في ملف WSGI صحيحة
   - تم تثبيت جميع المكتبات
   - ملف `app.py` موجود

### المشكلة: الصور والـ CSS لا تظهر

**الحل:**
1. تأكد من تكوين Static Files صحيح
2. تحقق من المسار: `/home/YOUR_USERNAME/antalya-cicik/static/`
3. اضغط **Reload** للموقع

### المشكلة: قاعدة البيانات فارغة

**الحل:**
1. شغّل `python3 init_db.py` مرة أخرى
2. تأكد من وجود مجلد `data/` في المشروع
3. تحقق من الصلاحيات

### المشكلة: ImportError أو ModuleNotFoundError

**الحل:**
```bash
cd ~/antalya-cicik
pip3 install --user -r requirements.txt
```

---

## 🔄 تحديث الموقع

عند إجراء تعديلات على الكود:

### إذا كنت تستخدم Git:
```bash
cd ~/antalya-cicik
git pull origin main
```

### بعد أي تعديل:
1. اذهب إلى تبويب **Web**
2. اضغط **Reload**

---

## 📊 مراقبة الموقع

- **Error log:** لمشاهدة الأخطاء
- **Server log:** لمشاهدة الطلبات
- **Access log:** لمشاهدة الزوار

كل هذه السجلات موجودة في تبويب **Web**

---

## 💡 نصائح مهمة

1. **النسخ الاحتياطي:** احفظ نسخة من قاعدة البيانات بانتظام
   ```bash
   cp ~/antalya-cicik/data/flower_shop.sqlite ~/backup_$(date +%Y%m%d).sqlite
   ```

2. **الأمان:** 
   - غيّر `SECRET_KEY` إلى قيمة عشوائية قوية
   - غيّر كلمة مرور المسؤول
   - لا تشارك بيانات الدخول

3. **الحساب المجاني:**
   - يدعم تطبيق واحد
   - يجب تسجيل الدخول كل 3 أشهر لتجنب الحذف
   - مساحة محدودة للملفات

4. **الترقية:** للحصول على:
   - نطاق مخصص (domain)
   - مساحة أكبر
   - أداء أفضل
   
   يمكنك الترقية إلى حساب مدفوع

---

## 📞 الدعم

- **وثائق PythonAnywhere:** [help.pythonanywhere.com](https://help.pythonanywhere.com)
- **المنتدى:** [www.pythonanywhere.com/forums](https://www.pythonanywhere.com/forums)

---

## ✅ قائمة التحقق النهائية

- [ ] تم إنشاء حساب PythonAnywhere
- [ ] تم رفع جميع ملفات المشروع
- [ ] تم تثبيت المكتبات من requirements.txt
- [ ] تم إنشاء Web App
- [ ] تم تكوين ملف WSGI بشكل صحيح
- [ ] تم تعديل المسارات في WSGI
- [ ] تم تعيين SECRET_KEY
- [ ] تم تشغيل init_db.py
- [ ] تم تكوين Static Files
- [ ] تم الضغط على Reload
- [ ] الموقع يعمل بنجاح ✨
- [ ] تم تغيير كلمة مرور admin

---

**🎉 مبروك! موقعك الآن على الإنترنت!**
