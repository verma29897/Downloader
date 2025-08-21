#!/usr/bin/env python3
"""
Command Line Downloader Application
Supports downloading from YouTube, Facebook, Instagram, X (Twitter), and more platforms
"""

import argparse
import yt_dlp
import os
import sys
from urllib.parse import urlparse
import json
from datetime import datetime

class CLIDownloader:
    def __init__(self):
        self.download_history = []
        self.load_history()
        
    def get_platform_info(self, url):
        """Detect platform from URL"""
        domain = urlparse(url).netloc.lower()
        
        platforms = {
            'youtube.com': 'YouTube',
            'youtu.be': 'YouTube',
            'facebook.com': 'Facebook',
            'fb.com': 'Facebook',
            'instagram.com': 'Instagram',
            'twitter.com': 'X (Twitter)',
            'x.com': 'X (Twitter)',
            'tiktok.com': 'TikTok',
            'reddit.com': 'Reddit',
            'vimeo.com': 'Vimeo',
            'dailymotion.com': 'Dailymotion'
        }
        
        for platform_domain, platform_name in platforms.items():
            if platform_domain in domain:
                return platform_name
        return "Unknown Platform"
    
    def progress_hook(self, d):
        """Progress callback for downloads"""
        if d['status'] == 'downloading':
            if 'total_bytes' in d and d['total_bytes']:
                progress = (d['downloaded_bytes'] / d['total_bytes']) * 100
                speed = d.get('speed', 0)
                if speed:
                    speed_mb = speed / 1024 / 1024
                    print(f"\rDownloading... {progress:.1f}% ({speed_mb:.1f} MB/s)", end='', flush=True)
                else:
                    print(f"\rDownloading... {progress:.1f}%", end='', flush=True)
            elif 'downloaded_bytes' in d:
                downloaded_mb = d['downloaded_bytes'] / 1024 / 1024
                print(f"\rDownloaded: {downloaded_mb:.1f} MB", end='', flush=True)
        elif d['status'] == 'finished':
            print(f"\nDownload completed: {d['filename']}")
            
    def download(self, url, output_path=None, format_choice='best', audio_only=False, use_cookies=False):
        """Download content from URL"""
        try:
            # Detect platform
            platform = self.get_platform_info(url)
            print(f"Detected platform: {platform}")
            
            # Set output path
            if not output_path:
                output_path = os.path.expanduser("~/Downloads")
            
            # Configure yt-dlp options
            ydl_opts = {
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'progress_hooks': [self.progress_hook],
                'noplaylist': True,
                'ignoreerrors': False,
                'no_warnings': False,
                'quiet': False,
                'verbose': False,
            }
            
            # Instagram-specific options
            if 'instagram' in platform.lower():
                print("📱 Instagram detected - applying enhanced extraction methods...")
                ydl_opts.update({
                    'extractor_args': {
                        'instagram': {
                            'api_version': 'v1',
                            'include_stories': True,
                        }
                    },
                    'http_headers': {
                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
                    }
                })
                
                if use_cookies:
                    print("🍪 Attempting to use browser cookies...")
                    # Try to use cookies from different browsers
                    browsers = ['chrome', 'firefox', 'safari', 'edge']
                    for browser in browsers:
                        try:
                            ydl_opts['cookiesfrombrowser'] = (browser, None, None, None)
                            print(f"   Trying {browser} cookies...")
                            break
                        except:
                            continue
            
            # Set format based on user choice
            if audio_only:
                ydl_opts['format'] = 'bestaudio'
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
            else:
                ydl_opts['format'] = format_choice
            
            print(f"Starting download from: {url}")
            print(f"Output directory: {output_path}")
            print(f"Format: {ydl_opts['format']}")
            print("-" * 50)
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Get video info first
                print("Fetching video information...")
                info = ydl.extract_info(url, download=False)
                
                if info:
                    title = info.get('title', 'Unknown Title')
                    duration = info.get('duration', 0)
                    duration_str = f"{duration//60}:{duration%60:02d}" if duration else "Unknown"
                    
                    print(f"Title: {title}")
                    print(f"Duration: {duration_str}")
                    print(f"Platform: {platform}")
                    print("-" * 50)
                    
                    # Start download
                    ydl.download([url])
                    
                    # Add to history
                    self.add_to_history(url, title, "Success")
                    print(f"\n✅ Download completed successfully!")
                    return True
                else:
                    print("❌ Failed to extract video information")
                    self.add_to_history(url, "Unknown", "Failed")
                    return False
                    
        except Exception as e:
            error_msg = str(e)
            print(f"\n❌ Download failed: {error_msg}")
            self.add_to_history(url, "Error", f"Failed: {error_msg}")
            return False
    
    def add_to_history(self, url, title, status):
        """Add download to history"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.download_history.append({
            'timestamp': timestamp,
            'url': url,
            'title': title,
            'status': status
        })
        self.save_history()
    
    def load_history(self):
        """Load download history from file"""
        try:
            if os.path.exists('download_history.json'):
                with open('download_history.json', 'r') as f:
                    self.download_history = json.load(f)
        except Exception as e:
            print(f"Warning: Could not load history: {e}")
            self.download_history = []
    
    def save_history(self):
        """Save download history to file"""
        try:
            with open('download_history.json', 'w') as f:
                json.dump(self.download_history, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save history: {e}")
    
    def show_history(self, limit=10):
        """Show recent download history"""
        if not self.download_history:
            print("No download history found.")
            return
        
        print(f"\n📋 Recent Download History (last {limit} downloads):")
        print("-" * 80)
        print(f"{'Date':<20} {'Status':<10} {'Title':<50}")
        print("-" * 80)
        
        for item in self.download_history[-limit:]:
            title = item.get('title', 'Unknown')[:47] + "..." if len(item.get('title', '')) > 50 else item.get('title', 'Unknown')
            print(f"{item['timestamp']:<20} {item['status']:<10} {title:<50}")
    
    def show_supported_platforms(self):
        """Show list of supported platforms"""
        platforms = [
            "YouTube (youtube.com, youtu.be)",
            "Facebook (facebook.com, fb.com)",
            "Instagram (instagram.com)",
            "X (Twitter) (twitter.com, x.com)",
            "TikTok (tiktok.com)",
            "Reddit (reddit.com)",
            "Vimeo (vimeo.com)",
            "Dailymotion (dailymotion.com)",
            "And many more supported by yt-dlp!"
        ]
        
        print("\n🌐 Supported Platforms:")
        print("-" * 50)
        for platform in platforms:
            print(f"• {platform}")
        print("\nFor a complete list, visit: https://github.com/yt-dlp/yt-dlp#supported-sites")

def main():
    parser = argparse.ArgumentParser(
        description="Universal Downloader - Download videos and audio from various platforms",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s https://www.instagram.com/p/ABC123/ --use-cookies
  %(prog)s https://www.instagram.com/reel/ABC123/ --use-cookies --audio-only
  %(prog)s https://twitter.com/user/status/123456 --format "720p"
  %(prog)s --history
  %(prog)s --platforms
        """
    )
    
    parser.add_argument('url', nargs='?', help='URL to download from')
    parser.add_argument('-o', '--output', help='Output directory (default: ~/Downloads)')
    parser.add_argument('-f', '--format', default='best', 
                       choices=['best', 'bestvideo', 'bestaudio', '720p', '480p', '360p'],
                       help='Download format (default: best)')
    parser.add_argument('-a', '--audio-only', action='store_true',
                       help='Download audio only (MP3 format)')
    parser.add_argument('-c', '--use-cookies', action='store_true',
                       help='Use browser cookies for authentication (helpful for Instagram, Facebook)')
    parser.add_argument('--history', action='store_true',
                       help='Show download history')
    parser.add_argument('--platforms', action='store_true',
                       help='Show supported platforms')
    parser.add_argument('--limit', type=int, default=10,
                       help='Number of history entries to show (default: 10)')
    
    args = parser.parse_args()
    
    downloader = CLIDownloader()
    
    # Show supported platforms
    if args.platforms:
        downloader.show_supported_platforms()
        return
    
    # Show history
    if args.history:
        downloader.show_history(args.limit)
        return
    
    # Download
    if args.url:
        success = downloader.download(
            url=args.url,
            output_path=args.output,
            format_choice=args.format,
            audio_only=args.audio_only,
            use_cookies=args.use_cookies
        )
        
        if success:
            print("\n🎉 Download completed! Check your output directory.")
        else:
            print("\n💥 Download failed. Please check the URL and try again.")
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
