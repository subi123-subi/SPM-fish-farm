@echo off
echo ===================================================
echo  AURAMARINE AUTOMATED PLATFORM SYSTEM BOOT ENGINE
echo ===================================================
echo.
echo [1/2] Syncing environment package dependencies...
pip install -r requirements.txt
echo.
echo [2/2] Launching Python Flask Core Application...
echo.
python app.py
pause