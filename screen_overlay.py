"""
Screen dimming overlay for BlinkSync
Creates a semi-transparent overlay that dims the screen during blinks
"""

from PyQt5.QtWidgets import QWidget, QApplication
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QPainter, QColor, QScreen


class ScreenDimmingOverlay(QWidget):
    """Fullscreen overlay that dims the screen"""
    
    def __init__(self, config_manager, parent=None):
        super().__init__(parent)
        self.config = config_manager
        self.setup_overlay()
        self.setup_animation()
        
    def setup_overlay(self):
        """Setup overlay properties"""
        # Set window properties for fullscreen overlay
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_NoSystemBackground)
        
        # Get primary screen geometry
        screen = QApplication.primaryScreen()
        if screen:
            self.setGeometry(screen.geometry())
        else:
            # Fallback to a large size
            self.setGeometry(0, 0, 1920, 1080)
            
        # Set initial opacity
        self.setWindowOpacity(0.0)
        
    def setup_animation(self):
        """Setup fade in/out animation"""
        self.fade_animation = QPropertyAnimation(self, b"windowOpacity")
        self.fade_animation.setDuration(400)  # 400ms total animation
        self.fade_animation.setEasingCurve(QEasingCurve.InOutQuad)
        
    def show_dim(self):
        """Show dimming overlay with animation"""
        if not self.isVisible():
            self.show()
            
        # Get dimming intensity from config
        intensity = self.config.get("dimming_intensity", 0.3)
        
        # Animate fade in
        self.fade_animation.setStartValue(0.0)
        self.fade_animation.setEndValue(intensity)
        self.fade_animation.finished.connect(self.start_fade_out)
        self.fade_animation.start()
        
    def start_fade_out(self):
        """Start fade out animation"""
        # Disconnect previous finished signal
        self.fade_animation.finished.disconnect()
        
        # Animate fade out
        self.fade_animation.setStartValue(self.windowOpacity())
        self.fade_animation.setEndValue(0.0)
        self.fade_animation.finished.connect(self.hide_overlay)
        self.fade_animation.start()
        
    def hide_overlay(self):
        """Hide the overlay"""
        self.fade_animation.finished.disconnect()
        self.hide()
        
    def paintEvent(self, event):
        """Paint the dimming overlay"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Fill entire screen with semi-transparent black
        painter.fillRect(self.rect(), QColor(0, 0, 0, 100))
        
    def update_dimming_intensity(self):
        """Update dimming intensity based on config"""
        # This will be called when config changes
        pass
