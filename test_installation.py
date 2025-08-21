#!/usr/bin/env python3
"""
Test script to verify installation of Universal Downloader
"""

import sys
import importlib

def test_import(module_name, package_name=None):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name} - OK")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name} - FAILED: {e}")
        return False

def test_ffmpeg():
    """Test if FFmpeg is available"""
    import subprocess
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ FFmpeg - OK")
            return True
        else:
            print("❌ FFmpeg - FAILED: Command returned non-zero exit code")
            return False
    except FileNotFoundError:
        print("❌ FFmpeg - FAILED: Not found in PATH")
        return False
    except subprocess.TimeoutExpired:
        print("❌ FFmpeg - FAILED: Command timed out")
        return False
    except Exception as e:
        print(f"❌ FFmpeg - FAILED: {e}")
        return False

def test_yt_dlp():
    """Test yt-dlp functionality"""
    try:
        import yt_dlp
        
        # Test basic yt-dlp functionality
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # This is just a test - we won't actually download anything
            print("✅ yt-dlp - OK (basic functionality test passed)")
            return True
            
    except Exception as e:
        print(f"❌ yt-dlp - FAILED: {e}")
        return False

def main():
    print("🧪 Universal Downloader - Installation Test")
    print("=" * 50)
    
    # Test Python version
    python_version = sys.version_info
    if python_version >= (3, 7):
        print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro} - OK")
    else:
        print(f"❌ Python {python_version.major}.{python_version.minor}.{python_version.micro} - FAILED: Need Python 3.7+")
        return False
    
    print()
    
    # Test required modules
    required_modules = [
        ('yt_dlp', 'yt-dlp'),
        ('customtkinter', 'CustomTkinter'),
        ('PIL', 'Pillow'),
        ('requests', 'requests'),
    ]
    
    all_modules_ok = True
    for module_name, package_name in required_modules:
        if not test_import(module_name, package_name):
            all_modules_ok = False
    
    print()
    
    # Test FFmpeg
    ffmpeg_ok = test_ffmpeg()
    
    print()
    
    # Test yt-dlp functionality
    ytdlp_ok = test_yt_dlp()
    
    print()
    print("=" * 50)
    
    if all_modules_ok and ffmpeg_ok and ytdlp_ok:
        print("🎉 All tests passed! Installation is complete and working.")
        print()
        print("📖 You can now use the downloader:")
        print("   GUI: python3 downloader.py")
        print("   CLI: python3 cli_downloader.py [URL] [OPTIONS]")
        return True
    else:
        print("❌ Some tests failed. Please check the installation.")
        print()
        print("🔧 Troubleshooting:")
        if not all_modules_ok:
            print("   - Run: pip3 install -r requirements.txt")
        if not ffmpeg_ok:
            print("   - Install FFmpeg: sudo apt install ffmpeg (Ubuntu/Debian)")
            print("   - Or: brew install ffmpeg (macOS)")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
