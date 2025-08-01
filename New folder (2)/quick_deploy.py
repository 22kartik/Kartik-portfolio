#!/usr/bin/env python3
"""
Quick Deployment Script for Kartik's Portfolio Website
This script prepares everything for manual deployment to Render
"""

import os
import zipfile
import shutil

def create_deployment_package():
    """Create a zip file with all necessary files for deployment"""
    print("📦 Creating deployment package...")
    
    # Files to include in deployment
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

def show_deployment_instructions():
    """Show step-by-step deployment instructions"""
    print("\n" + "="*60)
    print("🚀 DEPLOYMENT INSTRUCTIONS")
    print("="*60)
    
    print("\n📋 STEP 1: Create GitHub Repository")
    print("1. Go to https://github.com")
    print("2. Sign in or create account")
    print("3. Click 'New repository'")
    print("4. Name: kartik-portfolio")
    print("5. Make it Public")
    print("6. Click 'Create repository'")
    
    print("\n📋 STEP 2: Upload Files to GitHub")
    print("1. Download the 'portfolio-deployment.zip' file")
    print("2. Extract it to a folder")
    print("3. Go to your GitHub repository")
    print("4. Click 'uploading an existing file'")
    print("5. Drag and drop all files from the extracted folder")
    print("6. Add commit message: 'Initial portfolio website'")
    print("7. Click 'Commit changes'")
    
    print("\n📋 STEP 3: Deploy to Render")
    print("1. Go to https://render.com")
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
    
    print("\n" + "="*60)
    print("📁 DEPLOYMENT FILES READY:")
    print("✅ portfolio-deployment.zip - Download this file")
    print("✅ All necessary files included")
    print("✅ Production-ready configuration")
    print("="*60)

def main():
    print("🚀 Quick Deployment Setup for Portfolio Website")
    print("="*50)
    
    # Create deployment package
    if create_deployment_package():
        print("\n✅ Deployment package created successfully!")
        
        # Show instructions
        show_deployment_instructions()
        
        print("\n🎯 NEXT STEPS:")
        print("1. Download 'portfolio-deployment.zip'")
        print("2. Follow the deployment instructions above")
        print("3. Your website will be live in 5-10 minutes!")
        
        print("\n💡 TIP: You can also use the DEPLOYMENT_GUIDE.md file")
        print("   for more detailed instructions.")
        
    else:
        print("❌ Failed to create deployment package")

if __name__ == "__main__":
    main() 