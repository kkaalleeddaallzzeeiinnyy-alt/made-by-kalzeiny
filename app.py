from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import check_password_hash, generate_password_hash
import sqlite3
import os
import signal
import sys
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
import tempfile

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Setup Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize database
def init_db():
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            status TEXT DEFAULT 'pending'
        )
    ''')

    # Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Projects/Invoices table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            total_amount REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Project items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS project_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            item_id INTEGER,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_price REAL NOT NULL,
            FOREIGN KEY (project_id) REFERENCES projects (id),
            FOREIGN KEY (item_id) REFERENCES items (id)
        )
    ''')

    # Add default user (admin/admin)
    cursor.execute('SELECT * FROM users WHERE username = ?', ('admin',))
    if not cursor.fetchone():
        password_hash = generate_password_hash('admin')
        cursor.execute('INSERT INTO users (username, password_hash, role, status) VALUES (?, ?, ?, ?)', 
                     ('admin', password_hash, 'admin', 'approved'))

    conn.commit()
    conn.close()

# User model
class User(UserMixin):
    def __init__(self, id, username, role='user', status='approved'):
        self.id = id
        self.username = username
        self.role = role
        self.status = status

@login_manager.user_loader
def load_user(user_id):
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, username, role, status FROM users WHERE id = ?', (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    
    if user_data:
        return User(user_data[0], user_data[1], user_data[2], user_data[3])
    return None

