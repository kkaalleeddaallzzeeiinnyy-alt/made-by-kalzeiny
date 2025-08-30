@echo off
echo Starting Inventory Management System...
echo.
echo Installing required packages...
pip install -r requirements.txt
echo.
echo Starting the application...
echo.
echo The application will be available at: http://localhost:5000
echo Login credentials: admin / admin
echo.
echo Press Ctrl+C to stop the application
echo.
python app.py
pause
