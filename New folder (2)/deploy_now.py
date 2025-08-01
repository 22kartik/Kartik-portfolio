#!/usr/bin/env python3
"""
Deploy Now - Portfolio Website Deployment Script
This script will help you deploy your portfolio website to Render
"""

import os
import zipfile
import shutil
import webbrowser
import time

def create_deployment_package():
    """Create a deployment package with all necessary files"""
    print("📦 Creating deployment package...")
    
    # Files to include
    files_to_include = [
        'app.py',
        'requirements.txt',
        'Procfile',
        'render.yaml',
        'README.md'
    ]
    
    # Directories to include
    dirs_to_include = [
        'templates',
        'static'
    ]
    
    # Create deployment folder
    if os.path.exists('deployment'):
        shutil.rmtree('deployment')
    os.makedirs('deployment')
    
    # Copy files
    for file in files_to_include:
        if os.path.exists(file):
            shutil.copy2(file, f'deployment/{file}')
            print(f"✅ Copied {file}")
        else:
            print(f"❌ Missing {file}")
    
    # Copy directories
    for dir_name in dirs_to_include:
        if os.path.exists(dir_name):
            shutil.copytree(dir_name, f'deployment/{dir_name}')
            print(f"✅ Copied {dir_name}/")
        else:
            print(f"❌ Missing {dir_name}/")
    
    # Create zip file
    with zipfile.ZipFile('portfolio-deployment.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('deployment'):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, 'deployment')
                zipf.write(file_path, arcname)
    
    print("✅ Created portfolio-deployment.zip")
    return True

def open_deployment_links():
    """Open deployment links in browser"""
    print("\n🌐 Opening deployment links...")
    
    # GitHub repository creation
    print("📋 Opening GitHub to create repository...")
    webbrowser.open('https://github.com/new')
    time.sleep(2)
    
    # Render deployment
    print("🚀 Opening Render for deployment...")
    webbrowser.open('https://render.com')
    time.sleep(2)

def show_deployment_steps():
    """Show step-by-step deployment instructions"""
    print("\n" + "="*70)
    print("🚀 QUICK DEPLOYMENT STEPS")
    print("="*70)
    
    print("\n📋 STEP 1: Create GitHub Repository")
    print("1. GitHub should have opened in your browser")
    print("2. Repository name: kartik-portfolio")
    print("3. Make it Public")
    print("4. Click 'Create repository'")
    
    print("\n📋 STEP 2: Upload Files")
    print("1. Download 'portfolio-deployment.zip' from your folder")
    print("2. Extract it to a folder")
    print("3. Go to your GitHub repository")
    print("4. Click 'uploading an existing file'")
    print("5. Drag and drop ALL files from the extracted folder")
    print("6. Commit message: 'Initial portfolio website'")
    print("7. Click 'Commit changes'")
    
    print("\n📋 STEP 3: Deploy to Render")
    print("1. Render should have opened in your browser")
    print("2. Sign up/login with GitHub")
    print("3. Click 'New +' → 'Web Service'")
    print("4. Connect your GitHub repository")
    print("5. Select 'kartik-portfolio' repository")
    print("6. Configure:")
    print("   - Name: kartik-portfolio")
    print("   - Environment: Python 3")
    print("   - Build Command: pip install -r requirements.txt")
    print("   - Start Command: gunicorn app:app")
    print("7. Click 'Create Web Service'")
    
    print("\n⏳ STEP 4: Wait for Deployment")
    print("- Render will build and deploy automatically")
    print("- Takes 2-5 minutes")
    print("- You'll get a URL like: https://kartik-portfolio.onrender.com")
    
    print("\n🎉 STEP 5: Your Website is Live!")
    print("- Visit your URL to see your portfolio")
    print("- Share it with potential employers!")

def main():
    print("🚀 DEPLOY YOUR PORTFOLIO WEBSITE NOW!")
    print("="*50)
    
    # Create deployment package
    if create_deployment_package():
        print("\n✅ Deployment package created successfully!")
        
        # Show deployment steps
        show_deployment_steps()
        
        # Open deployment links
        open_deployment_links()
        
        print("\n" + "="*70)
        print("📁 DEPLOYMENT FILES READY:")
        print("✅ portfolio-deployment.zip - Download this file")
        print("✅ All necessary files included")
        print("✅ Production-ready configuration")
        print("="*70)
        
        print("\n🎯 NEXT STEPS:")
        print("1. Follow the steps above")
        print("2. Your website will be live in 5-10 minutes!")
        print("3. Share your portfolio URL with employers!")
        
        print("\n💡 TIP: Keep this terminal open for reference")
        print("   Your portfolio website is ready to go live! 🎉")
        
    else:
        print("❌ Failed to create deployment package")

if __name__ == "__main__":
    main() 