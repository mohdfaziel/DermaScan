"""
DermaScan - Environment Check Script
Verifies that all requirements are met before starting
"""

import sys
import os

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor} - REQUIRES Python 3.8 or higher")
        return False

def check_packages():
    """Check required packages"""
    print("\nChecking required packages...")
    required_packages = [
        'fastapi',
        'uvicorn',
        'tensorflow',
        'PIL',
        'numpy',
        'sklearn'
    ]
    
    missing = []
    for package in required_packages:
        try:
            if package == 'PIL':
                __import__('PIL')
            elif package == 'sklearn':
                __import__('sklearn')
            else:
                __import__(package)
            print(f"✓ {package} - Installed")
        except ImportError:
            print(f"✗ {package} - NOT FOUND")
            missing.append(package)
    
    return len(missing) == 0, missing

def check_model_file():
    """Check if model file exists"""
    print("\nChecking model file...")
    model_path = './models/skin_disease_model.h5'
    if os.path.exists(model_path):
        size = os.path.getsize(model_path) / (1024 * 1024)  # Size in MB
        print(f"✓ Model file found ({size:.2f} MB)")
        return True
    else:
        print("✗ Model file NOT FOUND")
        print("  Please run: python train_model.py")
        return False

def check_dataset():
    """Check if dataset exists"""
    print("\nChecking dataset...")
    train_path = '../dataset/train'
    test_path = '../dataset/test'
    
    train_exists = os.path.exists(train_path)
    test_exists = os.path.exists(test_path)
    
    if train_exists and test_exists:
        try:
            train_classes = len([d for d in os.listdir(train_path) if os.path.isdir(os.path.join(train_path, d))])
            test_classes = len([d for d in os.listdir(test_path) if os.path.isdir(os.path.join(test_path, d))])
            print(f"✓ Dataset found")
            print(f"  Train classes: {train_classes}")
            print(f"  Test classes: {test_classes}")
            return True
        except Exception as e:
            print(f"✗ Error reading dataset: {e}")
            return False
    else:
        if not train_exists:
            print(f"✗ Train dataset NOT FOUND at {train_path}")
        if not test_exists:
            print(f"✗ Test dataset NOT FOUND at {test_path}")
        return False

def check_env_file():
    """Check if .env file exists"""
    print("\nChecking environment file...")
    if os.path.exists('.env'):
        print("✓ .env file found")
        return True
    elif os.path.exists('.env.example'):
        print("⚠ .env file NOT FOUND")
        print("  Please copy .env.example to .env")
        return False
    else:
        print("✗ .env.example NOT FOUND")
        return False

def main():
    print("=" * 60)
    print("DermaScan - Environment Check")
    print("=" * 60)
    
    checks = []
    
    # Run all checks
    checks.append(("Python Version", check_python_version()))
    
    packages_ok, missing = check_packages()
    checks.append(("Required Packages", packages_ok))
    
    checks.append(("Model File", check_model_file()))
    checks.append(("Dataset", check_dataset()))
    checks.append(("Environment File", check_env_file()))
    
    # Summary
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    
    all_passed = all(check[1] for check in checks)
    
    for name, passed in checks:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{name}: {status}")
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All checks passed! You're ready to start the ML service.")
        print("\nTo start the service, run:")
        print("  python app.py")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        
        if not packages_ok and missing:
            print("\nTo install missing packages:")
            print("  pip install -r requirements.txt")
        
        if not checks[2][1]:  # Model file
            print("\nTo train the model:")
            print("  python train_model.py")
        
        if not checks[4][1]:  # Env file
            print("\nTo create .env file:")
            if sys.platform == "win32":
                print("  Copy-Item .env.example .env")
            else:
                print("  cp .env.example .env")
    
    print("=" * 60)
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
