# 🌸 نظام إدارة محل الزهور | Çiçekçi Dükkanı Yönetim Sistemi

نظام شامل لإدارة محلات الزهور يتضمن إدارة المخزون، المبيعات، الهدر، والتقارير مع لوحة تحكم للمسؤول.

A comprehensive flower shop management system with inventory, sales, waste tracking, reports, and admin panel.

---

## ✨ المميزات | Features

### 📦 إدارة المنتجات | Product Management
- ✅ إضافة وتعديل المنتجات
- ✅ تتبع المخزون الحالي
- ✅ تنبيهات المخزون المنخفض
- ✅ حذف المنتجات (Soft Delete)
- ✅ تحديد الحد الأدنى للمخزون

### 💰 إدارة المبيعات | Sales Management
- ✅ تسجيل المبيعات مع عدة منتجات
- ✅ حساب الإجمالي تلقائياً
- ✅ سجل المبيعات اليومية
- ✅ عرض آخر 50 عملية بيع

### 🗑️ إدارة الهدر | Waste Management
- ✅ تسجيل المنتجات التالفة
- ✅ إضافة ملاحظات للهدر
- ✅ تتبع كمية الهدر اليومية
- ✅ سجل الهدر التفصيلي

### 📊 التقارير | Reports
- ✅ تقارير المبيعات اليومية
- ✅ تقارير الهدر اليومية
- ✅ إحصائيات آخر 30 يوم
- ✅ لوحة معلومات شاملة

### 👥 إدارة المستخدمين | User Management
- ✅ نظام تسجيل دخول آمن
- ✅ لوحة تحكم المسؤول
- ✅ إضافة وتعديل المستخدمين
- ✅ حذف المستخدمين
- ✅ عزل البيانات بين المستخدمين

### 🎨 التصميم | Design
- ✅ واجهة مستخدم عصرية وجميلة
- ✅ ألوان دافئة مستوحاة من الطبيعة
- ✅ تصميم متجاوب (Responsive)
- ✅ رسوم متحركة سلسة
- ✅ دعم اللغة التركية والعربية

---

## 🚀 التثبيت السريع | Quick Installation

### المتطلبات | Requirements
- Python 3.10 أو أحدث
- pip (مدير حزم Python)

### خطوات التثبيت | Installation Steps

#### Windows
```bash
# استنساخ المشروع
git clone https://github.com/YOUR_USERNAME/antalya-cicik.git
cd antalya-cicik

# إنشاء بيئة افتراضية
python -m venv .venv
.venv\Scripts\activate

# تثبيت المكتبات
pip install -r requirements.txt

# تشغيل التطبيق
python app.py
```

#### Linux/Mac
```bash
# استنساخ المشروع
git clone https://github.com/YOUR_USERNAME/antalya-cicik.git
cd antalya-cicik

# إنشاء بيئة افتراضية
python3 -m venv .venv
source .venv/bin/activate

# تثبيت المكتبات
pip install -r requirements.txt

# تشغيل التطبيق
python app.py
```

### الوصول للتطبيق | Access
افتح المتصفح واذهب إلى: **http://127.0.0.1:5000**

---

## 🔐 معلومات تسجيل الدخول الافتراضية | Default Login

```
اسم المستخدم | Username: admin
كلمة المرور | Password: admin123
```

> ⚠️ **مهم جداً**: غيّر كلمة المرور فوراً بعد أول تسجيل دخول!

---

## 📁 هيكل المشروع | Project Structure

```
antalya-cicik/
├── app.py                          # التطبيق الرئيسي
├── init_db.py                      # سكريبت تهيئة قاعدة البيانات
├── requirements.txt                # المكتبات المطلوبة
├── wsgi_configuration.py           # تكوين WSGI لـ PythonAnywhere
├── .gitignore                      # ملفات Git المتجاهلة
├── README.md                       # هذا الملف
│
├── templates/                      # قوالب HTML
│   ├── base.html                   # القالب الأساسي
│   ├── landing.html                # صفحة تسجيل الدخول
│   ├── dashboard.html              # لوحة المعلومات
│   ├── products.html               # إدارة المنتجات
│   ├── sales.html                  # إدارة المبيعات
│   ├── waste.html                  # إدارة الهدر
│   ├── reports.html                # التقارير
│   └── admin_users.html            # إدارة المستخدمين
│
├── static/                         # الملفات الثابتة
│   ├── styles.css                  # التنسيقات
│   ├── app.js                      # JavaScript الرئيسي
│   ├── auth.js                     # JavaScript المصادقة
│   ├── nav.js                      # JavaScript التنقل
│   └── fonts/                      # الخطوط
│
├── data/                           # قاعدة البيانات
│   └── flower_shop.sqlite          # (يتم إنشاؤها تلقائياً)
│
└── docs/                           # الوثائق
    ├── PYTHONANYWHERE_DEPLOYMENT.md  # دليل النشر على PythonAnywhere
    └── DEPLOYMENT.md                 # دليل النشر على Render
```

