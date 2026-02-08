"""
WSGI Configuration for PythonAnywhere
======================================
هذا الملف يُستخدم في PythonAnywhere لتشغيل تطبيق Flask

خطوات الاستخدام:
1. ارفع المشروع إلى PythonAnywhere
2. في Web tab، اختر Manual Configuration
3. انسخ محتوى هذا الملف إلى ملف WSGI الخاص بك
4. عدّل المسارات حسب موقع مشروعك
"""

import sys
import os

# ============================================================================
# تعديل المسارات - عدّل هذه المسارات حسب موقع مشروعك
# ============================================================================
# مثال: إذا كان اسم المستخدم 'myusername' والمشروع في 'mysite'
# project_home = '/home/myusername/mysite'

project_home = '/home/YOUR_USERNAME/antalya-cicik'  # عدّل هنا
# ============================================================================

# إضافة مجلد المشروع إلى Python path
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# تعيين متغير البيئة SECRET_KEY (مهم جداً!)
os.environ['SECRET_KEY'] = 'YOUR-SECURE-SECRET-KEY-HERE-CHANGE-THIS'  # عدّل هنا

# استيراد التطبيق
from app import app as application
from app import init_db

# تهيئة قاعدة البيانات عند أول تشغيل
init_db()

# PythonAnywhere يبحث عن متغير اسمه 'application'
# application = app (تم بالفعل في السطر أعلاه)
