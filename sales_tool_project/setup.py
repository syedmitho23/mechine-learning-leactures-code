#!/usr/bin/env python
"""
Quick Setup Script for Sales Analytics Tool
Prepares the environment and initializes the application
"""

import os
import sys
import subprocess
import platform

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def print_success(text):
    print(f"✅ {text}")

def print_error(text):
    print(f"❌ {text}")

def print_info(text):
    print(f"ℹ️  {text}")

def main():
    print_header("Sales Analytics Tool - Setup")
    
    # Check Python version
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    print_info(f"Python Version: {python_version}")
    
    if sys.version_info.major < 3 or sys.version_info.minor < 7:
        print_error("Python 3.7+ required")
        sys.exit(1)
    
    print_success("Python version OK")
    
    # Check if pip is installed
    print_info("Checking for pip...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "--version"], 
                            stdout=subprocess.DEVNULL)
        print_success("pip is installed")
    except:
        print_error("pip not found. Please install pip first.")
        sys.exit(1)
    
    # Create uploads directory
    print_info("Creating uploads directory...")
    os.makedirs("uploads", exist_ok=True)
    print_success("uploads directory ready")
    
    # Install requirements
    print_header("Installing Dependencies")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", 
                             "-r", "requirements.txt"])
        print_success("Dependencies installed")
    except Exception as e:
        print_error(f"Failed to install dependencies: {e}")
        sys.exit(1)
    
    # Summary
    print_header("Setup Complete!")
    print("✨ Your Sales Analytics Tool is ready to use!\n")
    
    print("📋 Next Steps:")
    print("  1. Run: python app.py")
    print("  2. Open: http://localhost:5000")
    print("  3. Upload your sales data CSV file")
    print("  4. Start analyzing!\n")
    
    print("📚 Documentation:")
    print("  - See README.md for detailed guides")
    print("  - Sample CSV file: sales_data.csv")
    print("  - API endpoints documented in app.py\n")
    
    print("💡 Tips:")
    print("  - Use the Upload page to load your data")
    print("  - Dashboard shows real-time statistics")
    print("  - Use Data Browser for search and filter")
    print("  - Export results as CSV or JSON")
    print("  - Check Analytics for interactive charts\n")

if __name__ == "__main__":
    main()