---

## 🌐 النشر على الإنترنت | Deployment

### PythonAnywhere (موصى به | Recommended)

اتبع الدليل الشامل في: [`PYTHONANYWHERE_DEPLOYMENT.md`](PYTHONANYWHERE_DEPLOYMENT.md)

**الخطوات الأساسية:**
1. إنشاء حساب مجاني على [PythonAnywhere](https://www.pythonanywhere.com)
2. رفع الملفات عبر Git أو يدوياً
3. تكوين Web App
4. تشغيل `init_db.py`
5. تكوين Static Files

### Render.com

اتبع الدليل في: [`DEPLOYMENT.md`](DEPLOYMENT.md)

---

## 🛠️ التكنولوجيا المستخدمة | Tech Stack

### Backend
- **Flask** 2.3.3 - إطار عمل الويب
- **SQLite** - قاعدة البيانات
- **Werkzeug** - الأمان وكلمات المرور

### Frontend
- **HTML5** - البنية
- **CSS3** - التنسيق والرسوم المتحركة
- **JavaScript** - التفاعلية
- **Google Fonts** - الخطوط (Inter & Cairo)

### Database Schema
- `users` - المستخدمون
- `products` - المنتجات
- `stock_movements` - حركات المخزون
- `sales` - المبيعات
- `sale_items` - تفاصيل المبيعات

---

## 📸 لقطات الشاشة | Screenshots

### لوحة المعلومات | Dashboard
عرض شامل للإحصائيات اليومية، المخزون المنخفض، آخر المبيعات والهدر

### إدارة المنتجات | Products
إضافة وتعديل وحذف المنتجات مع تتبع المخزون الحالي

### المبيعات | Sales
تسجيل المبيعات مع عدة منتجات وحساب الإجمالي تلقائياً

### التقارير | Reports
تقارير تفصيلية للمبيعات والهدر على مدار 30 يوم

---

## 🔒 الأمان | Security

- ✅ **تشفير كلمات المرور**: باستخدام Werkzeug
- ✅ **عزل البيانات**: كل مستخدم يرى بياناته فقط
- ✅ **التحقق من الملكية**: في جميع العمليات
- ✅ **Soft Delete**: الحفاظ على السجل التاريخي
- ✅ **CSRF Protection**: حماية من الهجمات
- ✅ **Session Management**: إدارة الجلسات الآمنة

> ⚠️ **تنبيه**: لا تنسَ تغيير `SECRET_KEY` في الإنتاج!

---

## 🐛 المشاكل الشائعة | Troubleshooting

### المشكلة: الموقع لا يعمل
```bash
# تأكد من تثبيت المكتبات
pip install -r requirements.txt

# تأكد من تفعيل البيئة الافتراضية
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

### المشكلة: قاعدة البيانات فارغة
```bash
# شغّل سكريبت التهيئة
python init_db.py
```

### المشكلة: خطأ في الاستيراد
```bash
# تأكد من أنك في مجلد المشروع
cd antalya-cicik
python app.py
```

---

## 📝 التطوير | Development

### إضافة ميزات جديدة
1. Fork المشروع
2. أنشئ branch جديد (`git checkout -b feature/amazing-feature`)
3. Commit التغييرات (`git commit -m 'Add amazing feature'`)
4. Push للـ branch (`git push origin feature/amazing-feature`)
5. افتح Pull Request

### تشغيل في وضع التطوير
```bash
# Flask سيعيد التحميل تلقائياً عند التعديل
python app.py
```

---

## 📄 الترخيص | License

هذا المشروع مفتوح المصدر ومتاح للاستخدام الحر.

This project is open source and available for free use.

---

## 👨‍💻 المطور | Developer

تم التطوير بواسطة الذكاء الاصطناعي Antigravity

Developed with ❤️ using Flask & Python

---

## 🙏 شكر وتقدير | Acknowledgments

- Flask Framework
- SQLite Database
- Google Fonts (Inter & Cairo)
- PythonAnywhere Hosting

---

## 📞 الدعم | Support

إذا واجهت أي مشاكل أو لديك اقتراحات:
1. افتح Issue على GitHub
2. راجع ملفات التوثيق
3. تحقق من قسم المشاكل الشائعة

---

**🌸 استمتع بإدارة محل الزهور الخاص بك! | Enjoy managing your flower shop!**
