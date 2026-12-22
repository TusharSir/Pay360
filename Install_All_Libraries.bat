@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Credence - Python Library Installer

rem All required packages are embedded in this file.
set "PACKAGES=pytest selenium pytest-xdist pytest-html pytest-sugar pytest-cov openpyxl allure-pytest faker pytest-rerunfailures webdriver_manager pytest-order pytest-dependency"
set "REPORT=%~dp0Installation_Report.txt"
set "PY=python"
set "PASSED=0"
set "FAILED=0"
set "TOTAL=0"
set "PIP_STATUS=NOT RUN"
set "CHECK_STATUS=NOT RUN"
set "RESULT=1"

rem Create a fresh report next to this BAT file.
> "%REPORT%" echo CREDENCE - PYTHON LIBRARY INSTALLATION REPORT
if errorlevel 1 (
    echo ERROR: Cannot create report in this folder.
    echo Move this BAT file to a writable folder and try again.
    pause
    exit /b 1
)
>> "%REPORT%" echo Started: %date% %time%
call :Show "============================================================"
call :Show "    CREDENCE - PYTHON LIBRARY INSTALLER"
call :Show "============================================================"

rem Use the current Python interpreter, or the Python launcher.
%PY% -c "import sys; sys.exit(sys.version_info.major != 3)" >nul 2>&1
if not errorlevel 1 goto PythonFound
set "PY=py -3"
%PY% -c "import sys; sys.exit(sys.version_info.major != 3)" >nul 2>&1
if not errorlevel 1 goto PythonFound
call :Show "ERROR: Python 3 is not available. Install Python and try again."
goto Finish

:PythonFound
%PY% --version
%PY% -c "import sys; print('Python executable: ' + sys.executable); print(sys.version)" >> "%REPORT%" 2>&1

rem Restore pip if it is missing.
%PY% -m pip --version >nul 2>&1
if not errorlevel 1 goto UpgradePip
call :Show "Installing pip because it is missing..."
%PY% -m ensurepip --upgrade >> "%REPORT%" 2>&1
%PY% -m pip --version >> "%REPORT%" 2>&1
if not errorlevel 1 goto UpgradePip
call :Show "ERROR: pip is unavailable. Repair your Python installation."
set "PIP_STATUS=FAILED - pip unavailable"
goto Finish

:UpgradePip
call :Show ""
call :Show "Upgrading pip..."
%PY% -m pip install --upgrade --disable-pip-version-check --no-input pip >> "%REPORT%" 2>&1
if errorlevel 1 (
    set "PIP_STATUS=FAILED"
    call :Show "[FAIL] pip upgrade - continuing with available pip"
) else (
    set "PIP_STATUS=PASSED"
    call :Show "[PASS] pip upgrade"
)
%PY% -m pip --version >> "%REPORT%" 2>&1

rem Install every package independently, continuing if one fails.
call :Show ""
call :Show "Installing required libraries..."
for %%P in (%PACKAGES%) do call :Install "%%P"

rem Verify dependency compatibility after all installation attempts.
call :Show ""
call :Show "Checking package dependencies..."
%PY% -m pip check >> "%REPORT%" 2>&1
if errorlevel 1 (
    set "CHECK_STATUS=FAILED"
    call :Show "[FAIL] Dependency check - see report for details"
) else (
    set "CHECK_STATUS=PASSED"
    call :Show "[PASS] Dependency check"
)

>> "%REPORT%" echo.
>> "%REPORT%" echo INSTALLED PACKAGE VERSIONS
%PY% -m pip list >> "%REPORT%" 2>&1

if "%FAILED%"=="0" if "%PIP_STATUS%"=="PASSED" if "%CHECK_STATUS%"=="PASSED" set "RESULT=0"

:Finish
call :Show ""
call :Show "============================================================"
call :Show "                     FINAL REPORT"
call :Show "============================================================"
call :Show "Pip upgrade        : %PIP_STATUS%"
call :Show "Libraries attempted: %TOTAL%"
call :Show "Successful         : %PASSED%"
call :Show "Failed             : %FAILED%"
call :Show "Dependency check   : %CHECK_STATUS%"
call :Show ""
for %%P in (%PACKAGES%) do call :PackageResult "%%P"
call :Show ""
if "%RESULT%"=="0" (
    call :Show "OVERALL STATUS: SUCCESS"
) else (
    call :Show "OVERALL STATUS: INCOMPLETE - Review the report."
)
>> "%REPORT%" echo Finished: %date% %time%
echo.
echo Detailed report saved to:
echo "%REPORT%"
echo.
pause
exit /b %RESULT%

:Install
set /a TOTAL+=1 >nul
call :Show ""
call :Show "Installing %~1..."
%PY% -m pip install --disable-pip-version-check --no-input "%~1" >> "%REPORT%" 2>&1
if errorlevel 1 (
    set /a FAILED+=1 >nul
    set "STATUS_%~1=FAIL"
    call :Show "[FAIL] %~1"
) else (
    set /a PASSED+=1 >nul
    set "STATUS_%~1=PASS"
    call :Show "[PASS] %~1"
)
exit /b 0

:PackageResult
set "CURRENT_STATUS="
call set "CURRENT_STATUS=%%STATUS_%~1%%"
if not defined CURRENT_STATUS set "CURRENT_STATUS=NOT RUN"
call :Show "[%CURRENT_STATUS%] %~1"
exit /b 0

:Show
echo(%~1
>> "%REPORT%" echo(%~1
exit /b 0
