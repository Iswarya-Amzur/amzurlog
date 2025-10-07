@echo off
REM AmzurLog Package Builder for Windows
REM ====================================

echo 🚀 AmzurLog Package Builder
echo ================================

REM Check if we're in the right directory
if not exist "setup.py" if not exist "pyproject.toml" (
    echo ❌ Error: No setup.py or pyproject.toml found!
    echo Please run this script from the package root directory.
    exit /b 1
)

echo.
echo 🧹 Cleaning previous build artifacts...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist" 
if exist "amzurlog.egg-info" rmdir /s /q "amzurlog.egg-info"

echo.
echo 📦 Installing build dependencies...
pip install build twine wheel

echo.
echo 🧪 Running tests...
if exist "test_amzurlog.py" (
    python test_amzurlog.py
    if errorlevel 1 (
        echo ❌ Tests failed!
        exit /b 1
    )
) else (
    echo ⚠️ No tests found, skipping...
)

echo.
echo 📦 Building package...
python -m build
if errorlevel 1 (
    echo ❌ Build failed!
    exit /b 1
)

echo.
echo 🔍 Checking package...
python -m twine check dist/*
if errorlevel 1 (
    echo ❌ Package check failed!
    exit /b 1
)

echo.
echo 🎉 Package built successfully!
echo.
echo Next steps:
echo 1. Test the package locally:
echo    pip install dist/amzurlog-*.whl
echo.
echo 2. Upload to TestPyPI (optional):
echo    python -m twine upload --repository testpypi dist/*
echo.
echo 3. Upload to PyPI:
echo    python -m twine upload dist/*

echo.
echo 📦 Built packages:
dir dist /b