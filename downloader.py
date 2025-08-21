import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import customtkinter as ctk
import yt_dlp
import os
import threading
import re
from urllib.parse import urlparse
import json

class DownloaderApp:
    def __init__(self):
        # Set appearance mode and color theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Create main window
        self.root = ctk.CTk()
        self.root.title("Universal Downloader")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Variables
        self.download_path = os.path.expanduser("~/Downloads")
        self.current_download = None
        self.download_history = []
        
        self.setup_ui()
        self.load_download_history()
        
    def setup_ui(self):
        # Main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title_label = ctk.CTkLabel(main_frame, text="Universal Downloader", 
                                  font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(pady=(20, 30))
        
        # URL input section
        url_frame = ctk.CTkFrame(main_frame)
        url_frame.pack(fill="x", padx=20, pady=10)
        
        url_label = ctk.CTkLabel(url_frame, text="Enter URL:", font=ctk.CTkFont(size=14))
        url_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.url_entry = ctk.CTkEntry(url_frame, placeholder_text="https://www.youtube.com/watch?v=...", 
                                     height=40, font=ctk.CTkFont(size=14))
        self.url_entry.pack(fill="x", padx=10, pady=(0, 10))
        
        # Download options section
        options_frame = ctk.CTkFrame(main_frame)
        options_frame.pack(fill="x", padx=20, pady=10)
        
        options_label = ctk.CTkLabel(options_frame, text="Download Options:", font=ctk.CTkFont(size=14))
        options_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Format selection
        format_frame = ctk.CTkFrame(options_frame)
        format_frame.pack(fill="x", padx=10, pady=5)
        
        format_label = ctk.CTkLabel(format_frame, text="Format:")
        format_label.pack(side="left", padx=10, pady=10)
        
        self.format_var = ctk.StringVar(value="best")
        format_options = [
            ("Best Quality", "best"),
            ("Video Only", "bestvideo"),
            ("Audio Only (MP3)", "bestaudio"),
            ("720p", "best[height<=720]"),
            ("480p", "best[height<=480]"),
            ("360p", "best[height<=360]")
        ]
        
        for text, value in format_options:
            radio = ctk.CTkRadioButton(format_frame, text=text, variable=self.format_var, value=value)
            radio.pack(side="left", padx=10, pady=10)
        
        # Download path selection
        path_frame = ctk.CTkFrame(options_frame)
        path_frame.pack(fill="x", padx=10, pady=5)
        
        path_label = ctk.CTkLabel(path_frame, text="Download Path:")
        path_label.pack(side="left", padx=10, pady=10)
        
        self.path_var = ctk.StringVar(value=self.download_path)
        self.path_entry = ctk.CTkEntry(path_frame, textvariable=self.path_var, width=300)
        self.path_entry.pack(side="left", padx=10, pady=10)
        
        browse_btn = ctk.CTkButton(path_frame, text="Browse", command=self.browse_path, width=80)
        browse_btn.pack(side="left", padx=5, pady=10)
        
        # Download button
        self.download_btn = ctk.CTkButton(main_frame, text="Download", 
                                         command=self.start_download, 
                                         height=50, font=ctk.CTkFont(size=16, weight="bold"))
        self.download_btn.pack(pady=20)
        
        # Progress section
        progress_frame = ctk.CTkFrame(main_frame)
        progress_frame.pack(fill="x", padx=20, pady=10)
        
        progress_label = ctk.CTkLabel(progress_frame, text="Download Progress:", font=ctk.CTkFont(size=14))
        progress_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        self.progress_bar = ctk.CTkProgressBar(progress_frame)
        self.progress_bar.pack(fill="x", padx=10, pady=(0, 10))
        self.progress_bar.set(0)
        
        self.status_label = ctk.CTkLabel(progress_frame, text="Ready to download", 
                                        font=ctk.CTkFont(size=12))
        self.status_label.pack(pady=(0, 10))
        
        # Download history section
        history_frame = ctk.CTkFrame(main_frame)
        history_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        history_label = ctk.CTkLabel(history_frame, text="Download History:", font=ctk.CTkFont(size=14))
        history_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Create treeview for history
        self.history_tree = ttk.Treeview(history_frame, columns=("Date", "URL", "Status"), show="headings", height=8)
        self.history_tree.heading("Date", text="Date")
        self.history_tree.heading("URL", text="URL")
        self.history_tree.heading("Status", text="Status")
        self.history_tree.column("Date", width=150)
        self.history_tree.column("URL", width=400)
        self.history_tree.column("Status", width=100)
        
        # Scrollbar for history
        history_scrollbar = ttk.Scrollbar(history_frame, orient="vertical", command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=history_scrollbar.set)
        
        self.history_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        history_scrollbar.pack(side="right", fill="y", pady=10)
        
        # Clear history button
        clear_btn = ctk.CTkButton(history_frame, text="Clear History", command=self.clear_history)
        clear_btn.pack(pady=10)
        
    def browse_path(self):
        path = filedialog.askdirectory(initialdir=self.download_path)
        if path:
            self.download_path = path
            self.path_var.set(path)
            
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
    
    def start_download(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
            
        # Validate URL
        if not re.match(r'^https?://', url):
            messagebox.showerror("Error", "Please enter a valid URL starting with http:// or https://")
            return
            
        # Disable download button
        self.download_btn.configure(state="disabled", text="Downloading...")
        self.progress_bar.set(0)
        self.status_label.configure(text="Initializing download...")
        
        # Start download in separate thread
        download_thread = threading.Thread(target=self.download_file, args=(url,))
        download_thread.daemon = True
        download_thread.start()
        
    def download_file(self, url):
        try:
            platform = self.get_platform_info(url)
            self.status_label.configure(text=f"Detected platform: {platform}")
            
            # Configure yt-dlp options
            ydl_opts = {
                'format': self.format_var.get(),
                'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
                'progress_hooks': [self.progress_hook],
                'noplaylist': True,
                'ignoreerrors': False,
                'no_warnings': False,
                'quiet': False,
                'verbose': False,
            }
            
            # Add format-specific options
            if self.format_var.get() == "bestaudio":
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Get video info first
                self.status_label.configure(text="Fetching video information...")
                info = ydl.extract_info(url, download=False)
                
                if info:
                    title = info.get('title', 'Unknown Title')
                    self.status_label.configure(text=f"Downloading: {title[:50]}...")
                    
                    # Start actual download
                    ydl.download([url])
                    
                    # Download completed
                    self.root.after(0, lambda: self.download_completed(url, title, "Success"))
                else:
                    self.root.after(0, lambda: self.download_completed(url, "Unknown", "Failed"))
                    
        except Exception as e:
            error_msg = str(e)
            self.root.after(0, lambda: self.download_completed(url, "Error", f"Failed: {error_msg}"))
            
    def progress_hook(self, d):
        if d['status'] == 'downloading':
            # Calculate progress
            if 'total_bytes' in d and d['total_bytes']:
                progress = d['downloaded_bytes'] / d['total_bytes']
                self.root.after(0, lambda: self.progress_bar.set(progress))
                
                # Update status with speed
                speed = d.get('speed', 0)
                if speed:
                    speed_mb = speed / 1024 / 1024
                    self.root.after(0, lambda: self.status_label.configure(
                        text=f"Downloading... {speed_mb:.1f} MB/s"))
            elif 'downloaded_bytes' in d:
                downloaded_mb = d['downloaded_bytes'] / 1024 / 1024
                self.root.after(0, lambda: self.status_label.configure(
                    text=f"Downloaded: {downloaded_mb:.1f} MB"))
                    
        elif d['status'] == 'finished':
            self.root.after(0, lambda: self.progress_bar.set(1.0))
            self.root.after(0, lambda: self.status_label.configure(text="Processing..."))
            
    def download_completed(self, url, title, status):
        # Re-enable download button
        self.download_btn.configure(state="normal", text="Download")
        
        # Add to history
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.add_to_history(timestamp, url, status)
        
        # Show completion message
        if status == "Success":
            messagebox.showinfo("Success", f"Download completed successfully!\nTitle: {title}")
            self.status_label.configure(text="Download completed successfully!")
        else:
            messagebox.showerror("Error", f"Download failed: {status}")
            self.status_label.configure(text="Download failed")
            
    def add_to_history(self, timestamp, url, status):
        # Add to memory
        self.download_history.append({
            'timestamp': timestamp,
            'url': url,
            'status': status
        })
        
        # Add to treeview
        self.history_tree.insert('', 'end', values=(timestamp, url, status))
        
        # Save to file
        self.save_download_history()
        
    def load_download_history(self):
        try:
            if os.path.exists('download_history.json'):
                with open('download_history.json', 'r') as f:
                    self.download_history = json.load(f)
                    
                # Populate treeview
                for item in self.download_history[-20:]:  # Show last 20 items
                    self.history_tree.insert('', 'end', values=(
                        item['timestamp'], item['url'], item['status']
                    ))
        except Exception as e:
            print(f"Error loading history: {e}")
            
    def save_download_history(self):
        try:
            with open('download_history.json', 'w') as f:
                json.dump(self.download_history, f, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")
            
    def clear_history(self):
        if messagebox.askyesno("Clear History", "Are you sure you want to clear the download history?"):
            self.download_history.clear()
            for item in self.history_tree.get_children():
                self.history_tree.delete(item)
            self.save_download_history()
            
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = DownloaderApp()
    app.run()
