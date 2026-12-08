@echo off
cd /d C:\YOUTUBE\GAMEDUB
echo === Building Portable GameDub.exe (PyInstaller) ===
python -m pip show pyinstaller >nul 2>&1 || python -m pip install -q pyinstaller
python -m PyInstaller --noconfirm --onedir --windowed --name GameDub ^
  --collect-all kokoro_onnx ^
  --collect-all winrt ^
  --collect-all ctranslate2 ^
  --collect-all sounddevice ^
  --collect-all soundfile ^
  --hidden-import pycaw.pycaw ^
  gamedub.py
if %ERRORLEVEL% NEQ 0 (
  echo [ERR] Build failed.
  pause
  exit /b 1
)
echo.
echo [OK] Portable build ready in: C:\YOUTUBE\GAMEDUB\dist\GameDub\GameDub.exe
echo      (Kokoro models auto-download on first launch if not bundled!)
pause
