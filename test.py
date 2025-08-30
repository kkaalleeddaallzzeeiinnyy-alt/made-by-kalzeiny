#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for Inventory Management System
"""

import requests
import time
import sys

def test_application():
    """Test the application endpoints"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Inventory Management System...")
    print("=" * 50)
    
    try:
        # Test 1: Check if server is running
        print("1. Testing server connection...")
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("   ✅ Server is running")
        else:
            print(f"   ❌ Server returned status: {response.status_code}")
            return False
            
        # Test 2: Check login page
        print("2. Testing login page...")
        response = requests.get(f"{base_url}/login", timeout=5)
        if response.status_code == 200:
            print("   ✅ Login page accessible")
        else:
            print(f"   ❌ Login page error: {response.status_code}")
            return False
            
        # Test 3: Test login functionality
        print("3. Testing login functionality...")
        login_data = {
            'username': 'admin',
            'password': 'admin'
        }
        response = requests.post(f"{base_url}/login", data=login_data, timeout=5)
        if response.status_code == 302:  # Redirect after successful login
            print("   ✅ Login successful")
        else:
            print(f"   ❌ Login failed: {response.status_code}")
            return False
            
        print("\n🎉 All tests passed! Application is working correctly.")
        return True
        
    except requests.exceptions.ConnectionError:
        print("   ❌ Cannot connect to server. Is it running?")
        print("   💡 Start the server with: python app.py")
        return False
    except Exception as e:
        print(f"   ❌ Test failed with error: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Inventory Management System - Test Suite")
    print("=" * 50)
    
    # Wait a bit for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(2)
    
    # Run tests
    success = test_application()
    
    if success:
        print("\n✅ Application is ready to use!")
        print("🌐 Open your browser and go to: http://localhost:5000")
        print("👤 Login with: admin / admin")
    else:
        print("\n❌ Application tests failed!")
        print("🔧 Please check the server logs for errors")
        sys.exit(1)

if __name__ == '__main__':
    main()
