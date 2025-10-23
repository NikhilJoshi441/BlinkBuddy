"""
Screen time tracking for BlinkSync
Tracks total screen time and manages daily statistics
"""

import datetime
from PyQt5.QtCore import QTimer, QObject, pyqtSignal


class ScreenTimeTracker(QObject):
    """Tracks screen time and manages daily statistics"""
    
    # Signal emitted when screen time is updated
    screen_time_updated = pyqtSignal(float)
    
    def __init__(self, config_manager, parent=None):
        super().__init__(parent)
        self.config = config_manager
        self.start_time = datetime.datetime.now()
        self.setup_tracking()
        
    def setup_tracking(self):
        """Setup screen time tracking"""
        # Check if we need to reset daily statistics
        self.check_daily_reset()
        
        # Start tracking timer (update every minute)
        self.tracking_timer = QTimer()
        self.tracking_timer.timeout.connect(self.update_screen_time)
        self.tracking_timer.start(60000)  # Update every minute
        
        # Initial update
        self.update_screen_time()
        
    def check_daily_reset(self):
        """Check if daily statistics need to be reset"""
        today = datetime.date.today().isoformat()
        last_reset = self.config.get("last_reset_date", "")
        
        if last_reset != today:
            # Reset daily statistics
            self.config.set("screen_time_today", 0.0)
            self.config.set("last_reset_date", today)
            self.config.save_config()
            
    def update_screen_time(self):
        """Update current screen time"""
        # Calculate elapsed time since app start
        current_time = datetime.datetime.now()
        elapsed = current_time - self.start_time
        elapsed_hours = elapsed.total_seconds() / 3600.0
        
        # Get today's total screen time
        today_screen_time = self.config.get("screen_time_today", 0.0)
        
        # Update total screen time (session time + previous time)
        total_screen_time = today_screen_time + elapsed_hours
        
        # Save updated screen time
        self.config.set("screen_time_today", total_screen_time)
        self.config.save_config()
        
        # Emit signal
        self.screen_time_updated.emit(total_screen_time)
        
    def get_screen_time_today(self):
        """Get today's total screen time in hours"""
        return self.config.get("screen_time_today", 0.0)
        
    def get_session_time(self):
        """Get current session time in hours"""
        current_time = datetime.datetime.now()
        elapsed = current_time - self.start_time
        return elapsed.total_seconds() / 3600.0
        
    def reset_daily_statistics(self):
        """Reset daily statistics"""
        self.config.set("screen_time_today", 0.0)
        self.config.set("last_reset_date", datetime.date.today().isoformat())
        self.config.save_config()
        self.screen_time_updated.emit(0.0)
        
    def stop_tracking(self):
        """Stop screen time tracking"""
        if hasattr(self, 'tracking_timer'):
            self.tracking_timer.stop()
            
    def start_tracking(self):
        """Start screen time tracking"""
        if hasattr(self, 'tracking_timer'):
            self.tracking_timer.start(60000)
