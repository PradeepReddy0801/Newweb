@echo off
cd /d d:\APP\harvester-shop\backend
call venv\Scripts\activate.bat
python import_products.py sample
pause
