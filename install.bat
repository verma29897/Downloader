@echo off
chcp 65001 >nul
echo 🚀 Universal Downloader Installation Script
echo =============================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH.
    echo Please install Python 3.7 or higher from https://python.org
    pause
    exit /b 1
)

echo ✅ Python detected

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pip is not installed or not in PATH.
    echo Please ensure pip is installed with Python.
    pause
    exit /b 1
)

echo ✅ pip detected

REM Install Python dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Failed to install Python dependencies
    pause
    exit /b 1
)

echo ✅ Python dependencies installed successfully

REM Check if FFmpeg is installed
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  FFmpeg is not installed or not in PATH.
    echo.
    echo Please install FFmpeg manually:
    echo 1. Download FFmpeg from https://ffmpeg.org/download.html
    echo 2. Extract the archive
    echo 3. Add the bin folder to your system PATH
    echo.
    echo Or use a package manager like Chocolatey:
    echo    choco install ffmpeg
    echo.
    echo Or use winget:
    echo    winget install FFmpeg
    echo.
    echo After installing FFmpeg, restart this script.
    pause
    exit /b 1
)

echo ✅ FFmpeg detected

echo.
echo 🎉 Installation completed successfully!
echo.
echo 📖 Usage:
echo    GUI Application: python downloader.py
echo    CLI Application: python cli_downloader.py [URL] [OPTIONS]
echo.
echo 📚 For more information, see README.md
echo.
echo Happy downloading! 🎬🎵
pause
