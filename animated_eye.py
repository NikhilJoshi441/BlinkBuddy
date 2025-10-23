"""
Animated eye widget for BlinkSync
Creates a customizable blinking eye with mouse-following pupil
"""

from PyQt5.QtWidgets import QWidget, QMenu, QAction
from PyQt5.QtCore import Qt, QTimer, QPoint, pyqtSignal, QRect
from PyQt5.QtGui import QPainter, QPen, QBrush, QColor, QFont, QCursor
import math


class AnimatedEye(QWidget):
    """Custom widget that displays an animated blinking eye"""
    
    # Signals
    settings_requested = pyqtSignal()
    hide_requested = pyqtSignal()
    
    def __init__(self, config_manager, parent=None):
        super().__init__(parent)
        self.config = config_manager
        self.setup_eye()
        self.setup_animation()
        self.setup_context_menu()
        
        # Animation state
        self.is_blinking = False
        self.blink_progress = 0.0
        self.last_mouse_pos = QPoint()
        
    def setup_eye(self):
        """Initialize eye appearance and behavior"""
        # Set window properties for always-on-top floating window
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_NoSystemBackground)
        
        # Set initial size based on configuration
        size = self.get_eye_size()
        self.setFixedSize(size, size)
        
        # Enable mouse tracking for pupil following
        self.setMouseTracking(True)
        
        # Set initial position
        pos = self.config.get("window_position", {"x": 100, "y": 100})
        self.move(pos["x"], pos["y"])
        
    def setup_animation(self):
        """Setup animation timers"""
        # Blink animation timer
        self.blink_timer = QTimer()
        self.blink_timer.timeout.connect(self.update_blink_animation)
        self.blink_timer.setInterval(16)  # ~60 FPS
        
        # Blink interval timer
        self.blink_interval_timer = QTimer()
        self.blink_interval_timer.timeout.connect(self.start_blink)
        self.update_blink_interval()
        
        # Mouse tracking timer for pupil following
        self.mouse_timer = QTimer()
        self.mouse_timer.timeout.connect(self.update_mouse_position)
        self.mouse_timer.setInterval(50)  # Update every 50ms
        
    def setup_context_menu(self):
        """Setup right-click context menu"""
        self.context_menu = QMenu(self)
        
        # Settings action
        settings_action = QAction("Settings", self)
        settings_action.triggered.connect(self.settings_requested.emit)
        self.context_menu.addAction(settings_action)
        
        # Hide action
        hide_action = QAction("Hide Eye", self)
        hide_action.triggered.connect(self.hide_requested.emit)
        self.context_menu.addAction(hide_action)
        
        # Separator
        self.context_menu.addSeparator()
        
        # Exit action
        exit_action = QAction("Exit BlinkSync", self)
        exit_action.triggered.connect(self.close)
        self.context_menu.addAction(exit_action)
        
    def get_eye_size(self):
        """Get eye size based on configuration"""
        size_config = self.config.get("eye_size", "medium")
        size_map = {
            "small": 60,
            "medium": 80,
            "large": 100
        }
        return size_map.get(size_config, 80)
    
    def get_eye_color(self):
        """Get eye color based on configuration"""
        color_config = self.config.get("eye_color", "blue")
        color_map = {
            "blue": QColor(100, 150, 255),
            "brown": QColor(139, 69, 19),
            "green": QColor(34, 139, 34),
            "grey": QColor(128, 128, 128)
        }
        return color_map.get(color_config, QColor(100, 150, 255))
    
    def update_blink_interval(self):
        """Update blink interval based on configuration"""
        interval = self.config.get("blink_interval", 5.0)
        self.blink_interval_timer.setInterval(int(interval * 1000))
        self.blink_interval_timer.start()
        
    def start_blink(self):
        """Start a blink animation"""
        if not self.is_blinking:
            self.is_blinking = True
            self.blink_progress = 0.0
            self.blink_timer.start()
            
    def update_blink_animation(self):
        """Update blink animation progress"""
        if self.is_blinking:
            self.blink_progress += 0.1  # Adjust speed as needed
            if self.blink_progress >= 1.0:
                self.blink_progress = 0.0
                self.is_blinking = False
                self.blink_timer.stop()
            self.update()
            
    def update_mouse_position(self):
        """Update mouse position for pupil following"""
        if self.config.get("mouse_following", True):
            self.last_mouse_pos = QCursor.pos()
            self.update()
            
    def mousePressEvent(self, event):
        """Handle mouse press for dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
            
    def mouseMoveEvent(self, event):
        """Handle mouse move for dragging"""
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_position'):
            self.move(event.globalPos() - self.drag_position)
            # Save position to config
            pos = {"x": self.x(), "y": self.y()}
            self.config.set("window_position", pos)
            event.accept()
            
    def mouseReleaseEvent(self, event):
        """Handle mouse release"""
        if event.button() == Qt.RightButton:
            self.context_menu.exec_(event.globalPos())
            
    def paintEvent(self, event):
        """Paint the eye widget"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Get widget dimensions
        width = self.width()
        height = self.height()
        center_x = width // 2
        center_y = height // 2
        
        # Draw eye outline
        eye_color = self.get_eye_color()
        painter.setPen(QPen(eye_color, 3))
        painter.setBrush(QBrush(QColor(255, 255, 255)))
        
        # Calculate eye shape based on blink progress
        if self.is_blinking:
            # During blink, make eye more oval/closed
            blink_factor = abs(math.sin(self.blink_progress * math.pi))
            eye_height = int(height * (1 - blink_factor * 0.7))
            eye_rect = QRect(center_x - width//2, center_y - eye_height//2, width, eye_height)
        else:
            eye_rect = QRect(center_x - width//2, center_y - height//2, width, height)
            
        painter.drawEllipse(eye_rect)
        
        # Draw pupil
        if not self.is_blinking:
            pupil_size = min(width, height) // 4
            
            # Calculate pupil position based on mouse position
            if self.config.get("mouse_following", True):
                # Get mouse position relative to widget
                mouse_pos = self.mapFromGlobal(self.last_mouse_pos)
                pupil_x = center_x + (mouse_pos.x() - center_x) * 0.3
                pupil_y = center_y + (mouse_pos.y() - center_y) * 0.3
                
                # Constrain pupil within eye bounds
                pupil_x = max(center_x - width//3, min(center_x + width//3, pupil_x))
                pupil_y = max(center_y - height//3, min(center_y + height//3, pupil_y))
            else:
                pupil_x = center_x
                pupil_y = center_y
                
            painter.setBrush(QBrush(QColor(0, 0, 0)))
            painter.setPen(QPen(QColor(0, 0, 0)))
            painter.drawEllipse(int(pupil_x - pupil_size//2), int(pupil_y - pupil_size//2), pupil_size, pupil_size)
            
        # Draw eyelid during blink
        if self.is_blinking:
            blink_factor = abs(math.sin(self.blink_progress * math.pi))
            eyelid_y = center_y - int(height * blink_factor * 0.3)
            
            painter.setPen(QPen(eye_color, 2))
            painter.setBrush(QBrush(eye_color))
            painter.drawEllipse(center_x - width//2, eyelid_y - height//4, width, height//2)
            
    def show(self):
        """Show the eye widget and start timers"""
        super().show()
        self.blink_interval_timer.start()
        if self.config.get("mouse_following", True):
            self.mouse_timer.start()
            
    def hide(self):
        """Hide the eye widget and stop timers"""
        super().hide()
        self.blink_interval_timer.stop()
        self.blink_timer.stop()
        self.mouse_timer.stop()
        
    def closeEvent(self, event):
        """Handle close event"""
        self.hide()
        event.accept()
