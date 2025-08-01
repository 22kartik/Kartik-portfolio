#!/usr/bin/env python3
"""
Deployment script for Kartik's Portfolio Website
This script helps prepare the application for deployment
"""

import os
import shutil
import subprocess
import sys

def create_git_repo():
    """Initialize git repository if not exists"""
    if not os.path.exists('.git'):
        print("Initializing git repository...")
        subprocess.run(['git', 'init'])
        subprocess.run(['git', 'add', '.'])
        subprocess.run(['git', 'commit', '-m', 'Initial commit - Portfolio website'])
        print("✅ Git repository initialized")

def create_requirements():
    """Ensure requirements.txt is up to date"""
    print("Checking requirements.txt...")
    if os.path.exists('requirements.txt'):
        print("✅ requirements.txt exists")
    else:
        print("❌ requirements.txt missing")

def check_files():
    """Check if all necessary files exist"""
    required_files = [
        'app.py',
        'requirements.txt',
        'Procfile',
        'render.yaml',
        'templates/base.html',
        'templates/home.html',
        'templates/about.html',
        'templates/skills.html',
        'templates/projects.html',
        'templates/contact.html',
        'static/css/style.css',
        'static/js/script.js'
    ]
    
    print("Checking required files...")
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")

def main():
    print("🚀 Portfolio Website Deployment Setup")
    print("=" * 50)
    
    create_git_repo()
    create_requirements()
    check_files()
    
    print("\n" + "=" * 50)
    print("📋 Deployment Instructions:")
    print("1. Push your code to GitHub:")
    print("   git remote add origin <your-github-repo-url>")
    print("   git push -u origin main")
    print("\n2. Deploy to Render:")
    print("   - Go to https://render.com")
    print("   - Connect your GitHub repository")
    print("   - Create a new Web Service")
    print("   - Select your repository")
    print("   - Render will automatically detect Flask and deploy")
    print("\n3. Your website will be live at:")
    print("   https://kartik-portfolio.onrender.com")
    print("\n4. Custom domain (optional):")
    print("   - Add your custom domain in Render dashboard")
    
    print("\n🎉 Your portfolio website is ready for deployment!")

if __name__ == "__main__":
    main() 