# Main page - login
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('manage_items'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('inventory.db')
        cursor = conn.cursor()
        
        # Check if username already exists
        cursor.execute('SELECT id FROM users WHERE username = ?', (username,))
        if cursor.fetchone():
            conn.close()
            flash('Username already exists!', 'error')
            return render_template('register.html')
        
        # Create new user with pending status
        password_hash = generate_password_hash(password)
        cursor.execute('INSERT INTO users (username, password_hash, role, status) VALUES (?, ?, ?, ?)', 
                      (username, password_hash, 'user', 'pending'))
        conn.commit()
        conn.close()
        
        flash('Registration successful! Please wait for admin approval.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('inventory.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, password_hash, role, status FROM users WHERE username = ?', (username,))
        user_data = cursor.fetchone()
        conn.close()

        if user_data and check_password_hash(user_data[2], password):
            # Check if user is approved
            if user_data[4] != 'approved':
                flash('Your account is not approved yet! Please wait for admin approval.', 'error')
                return render_template('login.html')
            
            user = User(user_data[0], user_data[1], user_data[3], user_data[4])
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('manage_items'))
        else:
            flash('Invalid username or password!', 'error')

    return render_template('login.html')

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    if not hasattr(current_user, 'role') or current_user.role != 'admin':
        flash('Access Denied! Admin privileges required.', 'error')
        return redirect(url_for('manage_items'))
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, username, role, status FROM users ORDER BY id')
    users = cursor.fetchall()
    conn.close()
    
    return render_template('admin_dashboard.html', users=users)

@app.route('/admin/approve/<int:user_id>')
@login_required
def approve_user(user_id):
    if not hasattr(current_user, 'role') or current_user.role != 'admin':
        flash('Access Denied! Admin privileges required.', 'error')
        return redirect(url_for('manage_items'))
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET status = ? WHERE id = ?', ('approved', user_id))
    conn.commit()
    conn.close()
    
    flash('User approved successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/reject/<int:user_id>')
@login_required
def reject_user(user_id):
    if not hasattr(current_user, 'role') or current_user.role != 'admin':
        flash('Access Denied! Admin privileges required.', 'error')
        return redirect(url_for('manage_items'))
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET status = ? WHERE id = ?', ('rejected', user_id))
    conn.commit()
    conn.close()
    
    flash('User rejected successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/deactivate/<int:user_id>')
@login_required
def deactivate_user(user_id):
    if not hasattr(current_user, 'role') or current_user.role != 'admin':
        flash('Access Denied! Admin privileges required.', 'error')
        return redirect(url_for('manage_items'))
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET status = ? WHERE id = ?', ('deactivated', user_id))
    conn.commit()
    conn.close()
    
    flash('User deactivated successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/shutdown')
@login_required
def admin_shutdown():
    if not hasattr(current_user, 'role') or current_user.role != 'admin':
        flash('Access Denied! Admin privileges required.', 'error')
        return redirect(url_for('manage_items'))
    
    try:
        # Create backup before deletion (optional safety feature)
        if os.path.exists('inventory.db'):
            backup_filename = f'inventory_backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.db'
            import shutil
            shutil.copy2('inventory.db', backup_filename)
            print(f"Database backup created: {backup_filename}")
        
        # Delete the database file
        if os.path.exists('inventory.db'):
            os.remove('inventory.db')
            print("Database file deleted successfully")
        
        # Log the shutdown action
        print(f"Server shutdown initiated by admin user: {current_user.username}")
        
        # Return success message
        flash('Database deleted and server shutdown initiated successfully!', 'success')
        
        # Schedule server shutdown after a short delay to allow response
        def shutdown_server():
            import threading
            import time
            time.sleep(1)  # Give time for response to be sent
            os.kill(os.getpid(), signal.SIGTERM)
        
        shutdown_thread = threading.Thread(target=shutdown_server)
        shutdown_thread.daemon = True
        shutdown_thread.start()
        
        return redirect(url_for('admin_dashboard'))
        
    except Exception as e:
        flash(f'Error during shutdown: {str(e)}', 'error')
        return redirect(url_for('admin_dashboard'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logout successful!', 'success')
    return redirect(url_for('login'))

# Manage items page
@app.route('/manage-items')
@login_required
def manage_items():
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM items ORDER BY created_at DESC')
    items = cursor.fetchall()
    conn.close()
    
    return render_template('manage_items.html', items=items)

# Add new item
@app.route('/add-item', methods=['POST'])
@login_required
def add_item():
    name = request.form['name']
    price = float(request.form['price'])
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO items (name, price) VALUES (?, ?)', (name, price))
    conn.commit()
    conn.close()
    
    flash('Item added successfully!', 'success')
    return redirect(url_for('manage_items'))

# Update item
@app.route('/update-item', methods=['POST'])
@login_required
def update_item():
    item_id = int(request.form['item_id'])
    name = request.form['name']
    price = float(request.form['price'])
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE items SET name = ?, price = ? WHERE id = ?', (name, price, item_id))
    conn.commit()
    conn.close()
    
    flash('Item updated successfully!', 'success')
    return redirect(url_for('manage_items'))

# Delete item
@app.route('/delete-item/<int:item_id>')
@login_required
def delete_item(item_id):
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM items WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()
    
    flash('Item deleted successfully!', 'success')
    return redirect(url_for('manage_items'))

# Create invoice page
@app.route('/create-invoice')
@login_required
def create_invoice():
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM items ORDER BY name')
    items = cursor.fetchall()
    conn.close()
    
    return render_template('create_invoice.html', items=items)

# Search items
@app.route('/search-items')
@login_required
def search_items():
    query = request.args.get('q', '').lower()
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM items WHERE LOWER(name) LIKE ? ORDER BY name', (f'%{query}%',))
    items = cursor.fetchall()
    conn.close()
    
    return jsonify([{'id': item[0], 'name': item[1], 'price': item[2]} for item in items])

# Save project
@app.route('/save-project', methods=['POST'])
@login_required
def save_project():
    data = request.get_json()
    project_name = data['project_name']
    items = data['items']
    
    total_amount = sum(item['total_price'] for item in items)
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    
    # Save project
    cursor.execute('INSERT INTO projects (name, total_amount) VALUES (?, ?)', (project_name, total_amount))
    project_id = cursor.lastrowid
    
    # Save project items
    for item in items:
        cursor.execute('''
            INSERT INTO project_items (project_id, item_id, quantity, unit_price, total_price)
            VALUES (?, ?, ?, ?, ?)
        ''', (project_id, item['item_id'], item['quantity'], item['unit_price'], item['total_price']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'project_id': project_id})

# Export to Excel
@app.route('/export-excel/<int:project_id>')
@login_required
def export_excel(project_id):
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    
    # Get project data
    cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,))
    project = cursor.fetchone()
    
    # Get project items
    cursor.execute('''
        SELECT i.name, pi.quantity, pi.unit_price, pi.total_price
        FROM project_items pi
        JOIN items i ON pi.item_id = i.id
        WHERE pi.project_id = ?
    ''', (project_id,))
    project_items = cursor.fetchall()
    
    conn.close()
    
    # Create Excel file
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Invoice"
    
    # Format title
    title_font = Font(size=16, bold=True)
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)
    
    # Invoice title
    ws['A1'] = "Invoice"
    ws['A1'].font = title_font
    ws.merge_cells('A1:D1')
    ws['A1'].alignment = Alignment(horizontal='center')
    
    # Project info
    ws['A3'] = "Project Name:"
    ws['B3'] = project[1]
    ws['A4'] = "Date:"
    ws['B4'] = project[3]
    ws['A5'] = "Total Amount:"
    ws['B5'] = f"{project[2]:.2f} SAR"
    
    # Table headers
    headers = ["Item", "Quantity", "Unit Price", "Total Price"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=7, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center')
    
    # Item data
    for row, item in enumerate(project_items, 8):
        ws.cell(row=row, column=1, value=item[0])  # Item name
        ws.cell(row=row, column=2, value=item[1])  # Quantity
        ws.cell(row=row, column=3, value=f"{item[2]:.2f}")  # Unit price
        ws.cell(row=row, column=4, value=f"{item[3]:.2f}")  # Total price
    
    # Format columns
    for col in range(1, 5):
        ws.column_dimensions[get_column_letter(col)].width = 20
    
    # Save file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
    wb.save(temp_file.name)
    temp_file.close()
    
    return send_file(temp_file.name, as_attachment=True, download_name=f'invoice_{project[1]}.xlsx')

if __name__ == '__main__':
    # Setup graceful shutdown handler
    def signal_handler(sig, frame):
        print('\n🛑 Server shutdown requested...')
        print('📊 Cleaning up resources...')
        sys.exit(0)
    
    signal.signal(signal.SIGTERM, signal_handler)
    signal.signal(signal.SIGINT, signal_handler)
    
    init_db()
    print("Database initialized successfully!")
    print("\nStart the app at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    app.run(debug=True, host='0.0.0.0', port=5000)
