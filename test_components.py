#!/usr/bin/env python3
"""
Test script for BlinkSync components
Verifies that all modules can be imported and basic functionality works
"""

import sys
import os

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        from config_manager import ConfigManager
        print("+ ConfigManager imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ConfigManager: {e}")
        return False
        
    try:
        from animated_eye import AnimatedEye
        print("+ AnimatedEye imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import AnimatedEye: {e}")
        return False
        
    try:
        from screen_overlay import ScreenDimmingOverlay
        print("+ ScreenDimmingOverlay imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ScreenDimmingOverlay: {e}")
        return False
        
    try:
        from settings_window import SettingsWindow
        print("+ SettingsWindow imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import SettingsWindow: {e}")
        return False
        
    try:
        from reminder_dialog import ReminderDialog
        print("+ ReminderDialog imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ReminderDialog: {e}")
        return False
        
    try:
        from screen_tracker import ScreenTimeTracker
        print("+ ScreenTimeTracker imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ScreenTimeTracker: {e}")
        return False
        
    try:
        from blink_app import BlinkSyncApp
        print("+ BlinkSyncApp imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import BlinkSyncApp: {e}")
        return False
        
    return True

def test_config_manager():
    """Test ConfigManager functionality"""
    print("\nTesting ConfigManager...")
    
    try:
        from config_manager import ConfigManager
        
        # Test with temporary config file
        config = ConfigManager("test_config.json")
        
        # Test get/set
        config.set("test_key", "test_value")
        assert config.get("test_key") == "test_value"
        print("+ Config get/set works")
        
        # Test save/load
        config.save_config()
        config2 = ConfigManager("test_config.json")
        assert config2.get("test_key") == "test_value"
        print("+ Config save/load works")
        
        # Cleanup
        if os.path.exists("test_config.json"):
            os.remove("test_config.json")
            
        return True
        
    except Exception as e:
        print(f"✗ ConfigManager test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("BlinkSync Component Test")
    print("=" * 30)
    
    success = True
    
    # Test imports
    if not test_imports():
        success = False
        
    # Test ConfigManager
    if not test_config_manager():
        success = False
        
    print("\n" + "=" * 30)
    if success:
        print("+ All tests passed! BlinkSync is ready to run.")
        print("\nTo start the application, run:")
        print("  python main.py")
        print("  or")
        print("  run_blinksync.bat")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
