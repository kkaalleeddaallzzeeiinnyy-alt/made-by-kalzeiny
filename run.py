#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Inventory Management System
Simple Flask web application for managing inventory and creating invoices
"""

import os
import sys
from app import app, init_db

def main():
    """Main function to run the application"""
    try:
        # Initialize database
        init_db()
        
        # Get configuration
        host = os.environ.get('HOST', '0.0.0.0')
        port = int(os.environ.get('PORT', 5000))
        debug = os.environ.get('DEBUG', 'True').lower() == 'true'
        
        print("=" * 60)
        print("🚀 Inventory Management System")
        print("=" * 60)
        print(f"📍 Server: http://{host}:{port}")
        print(f"🔧 Debug Mode: {debug}")
        print(f"💾 Database: inventory.db")
        print("=" * 60)
        print("👤 Login Credentials:")
        print("   Username: admin")
        print("   Password: admin")
        print("=" * 60)
        print("🛑 Press Ctrl+C to stop the server")
        print("=" * 60)
        
        # Run the application
        app.run(
            host=host,
            port=port,
            debug=debug,
            use_reloader=False
        )
        
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
