#!/bin/bash

# ==========================================
# System Monitor Wrapper Script
# ==========================================

echo "Initializing System Monitor Setup..."

# 1. Check if Python3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python3 could not be found. Please install Python3 first."
    exit 1
fi

# 2. Check if pip3 is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ Error: pip3 could not be found. Please install pip3."
    exit 1
fi

# 3. Install required Python packages
echo "📦 Checking dependencies (psutil)..."
pip3 install psutil --quiet

if [ $? -eq 0 ]; then
    echo "✅ Dependencies are ready."
else
    echo "❌ Failed to install psutil. Please check your pip installation."
    exit 1
fi

echo "🚀 Launching Python Monitoring Script..."
echo "------------------------------------------------"

# 4. Run the Python script
python3 system_monitor.py
