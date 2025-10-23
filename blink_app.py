"""
Main BlinkSync application class
Coordinates all components and manages the overall application behavior
"""

from PyQt5.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QAction, QMessageBox
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QIcon

from config_manager import ConfigManager
from realistic_eye import RealisticEyeWidget
from screen_overlay import ScreenDimmingOverlay
from settings_window import SettingsWindow
from reminder_dialog import ReminderDialog
from screen_tracker import ScreenTimeTracker


class BlinkSyncApp:
    """Main application class for BlinkSync"""
    
    def __init__(self):
        # Initialize configuration
        self.config = ConfigManager()
        
        # Initialize components
        self.eye_widget = None
        self.overlay = None
        self.settings_window = None
        self.reminder_dialog = None
        self.screen_tracker = None
        
        # Timers
        self.reminder_timer = QTimer()
        self.snooze_timer = QTimer()
        
        # State
        self.is_hidden = False
        self.reminder_snoozed = False
        
        # Setup application
        self.setup_application()
        
    def setup_application(self):
        """Setup the main application components"""
        # Create realistic eye widget
        self.eye_widget = RealisticEyeWidget(self.config)
        self.eye_widget.settings_requested.connect(self.show_settings)
        self.eye_widget.hide_requested.connect(self.toggle_eye_visibility)
        
        # Create screen dimming overlay
        self.overlay = ScreenDimmingOverlay(self.config)
        
        # Create screen time tracker
        self.screen_tracker = ScreenTimeTracker(self.config)
        
        # Setup reminder system
        self.setup_reminder_system()
        
        # Connect eye blink to screen dimming
        self.eye_widget.blink_timer.timeout.connect(self.on_eye_blink)
        
    def setup_reminder_system(self):
        """Setup the 20-20-20 reminder system"""
        # Create reminder dialog
        self.reminder_dialog = ReminderDialog()
        self.reminder_dialog.snooze_requested.connect(self.snooze_reminder)
        self.reminder_dialog.dismissed.connect(self.dismiss_reminder)
        
        # Setup reminder timer
        self.reminder_timer.timeout.connect(self.show_reminder)
        self.update_reminder_interval()
        
        # Setup snooze timer
        self.snooze_timer.timeout.connect(self.reset_snooze)
        self.snooze_timer.setSingleShot(True)
        
    def show(self):
        """Show the main application"""
        if self.eye_widget:
            self.eye_widget.show()
            
        # Start reminder timer if enabled
        if self.config.get("reminder_enabled", True):
            self.reminder_timer.start()
            
    def hide(self):
        """Hide the main application"""
        if self.eye_widget:
            self.eye_widget.hide()
            
        if self.overlay:
            self.overlay.hide()
            
        # Stop timers
        self.reminder_timer.stop()
        self.snooze_timer.stop()
        
        if self.screen_tracker:
            self.screen_tracker.stop_tracking()
            
    def on_eye_blink(self):
        """Handle eye blink event"""
        if self.overlay and not self.is_hidden:
            self.overlay.show_dim()
            
    def show_settings(self):
        """Show the settings window"""
        if not self.settings_window:
            self.settings_window = SettingsWindow(self.config)
            self.settings_window.settings_changed.connect(self.on_settings_changed)
            
        self.settings_window.show()
        self.settings_window.raise_()
        self.settings_window.activateWindow()
        
    def on_settings_changed(self):
        """Handle settings changes"""
        # Update eye widget
        if self.eye_widget:
            self.eye_widget.update_blink_interval()
            
        # Update reminder interval
        self.update_reminder_interval()
        
        # Update overlay
        if self.overlay:
            self.overlay.update_dimming_intensity()
            
    def update_reminder_interval(self):
        """Update reminder interval based on config"""
        if self.config.get("reminder_enabled", True):
            interval = self.config.get("reminder_interval", 20.0)
            self.reminder_timer.setInterval(int(interval * 60 * 1000))  # Convert to milliseconds
            if not self.reminder_snoozed:
                self.reminder_timer.start()
        else:
            self.reminder_timer.stop()
            
    def show_reminder(self):
        """Show the 20-20-20 reminder"""
        if self.reminder_dialog and not self.is_hidden:
            self.reminder_dialog.show_reminder()
            
    def snooze_reminder(self):
        """Snooze the reminder for 5 minutes"""
        self.reminder_snoozed = True
        self.reminder_timer.stop()
        self.snooze_timer.setInterval(5 * 60 * 1000)  # 5 minutes
        self.snooze_timer.start()
        
    def dismiss_reminder(self):
        """Dismiss the current reminder"""
        # Restart the reminder timer
        self.update_reminder_interval()
        
    def reset_snooze(self):
        """Reset snooze state"""
        self.reminder_snoozed = False
        self.update_reminder_interval()
        
    def toggle_eye_visibility(self):
        """Toggle eye visibility"""
        if self.eye_widget:
            if self.is_hidden:
                self.eye_widget.show()
                self.is_hidden = False
            else:
                self.eye_widget.hide()
                self.is_hidden = True
                
    def close(self):
        """Close the application"""
        # Save final configuration
        self.config.save_config()
        
        # Stop all timers
        if self.eye_widget:
            self.eye_widget.hide()
            
        if self.overlay:
            self.overlay.hide()
            
        self.reminder_timer.stop()
        self.snooze_timer.stop()
        
        if self.screen_tracker:
            self.screen_tracker.stop_tracking()
            
        # Close all windows
        QApplication.quit()
