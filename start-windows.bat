@echo off
cd /d %~dp0
set PYTHONPATH=%CD%\src
where python >nul 2>nul || (echo [需要 Python] 请到 https://www.python.org/downloads/ 安装并勾 Add to PATH，或下载 Releases 的 exe & pause & exit /b 1)
if "%~1"=="" (python -m github_app_store open) else (python -m github_app_store %*)
pause
