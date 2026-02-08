#!/usr/bin/env python3
"""
Database Initialization Script
===============================
سكريبت لتهيئة قاعدة البيانات في PythonAnywhere

الاستخدام:
1. افتح Bash console في PythonAnywhere
2. انتقل إلى مجلد المشروع: cd ~/antalya-cicik
3. شغّل السكريبت: python3 init_db.py
"""

from app import init_db

if __name__ == "__main__":
    print("🔧 جاري تهيئة قاعدة البيانات...")
    init_db()
    print("✅ تم إنشاء قاعدة البيانات بنجاح!")
    print("\nمعلومات تسجيل الدخول الافتراضية:")
    print("  اسم المستخدم: admin")
    print("  كلمة المرور: admin123")
    print("\n⚠️  تذكير: غيّر كلمة المرور بعد أول تسجيل دخول!")
