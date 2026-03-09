@echo off
:: This checks if the script has admin rights
net session >nul 2>&1
if %errorLevel% == 0 (
    python "C:\Users\amanb\Desktop\System_temp_file_remove_script\script.py"
) else (
    echo Please right-click this file and select 'Run as Administrator'.
)
pause