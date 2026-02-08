# دليل رفع المشروع على GitHub

## 📋 الخطوات

### 1. تهيئة Git Repository

```bash
# في مجلد المشروع
cd "c:\Projects\antalya çıçık"

# تهيئة Git (إذا لم يكن مهيئاً)
git init

# إضافة جميع الملفات
git add .

# أول commit
git commit -m "Initial commit: Flower shop management system"
```

### 2. إنشاء Repository على GitHub

1. اذهب إلى [github.com](https://github.com)
2. اضغط على **"New repository"** أو **"+"** → **"New repository"**
3. املأ المعلومات:
   - **Repository name**: `antalya-cicik` (أو أي اسم تريده)
   - **Description**: `نظام إدارة محل الزهور - Flower Shop Management System`
   - **Public** أو **Private** (حسب رغبتك)
   - ✅ **لا تختر** "Add a README file" (لأن لدينا واحد بالفعل)
   - ✅ **لا تختر** "Add .gitignore" (لأن لدينا واحد بالفعل)
4. اضغط **"Create repository"**

### 3. ربط المشروع المحلي بـ GitHub

بعد إنشاء الـ repository، ستظهر لك تعليمات. استخدم هذه الأوامر:

```bash
# استبدل YOUR_USERNAME باسم المستخدم الخاص بك
git remote add origin https://github.com/YOUR_USERNAME/antalya-cicik.git

# تأكد من أنك على branch main
git branch -M main

# رفع الملفات
git push -u origin main
```

### 4. التحقق

1. افتح صفحة الـ repository على GitHub
2. يجب أن ترى جميع الملفات
3. ملف `README.md` سيظهر تلقائياً في الصفحة الرئيسية

---

## 🔐 ملاحظات أمنية مهمة

### ✅ تم استبعاد هذه الملفات من Git:

- ✅ `data/` - مجلد قاعدة البيانات
- ✅ `*.sqlite` - ملفات قاعدة البيانات
- ✅ `.venv/` - البيئة الافتراضية
- ✅ `__pycache__/` - ملفات Python المؤقتة
- ✅ `.env` - ملفات المتغيرات البيئية

### ⚠️ تذكير مهم:

**لا تقم برفع:**
- قاعدة البيانات (`flower_shop.sqlite`)
- ملفات تحتوي على كلمات مرور
- مفاتيح API أو SECRET_KEY

**الملف `.gitignore` يحمي من رفع هذه الملفات تلقائياً**

---

## 🔄 تحديث المشروع لاحقاً

عند إجراء تعديلات جديدة:

```bash
# إضافة التعديلات
git add .

# Commit مع رسالة وصفية
git commit -m "وصف التعديلات"

# رفع على GitHub
git push
```

### أمثلة على رسائل Commit جيدة:

```bash
git commit -m "Add product deletion feature"
git commit -m "Update README with deployment instructions"
git commit -m "Fix: Resolve stock calculation bug"
git commit -m "Improve: Enhance UI responsiveness"
```

---

## 📦 استنساخ المشروع على جهاز آخر

```bash
# استنساخ المشروع
git clone https://github.com/YOUR_USERNAME/antalya-cicik.git
cd antalya-cicik

# تثبيت المكتبات
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt

# تهيئة قاعدة البيانات
python init_db.py

# تشغيل التطبيق
python app.py
```

---

## 🌐 النشر على PythonAnywhere من GitHub

بعد رفع المشروع على GitHub، يمكنك نشره على PythonAnywhere بسهولة:

```bash
# في Bash Console على PythonAnywhere
git clone https://github.com/YOUR_USERNAME/antalya-cicik.git
cd antalya-cicik
pip3 install --user -r requirements.txt
python3 init_db.py
```

ثم اتبع باقي خطوات النشر في [`PYTHONANYWHERE_DEPLOYMENT.md`](PYTHONANYWHERE_DEPLOYMENT.md)

---

## ✅ قائمة التحقق النهائية

قبل الرفع على GitHub، تأكد من:

- [x] ملف `README.md` شامل ومحدث
- [x] ملف `.gitignore` يستبعد الملفات الحساسة
- [x] ملف `requirements.txt` يحتوي على جميع المكتبات
- [x] لا توجد كلمات مرور أو مفاتيح سرية في الكود
- [x] الكود يعمل بدون أخطاء
- [x] التعليقات واضحة (إن وجدت)

---

**🎉 مبروك! مشروعك الآن على GitHub!**
