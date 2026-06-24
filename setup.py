import subprocess
import sys
import os

def install_requirements():
    """Install required packages from requirements.txt"""
    try:
        print("Installing dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False
    return True

def check_pywin32_installation():
    """Check if pywin32 is properly installed and register if needed"""
    try:
        import win32evtlog
        print("✅ pywin32 is installed and working")
        return True
    except ImportError as e:
        print(f"❌ pywin32 import error: {e}")
        print("Trying to register pywin32...")
        try:
            # Try to register pywin32
            import win32com.client
            print("✅ pywin32 registered successfully")
            return True
        except Exception as reg_error:
            print(f"❌ Failed to register pywin32: {reg_error}")
            return False

def main():
    print("🚀 Setting up Real-Time Threat Monitoring System")
    print("=" * 50)
    
    # Change to the sniffing directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Install requirements
    if not install_requirements():
        return
    
    # Check pywin32 specifically (needs special handling on Windows)
    if not check_pywin32_installation():
        print("\n⚠️  Note: pywin32 might need manual registration.")
        print("   Run this command as Administrator if issues persist:")
        print("   python -m pip install pywin32 --force-reinstall")
        print("   Then run: python Scripts\\pywin32_postinstall.py -install")
    
    print("\n" + "=" * 50)
    print("✅ Setup completed!")
    print("\nNext steps:")
    print("1. Edit the .env file with your email credentials")
    print("2. Run individual modules to test:")
    print("   - python packet_sniffer.py")
    print("   - python threat_detector.py") 
    print("   - python system_log_monitor.py")
    print("   - python dashboard.py")
    print("3. Run as Administrator for full functionality")

if __name__ == "__main__":
    main()
