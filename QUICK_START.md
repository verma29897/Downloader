# 🚀 Quick Start Guide

## Installation (Choose One)

### Option 1: Automatic Installation (Recommended)
```bash
# Linux/macOS
./install.sh

# Windows
install.bat
```

### Option 2: Manual Installation
```bash
# Install dependencies
pip install -r requirements.txt

# If you get an "externally-managed-environment" error:
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# or venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Install FFmpeg (Ubuntu/Debian)
sudo apt install ffmpeg

# Install FFmpeg (macOS)
brew install ffmpeg
```

## Usage

### Option 1: Launcher (Easiest)
```bash
# If using virtual environment, activate it first:
source venv/bin/activate  # Linux/macOS
# or venv\Scripts\activate  # Windows

python launcher.py
```
Then choose your preferred interface from the menu.

### Option 2: GUI Application
```bash
# If using virtual environment, activate it first:
source venv/bin/activate  # Linux/macOS
# or venv\Scripts\activate  # Windows

python downloader.py
```

### Option 3: Command Line
```bash
# If using virtual environment, activate it first:
source venv/bin/activate  # Linux/macOS
# or venv\Scripts\activate  # Windows

# Download a video
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Download audio only
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ --audio-only

# Show help
python cli_downloader.py --help
```

## Test Installation
```bash
python test_installation.py
```

## Supported Platforms
- ✅ YouTube
- ✅ Facebook
- ✅ Instagram
- ✅ X (Twitter)
- ✅ TikTok
- ✅ Reddit
- ✅ Vimeo
- ✅ Dailymotion
- ✅ And 1000+ more!

## Need Help?
- 📖 Read the full [README.md](README.md)
- 🧪 Run `python test_installation.py` to diagnose issues
- 🔧 Check the troubleshooting section in README.md

---

**Happy Downloading! 🎬🎵**
