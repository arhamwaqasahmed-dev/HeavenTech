#!/bin/bash
# HEAVEN E-Commerce Setup Script for Linux/Mac

echo ""
echo "===================================="
echo "   HEAVEN E-Commerce Setup"
echo "===================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "[1/4] Python found: $(python3 --version)"
echo ""

# Create virtual environment
echo "[2/4] Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo ""
echo "[3/4] Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "[4/4] Starting application..."
echo ""
echo "===================================="
echo "   HEAVEN E-Commerce Started!"
echo "===================================="
echo ""
echo "Homepage: http://localhost:5000"
echo "Admin: http://localhost:5000/admin-login"
echo ""
echo "Default Credentials:"
echo "  Admin: admin / admin123"
echo "  User: testuser / test123"
echo ""

# Run the application
python run.py
