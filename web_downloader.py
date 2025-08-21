#!/usr/bin/env python3
"""
Web-based Universal Downloader
Deployable to Vercel and other cloud platforms
"""

from flask import Flask, render_template, request, jsonify, send_file
import yt_dlp
import os
import tempfile
import threading
import time
import json
from urllib.parse import urlparse
import uuid

app = Flask(__name__)

# Global storage for download status
download_status = {}

class WebDownloader:
    def __init__(self):
        self.download_history = []
        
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
    
    def download_file(self, url, format_choice='best', audio_only=False, download_id=None):
        """Download content from URL"""
        try:
            # Detect platform
            platform = self.get_platform_info(url)
            
            # Create temporary directory for downloads
            temp_dir = tempfile.mkdtemp()
            
            # Configure yt-dlp options
            ydl_opts = {
                'outtmpl': os.path.join(temp_dir, '%(title)s.%(ext)s'),
                'noplaylist': True,
                'ignoreerrors': False,
                'no_warnings': False,
                'quiet': False,
                'verbose': False,
            }
            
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
            
            # Update status
            if download_id:
                download_status[download_id] = {
                    'status': 'downloading',
                    'progress': 0,
                    'message': f'Detected platform: {platform}',
                    'url': url,
                    'platform': platform
                }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Get video info first
                if download_id:
                    download_status[download_id]['message'] = 'Fetching video information...'
                
                info = ydl.extract_info(url, download=False)
                
                if info:
                    title = info.get('title', 'Unknown Title')
                    duration = info.get('duration', 0)
                    duration_str = f"{duration//60}:{duration%60:02d}" if duration else "Unknown"
                    
                    if download_id:
                        download_status[download_id].update({
                            'title': title,
                            'duration': duration_str,
                            'message': f'Downloading: {title[:50]}...'
                        })
                    
                    # Start download
                    ydl.download([url])
                    
                    # Find downloaded file
                    files = os.listdir(temp_dir)
                    if files:
                        downloaded_file = os.path.join(temp_dir, files[0])
                        
                        if download_id:
                            download_status[download_id].update({
                                'status': 'completed',
                                'progress': 100,
                                'message': 'Download completed successfully!',
                                'file_path': downloaded_file,
                                'file_name': files[0]
                            })
                        
                        # Add to history
                        self.add_to_history(url, title, "Success")
                        return {
                            'success': True,
                            'file_path': downloaded_file,
                            'file_name': files[0],
                            'title': title,
                            'platform': platform
                        }
                    else:
                        if download_id:
                            download_status[download_id].update({
                                'status': 'failed',
                                'message': 'No file found after download'
                            })
                        return {'success': False, 'error': 'No file found after download'}
                else:
                    if download_id:
                        download_status[download_id].update({
                            'status': 'failed',
                            'message': 'Failed to extract video information'
                        })
                    return {'success': False, 'error': 'Failed to extract video information'}
                    
        except Exception as e:
            error_msg = str(e)
            if download_id:
                download_status[download_id].update({
                    'status': 'failed',
                    'message': f'Download failed: {error_msg}'
                })
            return {'success': False, 'error': error_msg}
    
    def add_to_history(self, url, title, status):
        """Add download to history"""
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.download_history.append({
            'timestamp': timestamp,
            'url': url,
            'title': title,
            'status': status
        })
    
    def get_history(self, limit=10):
        """Get download history"""
        return self.download_history[-limit:]

# Initialize downloader
downloader = WebDownloader()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/download', methods=['POST'])
def start_download():
    """Start a download"""
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        format_choice = data.get('format', 'best')
        audio_only = data.get('audio_only', False)
        
        if not url:
            return jsonify({'success': False, 'error': 'URL is required'})
        
        # Generate unique download ID
        download_id = str(uuid.uuid4())
        
        # Start download in background thread
        def download_thread():
            downloader.download_file(url, format_choice, audio_only, download_id)
        
        thread = threading.Thread(target=download_thread)
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'success': True,
            'download_id': download_id,
            'message': 'Download started'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/status/<download_id>')
def get_status(download_id):
    """Get download status"""
    status = download_status.get(download_id, {'status': 'not_found'})
    return jsonify(status)

@app.route('/api/download/<download_id>')
def download_file(download_id):
    """Download the completed file"""
    status = download_status.get(download_id)
    if not status or status['status'] != 'completed':
        return jsonify({'success': False, 'error': 'File not ready'})
    
    file_path = status.get('file_path')
    file_name = status.get('file_name')
    
    if not file_path or not os.path.exists(file_path):
        return jsonify({'success': False, 'error': 'File not found'})
    
    return send_file(file_path, as_attachment=True, download_name=file_name)

@app.route('/api/history')
def get_history():
    """Get download history"""
    limit = request.args.get('limit', 10, type=int)
    history = downloader.get_history(limit)
    return jsonify({'success': True, 'history': history})

@app.route('/api/platforms')
def get_platforms():
    """Get supported platforms"""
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
    return jsonify({'success': True, 'platforms': platforms})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
