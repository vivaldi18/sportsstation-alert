#!/bin/bash

echo "=== Setup VPS untuk Sports Station Alert Bot ==="
echo ""

# Update system
echo "1. Updating system..."
sudo apt update && sudo apt upgrade -y

# Install Python 3 dan pip
echo "2. Installing Python 3 dan pip..."
sudo apt install python3 python3-pip python3-venv -y

# Install dependencies sistem
echo "3. Installing system dependencies..."
sudo apt install curl wget git -y

# Membuat direktori project
echo "4. Creating project directory..."
mkdir -p ~/sportsstation-alert
cd ~/sportsstation-alert

# Membuat virtual environment
echo "5. Creating Python virtual environment..."
python3 -m venv venv

# Aktivasi virtual environment dan install packages
echo "6. Installing Python packages..."
source venv/bin/activate
pip install --upgrade pip
pip install requests beautifulsoup4 lxml python-telegram-bot schedule

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "Next steps:"
echo "1. cd ~/sportsstation-alert"
echo "2. source venv/bin/activate"
echo "3. Setup your bot script"
echo ""
