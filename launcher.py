#!/usr/bin/env python3
"""
Universal Downloader Launcher
Choose between GUI and CLI modes
"""

import sys
import os
import subprocess

def show_menu():
    """Display the main menu"""
    print("🚀 Universal Downloader Launcher")
    print("=" * 40)
    print("1. Launch GUI Application")
    print("2. Launch CLI Application")
    print("3. Test Installation")
    print("4. Show Help")
    print("5. Exit")
    print("=" * 40)

def launch_gui():
    """Launch the GUI application"""
    try:
        print("🎨 Launching GUI Application...")
        subprocess.run([sys.executable, "downloader.py"])
    except FileNotFoundError:
        print("❌ Error: downloader.py not found")
    except Exception as e:
        print(f"❌ Error launching GUI: {e}")

def launch_cli():
    """Launch the CLI application"""
    try:
        print("💻 Launching CLI Application...")
        print("Enter 'help' for usage information or 'exit' to quit.")
        print("-" * 50)
        
        while True:
            try:
                user_input = input("Enter URL or command: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'q']:
                    break
                elif user_input.lower() in ['help', 'h']:
                    subprocess.run([sys.executable, "cli_downloader.py", "--help"])
                elif user_input.lower() in ['history', 'hist']:
                    subprocess.run([sys.executable, "cli_downloader.py", "--history"])
                elif user_input.lower() in ['platforms', 'platform']:
                    subprocess.run([sys.executable, "cli_downloader.py", "--platforms"])
                elif user_input:
                    # Download the URL
                    subprocess.run([sys.executable, "cli_downloader.py", user_input -- cookie])
                else:
                    
                    continue
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break
                
    except FileNotFoundError:
        print("❌ Error: cli_downloader.py not found")
    except Exception as e:
        print(f"❌ Error launching CLI: {e}")

def test_installation():
    """Run installation test"""
    try:
        print("🧪 Running installation test...")
        subprocess.run([sys.executable, "test_installation.py"])
    except FileNotFoundError:
        print("❌ Error: test_installation.py not found")
    except Exception as e:
        print(f"❌ Error running test: {e}")

def show_help():
    """Show help information"""
    print("\n📚 Universal Downloader Help")
    print("=" * 40)
    print("This application allows you to download videos and audio from various platforms.")
    print()
    print("🌐 Supported Platforms:")
    print("  • YouTube (youtube.com, youtu.be)")
    print("  • Facebook (facebook.com, fb.com)")
    print("  • Instagram (instagram.com)")
    print("  • X (Twitter) (twitter.com, x.com)")
    print("  • TikTok (tiktok.com)")
    print("  • Reddit (reddit.com)")
    print("  • Vimeo (vimeo.com)")
    print("  • Dailymotion (dailymotion.com)")
    print("  • And many more!")
    print()
    print("🎯 Features:")
    print("  • Download videos in various qualities")
    print("  • Extract audio to MP3 format")
    print("  • Download history tracking")
    print("  • Progress tracking")
    print("  • Custom output directory")
    print()
    print("📖 Usage Examples:")
    print("  GUI: Choose option 1 from the menu")
    print("  CLI: Choose option 2, then enter URLs")
    print()
    print("🔧 For more detailed information, see README.md")
    print()

def main():
    """Main launcher function"""
    while True:
        show_menu()
        
        try:
            choice = input("Enter your choice (1-5): ").strip()
            
            if choice == '1':
                launch_gui()
            elif choice == '2':
                launch_cli()
            elif choice == '3':
                test_installation()
            elif choice == '4':
                show_help()
            elif choice == '5':
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter a number between 1 and 5.")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except EOFError:
            print("\n👋 Goodbye!")
            break

if __name__ == "__main__":
    main()
