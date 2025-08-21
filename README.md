# Universal Downloader

A powerful and user-friendly downloader application that supports downloading videos, audio, and other content from various platforms including YouTube, Facebook, Instagram, X (Twitter), TikTok, and many more.

## 🌟 Features

- **Multi-Platform Support**: Download from 1000+ platforms including:
  - YouTube (youtube.com, youtu.be)
  - Facebook (facebook.com, fb.com)
  - Instagram (instagram.com)
  - X (Twitter) (twitter.com, x.com)
  - TikTok (tiktok.com)
  - Reddit (reddit.com)
  - Vimeo (vimeo.com)
  - Dailymotion (dailymotion.com)
  - And many more!

- **Multiple Formats**: Choose from various download formats:
  - Best Quality (default)
  - Video Only
  - Audio Only (MP3)
  - Specific resolutions (720p, 480p, 360p)

- **Two Interfaces**:
  - **GUI Application**: Modern, dark-themed interface with progress tracking
  - **Command Line Interface**: Fast and efficient for power users

- **Download History**: Track all your downloads with timestamps and status
- **Progress Tracking**: Real-time download progress with speed indicators
- **Custom Output Path**: Choose where to save your downloads
- **Error Handling**: Comprehensive error messages and recovery

## 📋 Requirements

- Python 3.7 or higher
- FFmpeg (for audio extraction and format conversion)

## 🚀 Installation

### 1. Clone or Download the Repository

```bash
git clone <repository-url>
cd Downloader
```

### 2. Install Python Dependencies

#### Option A: Automatic Installation (Recommended)
```bash
# Linux/macOS
./install.sh

# Windows
install.bat
```

#### Option B: Manual Installation

**If you get an "externally-managed-environment" error:**

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**If no error occurs:**

```bash
pip install -r requirements.txt
```

### 3. Install FFmpeg (Required for Audio Processing)

#### Ubuntu/Debian:
```bash
sudo apt update
sudo apt install ffmpeg
```

#### macOS (using Homebrew):
```bash
brew install ffmpeg
```

#### Windows:
1. Download FFmpeg from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
2. Extract and add to your system PATH

## 🎯 Usage

### GUI Application

Run the graphical interface:

```bash
# If using virtual environment, activate it first:
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate     # Windows

# Then run:
python downloader.py
```

**Features:**
- Modern dark theme interface
- Drag-and-drop URL support
- Real-time progress tracking
- Download history with search
- Format selection options
- Custom download directory

### Command Line Interface

Run the command-line version:

```bash
# If using virtual environment, activate it first:
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate     # Windows

# Then run:
python cli_downloader.py [URL] [OPTIONS]
```

#### Basic Usage Examples:

```bash
# Download a YouTube video
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Download audio only (MP3)
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ --audio-only

# Download with specific format
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ --format 720p

# Download to custom directory
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ -o /path/to/directory

# Show download history
python cli_downloader.py --history

# Show supported platforms
python cli_downloader.py --platforms
```

#### Command Line Options:

```
positional arguments:
  url                   URL to download from

optional arguments:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output directory (default: ~/Downloads)
  -f {best,bestvideo,bestaudio,720p,480p,360p}, --format {best,bestvideo,bestaudio,720p,480p,360p}
                        Download format (default: best)
  -a, --audio-only      Download audio only (MP3 format)
  --history             Show download history
  --platforms           Show supported platforms
  --limit LIMIT         Number of history entries to show (default: 10)
```

## 📱 Platform-Specific Examples

### YouTube
```bash
# Download video
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Download audio only
python cli_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ --audio-only
```

### Facebook
```bash
# Download Facebook video
python cli_downloader.py https://www.facebook.com/watch?v=123456789
```

### Instagram
```bash
# Download Instagram post/reel
python cli_downloader.py https://www.instagram.com/p/ABC123/
```

### X (Twitter)
```bash
# Download Twitter video
python cli_downloader.py https://twitter.com/user/status/123456789
```

### TikTok
```bash
# Download TikTok video
python cli_downloader.py https://www.tiktok.com/@user/video/123456789
```

## 🔧 Configuration

### Default Download Directory
The application defaults to `~/Downloads` on Linux/macOS and `%USERPROFILE%\Downloads` on Windows.

### Download History
Download history is automatically saved to `download_history.json` in the application directory.

## 🛠️ Troubleshooting

### Common Issues:

1. **"FFmpeg not found" error**
   - Install FFmpeg following the installation instructions above
   - Ensure FFmpeg is in your system PATH

2. **"Video unavailable" error**
   - Check if the video is publicly accessible
   - Some videos may be region-restricted or private
   - Try updating yt-dlp: `pip install --upgrade yt-dlp`

3. **"Permission denied" error**
   - Check if you have write permissions to the output directory
   - Try running with administrator privileges if necessary

4. **Slow download speeds**
   - Check your internet connection
   - Some platforms may throttle downloads
   - Try downloading during off-peak hours

### Updating yt-dlp
To get the latest platform support and bug fixes:

```bash
pip install --upgrade yt-dlp
```

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## ⚠️ Disclaimer

This tool is for educational and personal use only. Please respect the terms of service of the platforms you download from. Only download content that you have permission to download and use.

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Search existing issues on GitHub
3. Create a new issue with detailed information about your problem

## 🎉 Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - The powerful downloader engine
- [customtkinter](https://github.com/TomSchimansky/CustomTkinter) - Modern GUI framework
- [FFmpeg](https://ffmpeg.org/) - Audio/video processing

---

**Happy Downloading! 🎬🎵**
