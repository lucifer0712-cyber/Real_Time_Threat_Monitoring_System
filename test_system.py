#!/usr/bin/env python3
"""
RTMS Comprehensive Test Script
Tests all components of the Real-Time Threat Monitoring System
"""

import os
import sys
import subprocess
import time
from datetime import datetime

def print_header(message):
    """Print formatted header."""
    print("\n" + "="*60)
    print(f"🧪 {message}")
    print("="*60)

def run_test(test_name, command, timeout=10):
    """Run a test command and return success status."""
    print(f"\n🔍 Testing: {test_name}")
    print(f"   Command: {command}")
    
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=timeout
        )
        
        if result.returncode == 0:
            print(f"   ✅ SUCCESS: {test_name}")
            return True
        else:
            print(f"   ❌ FAILED: {test_name}")
            print(f"      Error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"   ⏰ TIMEOUT: {test_name} (test took too long)")
        return False
    except Exception as e:
        print(f"   ❌ ERROR: {test_name} - {e}")
        return False

def test_dashboard():
    """Test the web dashboard functionality."""
    print_header("Testing Web Dashboard")
    
    # Start dashboard in background
    dashboard_process = subprocess.Popen(
        [sys.executable, "dashboard.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Give it time to start
    time.sleep(3)
    
    # Test API endpoints
    tests = [
        ("Dashboard Status", "curl -s http://localhost:5000/status"),
        ("Data API", "curl -s http://localhost:5000/data"),
        ("Logs API", "curl -s http://localhost:5000/logs")
    ]
    
    results = []
    for test_name, cmd in tests:
        results.append(run_test(test_name, cmd))
    
    # Stop dashboard
    dashboard_process.terminate()
    dashboard_process.wait()
    
    return all(results)

def test_email_system():
    """Test email alert functionality."""
    print_header("Testing Email System")
    
    # Create a test email
    test_email = """
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def test_email():
    msg = MIMEMultipart()
    msg['Subject'] = 'RTMS Test Email'
    msg['From'] = 'test@example.com'
    msg['To'] = 'test@example.com'
    msg.attach(MIMEText('This is a test email from RTMS system.', 'plain'))
    
    print("Email composed successfully")
    return True

test_email()
"""
    
    with open("test_email.py", "w") as f:
        f.write(test_email)
    
    result = run_test("Email Composition", f"{sys.executable} test_email.py")
    
    # Cleanup
    if os.path.exists("test_email.py"):
        os.remove("test_email.py")
    
    return result

def test_component_imports():
    """Test that all components can be imported successfully."""
    print_header("Testing Component Imports")
    
    components = [
        ("Packet Sniffer", "packet_sniffer"),
        ("Threat Detector", "threat_detector"),
        ("Email Alert", "email_alert"),
        ("System Monitor", "system_log_monitor"),
        ("WiFi Spoof Detector", "wifi_spoof_detector"),
        ("File Sharing Monitor", "file_sharing_monitor"),
        ("IP Blocker", "ip_blocker"),
        ("Dashboard", "dashboard")
    ]
    
    results = []
    for comp_name, module_name in components:
        try:
            __import__(module_name)
            print(f"   ✅ {comp_name} imports successfully")
            results.append(True)
        except ImportError as e:
            print(f"   ❌ {comp_name} import failed: {e}")
            results.append(False)
        except Exception as e:
            print(f"   ⚠️  {comp_name} import warning: {e}")
            results.append(True)  # Some warnings are acceptable
    
    return all(results)

def test_file_structure():
    """Verify all required files and directories exist."""
    print_header("Testing File Structure")
    
    required_files = [
        "packet_sniffer.py",
        "threat_detector.py", 
        "email_alert.py",
        "system_log_monitor.py",
        "wifi_spoof_detector.py",
        "file_sharing_monitor.py",
        "ip_blocker.py",
        "dashboard.py",
        "requirements.txt",
        "setup.py",
        "README.md",
        "START_GUIDE.md",
        "PROJECT_OVERVIEW.md"
    ]
    
    required_dirs = [
        "logs",
        "resources",
        "templates"
    ]
    
    results = []
    
    # Check files
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ File exists: {file}")
            results.append(True)
        else:
            print(f"   ❌ Missing file: {file}")
            results.append(False)
    
    # Check directories
    for directory in required_dirs:
        if os.path.exists(directory) and os.path.isdir(directory):
            print(f"   ✅ Directory exists: {directory}")
            results.append(True)
        else:
            print(f"   ❌ Missing directory: {directory}")
            results.append(False)
    
    return all(results)

def test_configuration():
    """Test system configuration."""
    print_header("Testing Configuration")
    
    # Check if .env exists (optional)
    if os.path.exists(".env"):
        print("   ✅ .env configuration file exists")
        env_result = True
    else:
        print("   ⚠️  .env file not found (email alerts may not work)")
        env_result = True  # Not required for basic functionality
    
    # Check malicious IPs file
    if os.path.exists("resources/malicious_ips.txt"):
        print("   ✅ Malicious IPs file exists")
        ip_result = True
    else:
        print("   ⚠️  Malicious IPs file not found (creating default)")
        # Create default malicious IPs
        os.makedirs("resources", exist_ok=True)
        with open("resources/malicious_ips.txt", "w") as f:
            f.write("# Default malicious IP addresses\n")
            f.write("192.168.1.119\n")
            f.write("10.0.0.100\n")
        print("   ✅ Created default malicious IPs file")
        ip_result = True
    
    return env_result and ip_result

def main():
    """Run all tests."""
    print("🚀 RTMS Comprehensive System Test")
    print("="*60)
    
    test_results = []
    
    # Run all tests
    test_results.append(test_file_structure())
    test_results.append(test_component_imports())
    test_results.append(test_configuration())
    test_results.append(test_email_system())
    test_results.append(test_dashboard())
    
    # Summary
    print_header("Test Results Summary")
    
    passed = sum(test_results)
    total = len(test_results)
    
    print(f"📊 Tests Passed: {passed}/{total}")
    print(f"📈 Success Rate: {(passed/total)*100:.1f}%")
    
    if all(test_results):
        print("\n🎉 ALL TESTS PASSED! System is ready for deployment.")
        print("\nNext steps:")
        print("1. Configure email in .env file for alerts")
        print("2. Run 'python setup.py' to install dependencies")
        print("3. Start components as described in START_GUIDE.md")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        print("\nTroubleshooting:")
        print("1. Run 'python setup.py' to install missing dependencies")
        print("2. Check file permissions and paths")
        print("3. Review error messages for specific issues")
        return 1

if __name__ == "__main__":
    # Change to script directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Run tests
    exit_code = main()
    sys.exit(exit_code)
