#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demo data script for Inventory Management System
Adds sample products to the database for testing
"""

import sqlite3
from datetime import datetime

def add_demo_data():
    """Add demo products to the database"""
    
    # Sample products data
    demo_products = [
        ("Laptop Dell XPS 13", 3999.99, "High-performance laptop with 16GB RAM"),
        ("iPhone 15 Pro", 4999.99, "Latest iPhone with advanced camera system"),
        ("Samsung 4K TV 55\"", 2999.99, "Smart TV with HDR support"),
        ("Wireless Headphones", 299.99, "Noise-cancelling Bluetooth headphones"),
        ("Gaming Mouse", 149.99, "RGB gaming mouse with 16000 DPI"),
        ("Mechanical Keyboard", 199.99, "Cherry MX Blue switches"),
        ("USB-C Cable", 19.99, "High-speed USB-C to USB-C cable"),
        ("Power Bank 20000mAh", 89.99, "Portable charger for mobile devices"),
        ("Webcam HD", 79.99, "1080p webcam for video calls"),
        ("External SSD 1TB", 199.99, "Fast external storage solution"),
        ("Monitor 27\" 4K", 899.99, "Professional 4K monitor"),
        ("Wireless Charger", 49.99, "Qi-compatible wireless charging pad"),
        ("Bluetooth Speaker", 129.99, "Portable waterproof speaker"),
        ("Tablet Stand", 29.99, "Adjustable tablet holder"),
        ("Cable Organizer", 15.99, "Cable management solution")
    ]
    
    try:
        # Connect to database
        conn = sqlite3.connect('inventory.db')
        cursor = conn.cursor()
        
        # Check if products already exist
        cursor.execute('SELECT COUNT(*) FROM items')
        count = cursor.fetchone()[0]
        
        if count > 0:
            print(f"⚠️  Database already contains {count} products")
            print("   Skipping demo data insertion")
            return
        
        # Insert demo products
        print("📦 Adding demo products to database...")
        
        for name, price, description in demo_products:
            cursor.execute('''
                INSERT INTO items (name, price, description, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, price, description, datetime.now(), datetime.now()))
            print(f"   ✅ Added: {name} - {price:.2f} SAR")
        
        # Commit changes
        conn.commit()
        print(f"\n🎉 Successfully added {len(demo_products)} demo products!")
        
        # Show summary
        cursor.execute('SELECT COUNT(*) FROM items')
        total_count = cursor.fetchone()[0]
        print(f"📊 Total products in database: {total_count}")
        
        # Show some sample products
        print("\n📋 Sample products:")
        cursor.execute('SELECT name, price FROM items LIMIT 5')
        for name, price in cursor.fetchall():
            print(f"   • {name}: {price:.2f} SAR")
        
    except Exception as e:
        print(f"❌ Error adding demo data: {e}")
    finally:
        conn.close()

def show_database_info():
    """Show database information"""
    try:
        conn = sqlite3.connect('inventory.db')
        cursor = conn.cursor()
        
        # Get table info
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        print("\n🗄️  Database Information:")
        print("=" * 40)
        
        for table in tables:
            table_name = table[0]
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            print(f"   📋 {table_name}: {count} records")
        
        # Show users
        cursor.execute('SELECT username, created_at FROM users')
        users = cursor.fetchall()
        print(f"\n👥 Users:")
        for username, created_at in users:
            print(f"   • {username} (created: {created_at})")
        
    except Exception as e:
        print(f"❌ Error reading database: {e}")
    finally:
        conn.close()

def main():
    """Main function"""
    print("🚀 Inventory Management System - Demo Data")
    print("=" * 50)
    
    # Add demo data
    add_demo_data()
    
    # Show database info
    show_database_info()
    
    print("\n✨ Demo data setup complete!")
    print("🌐 You can now test the application with sample products")

if __name__ == '__main__':
    main()
