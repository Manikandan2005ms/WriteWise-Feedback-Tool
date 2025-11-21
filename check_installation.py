#!/usr/bin/env python
"""
WriteWise: Quick Start Guide
Run this file to verify your installation and get started.
"""

import sys
import subprocess

print("=" * 70)
print("WriteWise - Essay Feedback Tool - Installation Checker")
print("=" * 70)
print()

# Check Python version
print("✓ Checking Python version...")
python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
print(f"  Python {python_version}")
if sys.version_info < (3, 9):
    print("  ⚠️  Warning: Python 3.9+ recommended")
print()

# Check required packages
print("✓ Checking installed packages...")
required_packages = {
    'streamlit': 'Streamlit',
    'transformers': 'Transformers',
    'torch': 'PyTorch',
    'textstat': 'TextStat',
    'nltk': 'NLTK',
    'pandas': 'Pandas',
    'numpy': 'NumPy'
}

missing_packages = []
for package, name in required_packages.items():
    try:
        __import__(package)
        print(f"  ✅ {name}")
    except ImportError:
        print(f"  ❌ {name} - NOT INSTALLED")
        missing_packages.append(package)

print()

if missing_packages:
    print("⚠️  Missing packages detected!")
    print(f"   Install with: pip install {' '.join(missing_packages)}")
    print()
else:
    print("✅ All dependencies installed!")
    print()
    print("=" * 70)
    print("Ready to run WriteWise!")
    print("=" * 70)
    print()
    print("To start the application, run:")
    print("  streamlit run feedback_tool.py")
    print()
    print("The app will open at: http://localhost:8501")
    print()
    print("Note: First run will download AI models (~2GB)")
    print("      Please ensure you have:")
    print("      - Internet connection")
    print("      - 4GB+ RAM")
    print("      - 3GB free disk space")
    print()
