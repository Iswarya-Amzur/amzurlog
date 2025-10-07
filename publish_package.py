#!/usr/bin/env python3
"""
AmzurLog Package Publisher
==========================

Script to publish AmzurLog to PyPI.
"""

import os
import sys
import subprocess
import getpass
from pathlib import Path

def run_command(command, description="", capture_output=True):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}")
    print(f"Running: {command}")
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            check=True, 
            capture_output=capture_output, 
            text=True
        )
        if capture_output and result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        if capture_output:
            if e.stdout:
                print(f"STDOUT: {e.stdout}")
            if e.stderr:
                print(f"STDERR: {e.stderr}")
        return False

def check_requirements():
    """Check if all requirements are met"""
    print("🔍 Checking requirements...")
    
    # Check if dist directory exists and has files
    if not os.path.exists('dist'):
        print("❌ No dist/ directory found. Please build the package first.")
        return False
    
    dist_files = list(Path('dist').glob('*'))
    if not dist_files:
        print("❌ No files in dist/ directory. Please build the package first.")
        return False
    
    print(f"✅ Found {len(dist_files)} files in dist/:")
    for file in dist_files:
        print(f"   {file.name}")
    
    # Check if twine is installed
    try:
        subprocess.run(['twine', '--version'], check=True, capture_output=True)
        print("✅ Twine is installed")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Twine is not installed. Installing...")
        if not run_command("pip install twine", "Installing twine"):
            return False
    
    return True

def test_upload():
    """Upload to TestPyPI for testing"""
    print("🧪 Uploading to TestPyPI...")
    print("This allows you to test the package before uploading to the real PyPI.")
    
    confirm = input("Do you want to upload to TestPyPI? (y/N): ").lower().strip()
    if confirm != 'y':
        print("Skipping TestPyPI upload.")
        return True
    
    print("\nYou'll need TestPyPI credentials.")
    print("Create an account at: https://test.pypi.org/")
    print("Generate an API token at: https://test.pypi.org/manage/account/token/")
    
    return run_command(
        "python -m twine upload --repository testpypi dist/*",
        "Uploading to TestPyPI",
        capture_output=False
    )

def production_upload():
    """Upload to production PyPI"""
    print("🚀 Uploading to PyPI...")
    print("This will make your package available to everyone!")
    
    print("\n⚠️  WARNING: This will publish your package to the public PyPI!")
    print("Make sure you've tested it thoroughly on TestPyPI first.")
    
    confirm = input("Are you sure you want to upload to PyPI? (y/N): ").lower().strip()
    if confirm != 'y':
        print("Upload cancelled.")
        return False
    
    print("\nYou'll need PyPI credentials.")
    print("Create an account at: https://pypi.org/")
    print("Generate an API token at: https://pypi.org/manage/account/token/")
    
    return run_command(
        "python -m twine upload dist/*",
        "Uploading to PyPI",
        capture_output=False
    )

def verify_upload():
    """Verify the package was uploaded successfully"""
    print("🔍 Verifying upload...")
    
    package_name = "amzurlog"
    
    print(f"\nTo verify the upload, try installing the package:")
    print(f"   pip install {package_name}")
    print(f"\nOr check the package page:")
    print(f"   https://pypi.org/project/{package_name}/")
    
    return True

def main():
    """Main publishing process"""
    print("🚀 AmzurLog Package Publisher")
    print("=" * 50)
    
    if not check_requirements():
        sys.exit(1)
    
    # Show current package version
    try:
        from amzurlog import __version__
        print(f"\n📦 Package version: {__version__}")
    except ImportError:
        print("⚠️  Could not determine package version")
    
    print("\n" + "="*50)
    print("Publishing Options:")
    print("1. Test upload (TestPyPI) - Recommended first")
    print("2. Production upload (PyPI) - Final publication")
    print("3. Both (TestPyPI then PyPI)")
    print("4. Exit")
    
    while True:
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == '1':
            if test_upload():
                print("\n✅ TestPyPI upload completed!")
                print("\nTo test the package:")
                print("   pip install -i https://test.pypi.org/simple/ amzurlog")
            break
            
        elif choice == '2':
            if production_upload():
                print("\n✅ PyPI upload completed!")
                verify_upload()
            break
            
        elif choice == '3':
            if test_upload():
                print("\n✅ TestPyPI upload completed!")
                input("\nPress Enter to continue to PyPI upload...")
                if production_upload():
                    print("\n✅ PyPI upload completed!")
                    verify_upload()
            break
            
        elif choice == '4':
            print("Exiting...")
            sys.exit(0)
            
        else:
            print("Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()