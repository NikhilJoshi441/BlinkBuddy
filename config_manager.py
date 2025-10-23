"""
Configuration management for BlinkSync
Handles loading and saving user preferences
"""

import json
import os
from typing import Dict, Any


class ConfigManager:
    """Manages application configuration and user preferences"""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.default_config = {
            "eye_color": "blue",
            "eye_size": "medium",
            "blink_interval": 5.0,  # seconds
            "dimming_intensity": 0.3,  # 0-1 scale
            "reminder_enabled": True,
            "reminder_interval": 20.0,  # minutes
            "mouse_following": True,
            "window_position": {"x": 100, "y": 100},
            "screen_time_today": 0.0,  # hours
            "last_reset_date": ""
        }
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file or return defaults"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                # Merge with defaults to ensure all keys exist
                merged_config = self.default_config.copy()
                merged_config.update(config)
                return merged_config
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading config: {e}")
                return self.default_config.copy()
        else:
            return self.default_config.copy()
    
    def save_config(self) -> bool:
        """Save current configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            return True
        except IOError as e:
            print(f"Error saving config: {e}")
            return False
    
    def get(self, key: str, default=None):
        """Get a configuration value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set a configuration value"""
        self.config[key] = value
    
    def update(self, updates: Dict[str, Any]) -> None:
        """Update multiple configuration values"""
        self.config.update(updates)
    
    def reset_to_defaults(self) -> None:
        """Reset configuration to default values"""
        self.config = self.default_config.copy()
