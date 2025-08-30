#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
سكريبت تحديث قاعدة البيانات
يضيف الحقول الجديدة للمستخدمين: role و status
"""

import sqlite3
import os

def update_database():
    """تحديث قاعدة البيانات الموجودة"""
    
    # التحقق من وجود قاعدة البيانات
    if not os.path.exists('inventory.db'):
        print("❌ قاعدة البيانات غير موجودة!")
        print("يرجى تشغيل التطبيق أولاً لإنشاء قاعدة البيانات")
        return False
    
    try:
        # الاتصال بقاعدة البيانات
        conn = sqlite3.connect('inventory.db')
        cursor = conn.cursor()
        
        print("🔄 جاري تحديث قاعدة البيانات...")
        
        # التحقق من وجود الحقول الجديدة
        cursor.execute("PRAGMA table_info(users)")
        columns = [column[1] for column in cursor.fetchall()]
        
        # إضافة حقل role إذا لم يكن موجوداً
        if 'role' not in columns:
            print("➕ إضافة حقل 'role'...")
            cursor.execute('ALTER TABLE users ADD COLUMN role TEXT DEFAULT "user"')
            print("✅ تم إضافة حقل 'role'")
        else:
            print("✅ حقل 'role' موجود بالفعل")
        
        # إضافة حقل status إذا لم يكن موجوداً
        if 'status' not in columns:
            print("➕ إضافة حقل 'status'...")
            cursor.execute('ALTER TABLE users ADD COLUMN status TEXT DEFAULT "pending"')
            print("✅ تم إضافة حقل 'status'")
        else:
            print("✅ حقل 'status' موجود بالفعل")
        
        # تحديث المستخدمين الموجودين
        print("🔄 تحديث المستخدمين الموجودين...")
        
        # تحديث المستخدم admin
        cursor.execute('''
            UPDATE users 
            SET role = 'admin', status = 'approved' 
            WHERE username = 'admin'
        ''')
        
        # تحديث باقي المستخدمين
        cursor.execute('''
            UPDATE users 
            SET role = 'user', status = 'approved' 
            WHERE username != 'admin' AND (role IS NULL OR status IS NULL)
        ''')
        
        # حفظ التغييرات
        conn.commit()
        
        # عرض المستخدمين المحدثين
        cursor.execute('SELECT id, username, role, status FROM users')
        users = cursor.fetchall()
        
        print("\n📊 المستخدمون المحدثون:")
        print("-" * 50)
        for user in users:
            status_emoji = {
                'pending': '⏳',
                'approved': '✅',
                'rejected': '❌',
                'deactivated': '🚫'
            }
            role_emoji = {
                'admin': '👑',
                'user': '👤'
            }
            
            print(f"{user[0]}. {user[1]} {role_emoji.get(user[2], '❓')} {status_emoji.get(user[3], '❓')}")
        
        print("-" * 50)
        print("✅ تم تحديث قاعدة البيانات بنجاح!")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ خطأ في تحديث قاعدة البيانات: {e}")
        if 'conn' in locals():
            conn.close()
        return False

def main():
    """الدالة الرئيسية"""
    print("🚀 سكريبت تحديث قاعدة البيانات")
    print("=" * 50)
    
    # تحديث قاعدة البيانات
    if update_database():
        print("\n🎉 تم التحديث بنجاح!")
        print("يمكنك الآن تشغيل التطبيق مع الميزات الجديدة")
    else:
        print("\n💥 فشل في التحديث!")
        print("يرجى التحقق من الأخطاء والمحاولة مرة أخرى")

if __name__ == '__main__':
    main()
