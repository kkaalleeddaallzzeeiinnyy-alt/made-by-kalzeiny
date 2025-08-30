import os
import tempfile
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

def format_currency(amount):
    """Format amount as currency"""
    return f"{amount:.2f} SAR"

def format_date(date_obj):
    """Format date object"""
    if isinstance(date_obj, str):
        return date_obj
    return date_obj.strftime("%Y-%m-%d %H:%M:%S")

def create_excel_invoice(project_data, project_items):
    """Create formatted Excel invoice"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Invoice"
    
    # Styles
    title_font = Font(size=18, bold=True, color="FFFFFF")
    header_font = Font(size=12, bold=True, color="FFFFFF")
    normal_font = Font(size=11)
    
    # Colors
    title_fill = PatternFill(start_color="2E86AB", end_color="2E86AB", fill_type="solid")
    header_fill = PatternFill(start_color="A23B72", end_color="A23B72", fill_type="solid")
    total_fill = PatternFill(start_color="F18F01", end_color="F18F01", fill_type="solid")
    
    # Borders
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # Invoice header
    ws.merge_cells('A1:F1')
    ws['A1'] = "INVOICE"
    ws['A1'].font = title_font
    ws['A1'].fill = title_fill
    ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    ws.row_dimensions[1].height = 30
    
    # Company info
    ws['A3'] = "Company:"
    ws['B3'] = "Inventory Management System"
    ws['A4'] = "Date:"
    ws['B4'] = format_date(project_data['created_at'])
    ws['A5'] = "Invoice #:"
    ws['B5'] = f"INV-{project_data['id']:04d}"
    ws['A6'] = "Project:"
    ws['B6'] = project_data['name']
    
    # Items table header
    ws['A8'] = "Item"
    ws['B8'] = "Description"
    ws['C8'] = "Quantity"
    ws['D8'] = "Unit Price"
    ws['E8'] = "Total Price"
    ws['F8'] = "Notes"
    
    # Apply header styling
    for col in range(1, 7):
        cell = ws.cell(row=8, column=col)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center')
        cell.border = thin_border
    
    # Add items
    row = 9
    for item in project_items:
        ws.cell(row=row, column=1, value=item['name'])
        ws.cell(row=row, column=2, value="")
        ws.cell(row=row, column=3, value=item['quantity'])
        ws.cell(row=row, column=4, value=item['unit_price'])
        ws.cell(row=row, column=5, value=item['total_price'])
        ws.cell(row=row, column=6, value="")
        
        # Apply borders
        for col in range(1, 7):
            ws.cell(row=row, column=col).border = thin_border
        
        row += 1
    
    # Total section
    total_row = row + 1
    ws.merge_cells(f'A{total_row}:D{total_row}')
    ws[f'A{total_row}'] = "TOTAL AMOUNT:"
    ws[f'A{total_row}'].font = Font(size=14, bold=True)
    ws[f'A{total_row}'].fill = total_fill
    ws[f'A{total_row}'].alignment = Alignment(horizontal='right', vertical='center')
    
    ws[f'E{total_row}'] = format_currency(project_data['total_amount'])
    ws[f'E{total_row}'].font = Font(size=14, bold=True)
    ws[f'E{total_row}'].fill = total_fill
    ws[f'E{total_row}'].alignment = Alignment(horizontal='center', vertical='center')
    
    # Apply borders to total row
    for col in range(1, 6):
        ws.cell(row=total_row, column=col).border = thin_border
    
    # Auto-adjust column widths
    for col in range(1, 7):
        ws.column_dimensions[get_column_letter(col)].width = 18
    
    return wb

def save_excel_file(workbook, filename):
    """Save Excel workbook to temporary file"""
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
    workbook.save(temp_file.name)
    temp_file.close()
    return temp_file.name

def cleanup_temp_file(file_path):
    """Clean up temporary file"""
    try:
        if os.path.exists(file_path):
            os.unlink(file_path)
    except Exception as e:
        print(f"Error cleaning up temp file: {e}")

def validate_item_data(name, price):
    """Validate item data"""
    errors = []
    
    if not name or not name.strip():
        errors.append("Item name is required")
    
    if not price or price <= 0:
        errors.append("Price must be greater than 0")
    
    return errors

def validate_project_data(name, items):
    """Validate project data"""
    errors = []
    
    if not name or not name.strip():
        errors.append("Project name is required")
    
    if not items or len(items) == 0:
        errors.append("Project must have at least one item")
    
    return errors
