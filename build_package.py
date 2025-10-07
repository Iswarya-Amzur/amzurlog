#!/usr/bin/env python3
"""
AmzurLog Package Builder
========================

Script to build and package AmzurLog for distribution.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description=""):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}")
    print(f"Running: {command}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        if e.stdout:
            print(f"STDOUT: {e.stdout}")
        if e.stderr:
            print(f"STDERR: {e.stderr}")
        return False

def clean_build():
    """Clean previous build artifacts"""
    print("🧹 Cleaning previous build artifacts...")
    
    dirs_to_clean = ['build', 'dist', 'amzurlog.egg-info']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"   Removed {dir_name}/")
    
    # Clean __pycache__ directories
    for root, dirs, files in os.walk('.'):
        for dir_name in dirs[:]:
            if dir_name == '__pycache__':
                shutil.rmtree(os.path.join(root, dir_name))
                dirs.remove(dir_name)

def install_dependencies():
    """Install build dependencies"""
    dependencies = ['build', 'twine', 'wheel']
    
    for dep in dependencies:
        if not run_command(f"pip install {dep}", f"Installing {dep}"):
            return False
    return True

def run_tests():
    """Run tests before building"""
    print("🧪 Running tests...")
    
    if os.path.exists('test_amzurlog.py'):
        return run_command("python test_amzurlog.py", "Running main tests")
    else:
        print("⚠️  No tests found, skipping...")
        return True

def build_package():
    """Build the package"""
    print("📦 Building package...")
    
    # Build using modern build system
    if not run_command("python -m build", "Building with python -m build"):
        # Fallback to setup.py
        if not run_command("python setup.py sdist bdist_wheel", "Building with setup.py"):
            return False
    
    return True

def check_package():
    """Check the built package"""
    print("🔍 Checking package...")
    
    return run_command("python -m twine check dist/*", "Checking package with twine")

def main():
    """Main build process"""
    print("🚀 AmzurLog Package Builder")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('setup.py') and not os.path.exists('pyproject.toml'):
        print("❌ Error: No setup.py or pyproject.toml found!")
        print("Please run this script from the package root directory.")
        sys.exit(1)
    
    steps = [
        ("Clean build artifacts", clean_build),
        ("Install dependencies", install_dependencies),
        ("Run tests", run_tests),
        ("Build package", build_package),
        ("Check package", check_package),
    ]
    
    for step_name, step_func in steps:
        print(f"\n{'='*20} {step_name} {'='*20}")
        if not step_func():
            print(f"❌ {step_name} failed!")
            sys.exit(1)
        print(f"✅ {step_name} completed successfully!")
    
    print("\n🎉 Package built successfully!")
    print("\nNext steps:")
    print("1. Test the package locally:")
    print("   pip install dist/amzurlog-*.whl")
    print("\n2. Upload to TestPyPI (optional):")
    print("   python -m twine upload --repository testpypi dist/*")
    print("\n3. Upload to PyPI:")
    print("   python -m twine upload dist/*")
    
    # List built files
    if os.path.exists('dist'):
        print("\n📦 Built packages:")
        for file in os.listdir('dist'):
            file_path = os.path.join('dist', file)
            size = os.path.getsize(file_path)
            print(f"   {file} ({size:,} bytes)")

if __name__ == "__main__":
    main()