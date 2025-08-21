#!/bin/bash

# Universal Downloader Installation Script
# This script installs all dependencies and sets up the downloader application

echo "🚀 Universal Downloader Installation Script"
echo "============================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher first."
    exit 1
fi

# Check Python version
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
required_version="3.7"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python version $python_version is too old. Please install Python 3.7 or higher."
    exit 1
fi

echo "✅ Python $python_version detected"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3 first."
    exit 1
fi

echo "✅ pip3 detected"

# Check if we need to create a virtual environment
if pip3 install --dry-run -r requirements.txt 2>&1 | grep -q "externally-managed-environment"; then
    echo "⚠️  Detected externally managed Python environment. Creating virtual environment..."
    
    # Create virtual environment
    python3 -m venv venv
    if [ $? -eq 0 ]; then
        echo "✅ Virtual environment created successfully"
        echo "📦 Installing Python dependencies in virtual environment..."
        source venv/bin/activate
        pip install -r requirements.txt
        
        if [ $? -eq 0 ]; then
            echo "✅ Python dependencies installed successfully in virtual environment"
            echo ""
            echo "💡 To use the downloader, activate the virtual environment first:"
            echo "   source venv/bin/activate"
            echo "   Then run: python downloader.py or python cli_downloader.py"
        else
            echo "❌ Failed to install Python dependencies"
            exit 1
        fi
    else
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
else
    # Install Python dependencies globally
    echo "📦 Installing Python dependencies..."
    pip3 install -r requirements.txt
    
    if [ $? -eq 0 ]; then
        echo "✅ Python dependencies installed successfully"
    else
        echo "❌ Failed to install Python dependencies"
        exit 1
    fi
fi

# Check if FFmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠️  FFmpeg is not installed. Installing FFmpeg..."
    
    # Detect OS and install FFmpeg
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        if command -v apt-get &> /dev/null; then
            # Debian/Ubuntu
            sudo apt-get update
            sudo apt-get install -y ffmpeg
        elif command -v yum &> /dev/null; then
            # CentOS/RHEL
            sudo yum install -y ffmpeg
        elif command -v dnf &> /dev/null; then
            # Fedora
            sudo dnf install -y ffmpeg
        else
            echo "❌ Could not install FFmpeg automatically. Please install FFmpeg manually:"
            echo "   Ubuntu/Debian: sudo apt-get install ffmpeg"
            echo "   CentOS/RHEL: sudo yum install ffmpeg"
            echo "   Fedora: sudo dnf install ffmpeg"
            exit 1
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        if command -v brew &> /dev/null; then
            brew install ffmpeg
        else
            echo "❌ Homebrew is not installed. Please install Homebrew first:"
            echo "   /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
            echo "   Then run: brew install ffmpeg"
            exit 1
        fi
    else
        echo "❌ Unsupported operating system. Please install FFmpeg manually."
        exit 1
    fi
else
    echo "✅ FFmpeg is already installed"
fi

# Make CLI script executable
chmod +x cli_downloader.py

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "📖 Usage:"
echo "   GUI Application: python3 downloader.py"
echo "   CLI Application: python3 cli_downloader.py [URL] [OPTIONS]"
echo ""
echo "📚 For more information, see README.md"
echo ""
echo "Happy downloading! 🎬🎵"
