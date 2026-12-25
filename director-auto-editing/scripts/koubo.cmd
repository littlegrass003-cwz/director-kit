@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "PYTHONUTF8=1"
set "PYTHONNOUSERSITE=1"
set "PYTHONPATH="
set "PYTHONHOME="
set "PYTHONDONTWRITEBYTECODE=1"
if not defined KOUBO_HOME set "KOUBO_HOME=%LOCALAPPDATA%\KouboDirector"
set "UV_CACHE_DIR=%KOUBO_HOME%\cache"
set "UV_PYTHON_INSTALL_DIR=%KOUBO_HOME%\python"
set "UV_NO_CONFIG=1"
set "BOOT=%KOUBO_HOME%\uv-0.8.22.exe"
set "PY=%KOUBO_HOME%\env\Scripts\python.exe"
set "MODE=%~1"
if not defined MODE set "MODE=setup"
if /I "%MODE%"=="setup" goto locations
if /I "%MODE%"=="check" goto locations
goto run
:locations
for %%I in ("%~dp0..") do echo [Skill] "%%~fI"
echo [Environment] "%KOUBO_HOME%"
if /I "%MODE%"=="setup" goto setup
:run
if not exist "%PY%" goto missing
"%PY%" "%~dp0local_tools.py" %*
exit /b %errorlevel%

:setup
if /I "%PROCESSOR_ARCHITECTURE%"=="AMD64" goto x64
if /I "%PROCESSOR_ARCHITEW6432%"=="AMD64" goto x64
echo [ERROR] Windows x64 is required for this build.
goto failed
:x64
if not exist "%KOUBO_HOME%" mkdir "%KOUBO_HOME%"
if not exist "%KOUBO_HOME%" goto failed
if exist "%BOOT%" goto python
echo [1/4] Downloading and verifying uv from PyPI...
set "BOOTURL=https://files.pythonhosted.org/packages/38/82/94f08992eeb193dc3d5baac437d1867cd37f040f34c7b1a4b1bde2bc4b4b/uv-0.8.22-py3-none-win_amd64.whl"
set "BOOTSHA=cda349c9ea53644d8d9ceae30db71616b733eb5330375ab4259765aef494b74e"
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $ProgressPreference='SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; $d=Join-Path $env:KOUBO_HOME ([Guid]::NewGuid().ToString()); New-Item -ItemType Directory -Path $d | Out-Null; try { $z=Join-Path $d 'uv.zip'; Invoke-WebRequest -UseBasicParsing -Uri $env:BOOTURL -OutFile $z -TimeoutSec 180; if ((Get-FileHash -LiteralPath $z -Algorithm SHA256).Hash -ne $env:BOOTSHA) {throw 'uv SHA256 mismatch'}; Expand-Archive -LiteralPath $z -DestinationPath $d; Move-Item -LiteralPath (Join-Path $d 'uv-0.8.22.data\scripts\uv.exe') -Destination $env:BOOT } finally { Remove-Item -LiteralPath $d -Recurse -Force }"
if errorlevel 1 goto failed
:python
echo [2/4] Preparing private Python 3.12...
if exist "%PY%" goto packages
"%BOOT%" venv --python 3.12 "%KOUBO_HOME%\env"
if errorlevel 1 goto failed
:packages
echo [3/4] Checking FFmpeg, Whisper and CPU dependencies...
"%BOOT%" pip install --quiet --python "%PY%" -r "%~dp0requirements.txt"
if errorlevel 1 goto failed
echo [4/4] Verifying local model and running inference...
"%PY%" "%~dp0local_tools.py" setup
if errorlevel 1 goto failed
if "%~1"=="" pause
exit /b 0
:missing
echo [MISSING] Run scripts\koubo.cmd setup first.
exit /b 2
:failed
echo [FAILED] See the first error above. Retry scripts\koubo.cmd setup after fixing it.
if "%~1"=="" pause
exit /b 1
