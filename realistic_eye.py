"""
Realistic Eye Widget for BlinkSync
Creates a lifelike, 3D-looking animated eye with smooth blinking and natural details
"""

from PyQt5.QtWidgets import QWidget, QMenu, QAction
from PyQt5.QtCore import Qt, QTimer, QPoint, pyqtSignal, QRect, QPropertyAnimation, QEasingCurve, QRectF
from PyQt5.QtGui import (QPainter, QPen, QBrush, QColor, QFont, QCursor, 
                         QRadialGradient, QLinearGradient, QConicalGradient, QPainterPath)
import math


class RealisticEyeWidget(QWidget):
    """Realistic eye widget with 3D appearance and smooth animations"""
    
    # Signals
    settings_requested = pyqtSignal()
    hide_requested = pyqtSignal()
    
    def __init__(self, config_manager, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_TransparentForMouseEvents, False)
        self.setMouseTracking(True)
        self.setCursor(Qt.OpenHandCursor)
        self.is_dragging = False
        self.config = config_manager
        self.setup_eye()
        self.setup_animation()
        self.setup_context_menu()
        # Animation state
        self.is_blinking = False
        self.blink_progress = 0.0
        self.last_mouse_pos = QPoint()
        # Eye components
        self.eye_center = QPoint()
        self.eye_radius = 0
        self.pupil_offset = QPoint(0, 0)
        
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
        
        # Calculate eye dimensions
        self.update_eye_dimensions()
        
    def setup_animation(self):
        """Setup animation timers and properties"""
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
        
        # Pupil movement animation
        self.pupil_animation = QPropertyAnimation(self, b"pupil_offset")
        self.pupil_animation.setDuration(200)
        self.pupil_animation.setEasingCurve(QEasingCurve.OutCubic)
        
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
            "small": 80,
            "medium": 100,
            "large": 120
        }
        return size_map.get(size_config, 100)
    
    def get_iris_color(self):
        """Get iris color based on configuration"""
        color_config = self.config.get("eye_color", "blue")
        color_map = {
            "blue": {
                "base": QColor(70, 130, 180),
                "dark": QColor(25, 25, 112),
                "light": QColor(135, 206, 250)
            },
            "brown": {
                "base": QColor(139, 69, 19),
                "dark": QColor(101, 67, 33),
                "light": QColor(160, 82, 45)
            },
            "green": {
                "base": QColor(34, 139, 34),
                "dark": QColor(0, 100, 0),
                "light": QColor(144, 238, 144)
            },
            "grey": {
                "base": QColor(128, 128, 128),
                "dark": QColor(64, 64, 64),
                "light": QColor(192, 192, 192)
            }
        }
        return color_map.get(color_config, color_map["blue"])
        
    def update_eye_dimensions(self):
        """Update eye dimensions based on current size"""
        self.eye_radius = min(self.width(), self.height()) // 2 - 5
        self.eye_center = QPoint(self.width() // 2, self.height() // 2)
        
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
        """Update blink animation progress with natural easing"""
        if self.is_blinking:
            # Natural blink timing: faster closing, slower opening
            if self.blink_progress < 0.5:
                # Closing phase - faster
                self.blink_progress += 0.15
            else:
                # Opening phase - slower
                self.blink_progress += 0.08
                
            if self.blink_progress >= 1.0:
                self.blink_progress = 0.0
                self.is_blinking = False
                self.blink_timer.stop()
            self.update()
            
    def update_mouse_position(self):
        """Update mouse position for pupil following"""
        if self.config.get("mouse_following", True):
            mouse_pos = QCursor.pos()
            widget_pos = self.mapFromGlobal(mouse_pos)
            
            # Calculate desired pupil offset
            center_to_mouse = widget_pos - self.eye_center
            max_offset = self.eye_radius // 3
            
            # Normalize and limit offset
            distance = math.sqrt(center_to_mouse.x()**2 + center_to_mouse.y()**2)
            if distance > 0:
                scale = min(max_offset / distance, 1.0)
                target_offset = QPoint(
                    int(center_to_mouse.x() * scale * 0.3),
                    int(center_to_mouse.y() * scale * 0.3)
                )
                
                # Smooth animation to target
                if not self.pupil_animation.state() == QPropertyAnimation.Running:
                    self.pupil_animation.setStartValue(self.pupil_offset)
                    self.pupil_animation.setEndValue(target_offset)
                    self.pupil_animation.start()
            
            self.update()
            
    def mousePressEvent(self, event):
        """Handle mouse press for dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            self.is_dragging = True
            self.setCursor(Qt.ClosedHandCursor)
            event.accept()
            
    def mouseMoveEvent(self, event):
        """Handle mouse move for dragging"""
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_position'):
            self.move(event.globalPos() - self.drag_position)
            # Save position to config
            pos = {"x": self.x(), "y": self.y()}
            self.config.set("window_position", pos)
            event.accept()
        else:
            self.setCursor(Qt.OpenHandCursor)
            
    def mouseReleaseEvent(self, event):
        """Handle mouse release"""
        if event.button() == Qt.RightButton:
            self.context_menu.exec_(event.globalPos())
        if event.button() == Qt.LeftButton:
            self.is_dragging = False
            self.setCursor(Qt.OpenHandCursor)
            
    def paintEvent(self, event):
        """Paint the realistic eye widget"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)
        
        # Update dimensions
        self.update_eye_dimensions()
        
        # Draw eye shadow/background
        self.draw_eye_shadow(painter)
        
        # Draw sclera (white part of eye)
        self.draw_sclera(painter)
        
        if not self.is_blinking or self.blink_progress < 0.3:
            # Draw iris and pupil only when eye is open enough
            self.draw_iris(painter)
            self.draw_pupil(painter)
            self.draw_iris_pattern(painter)
            self.draw_eye_highlights(painter)
            
        # Draw eyelids
        self.draw_eyelids(painter)
        
    def draw_eye_shadow(self, painter):
        """Draw subtle shadow behind the eye for depth"""
        shadow_rect = QRectF(
            self.eye_center.x() - self.eye_radius + 2,
            self.eye_center.y() - self.eye_radius + 2,
            self.eye_radius * 2,
            self.eye_radius * 2
        )
        
        shadow_gradient = QRadialGradient(
            self.eye_center.x(), self.eye_center.y(),
            self.eye_radius
        )
        shadow_gradient.setColorAt(0, QColor(0, 0, 0, 0))
        shadow_gradient.setColorAt(0.7, QColor(0, 0, 0, 0))
        shadow_gradient.setColorAt(1.0, QColor(0, 0, 0, 30))
        
        painter.setBrush(QBrush(shadow_gradient))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(shadow_rect)
        
    def draw_sclera(self, painter):
        """Draw the white sclera with subtle shading"""
        sclera_rect = QRectF(
            self.eye_center.x() - self.eye_radius,
            self.eye_center.y() - self.eye_radius,
            self.eye_radius * 2,
            self.eye_radius * 2
        )
        
        # Create radial gradient for 3D effect
        sclera_gradient = QRadialGradient(
            self.eye_center.x() - self.eye_radius * 0.3,
            self.eye_center.y() - self.eye_radius * 0.3,
            self.eye_radius * 1.2
        )
        
        # Adjust colors based on blink state
        if self.is_blinking:
            # Darker during blink
            sclera_gradient.setColorAt(0, QColor(240, 240, 240))
            sclera_gradient.setColorAt(0.7, QColor(220, 220, 220))
            sclera_gradient.setColorAt(1.0, QColor(200, 200, 200))
        else:
            sclera_gradient.setColorAt(0, QColor(255, 255, 255))
            sclera_gradient.setColorAt(0.7, QColor(245, 245, 245))
            sclera_gradient.setColorAt(1.0, QColor(230, 230, 230))
        
        painter.setBrush(QBrush(sclera_gradient))
        painter.setPen(QPen(QColor(200, 200, 200), 1))
        painter.drawEllipse(sclera_rect)
        
    def draw_iris(self, painter):
        """Draw the colored iris with radial gradient"""
        iris_radius = self.eye_radius // 2
        iris_center = self.eye_center + self.pupil_offset
        
        iris_rect = QRectF(
            iris_center.x() - iris_radius,
            iris_center.y() - iris_radius,
            iris_radius * 2,
            iris_radius * 2
        )
        
        # Create radial gradient for iris
        iris_gradient = QRadialGradient(
            iris_center.x() - iris_radius * 0.3,
            iris_center.y() - iris_radius * 0.3,
            iris_radius * 1.2
        )
        
        colors = self.get_iris_color()
        iris_gradient.setColorAt(0, colors["light"])
        iris_gradient.setColorAt(0.6, colors["base"])
        iris_gradient.setColorAt(1.0, colors["dark"])
        
        painter.setBrush(QBrush(iris_gradient))
        painter.setPen(QPen(QColor(0, 0, 0), 1))
        painter.drawEllipse(iris_rect)
        
    def draw_iris_pattern(self, painter):
        """Draw radial pattern on iris for realistic texture"""
        iris_radius = self.eye_radius // 2
        iris_center = self.eye_center + self.pupil_offset
        
        painter.setPen(QPen(QColor(0, 0, 0, 30), 0.5))
        
        # Draw radial lines
        for i in range(0, 360, 15):
            angle = math.radians(i)
            start_radius = iris_radius * 0.3
            end_radius = iris_radius * 0.9
            
            start_x = iris_center.x() + start_radius * math.cos(angle)
            start_y = iris_center.y() + start_radius * math.sin(angle)
            end_x = iris_center.x() + end_radius * math.cos(angle)
            end_y = iris_center.y() + end_radius * math.sin(angle)
            
            painter.drawLine(int(start_x), int(start_y), int(end_x), int(end_y))
            
    def draw_pupil(self, painter):
        """Draw the black pupil"""
        pupil_radius = self.eye_radius // 6
        pupil_center = self.eye_center + self.pupil_offset
        
        pupil_rect = QRectF(
            pupil_center.x() - pupil_radius,
            pupil_center.y() - pupil_radius,
            pupil_radius * 2,
            pupil_radius * 2
        )
        
        # Create gradient for pupil depth
        pupil_gradient = QRadialGradient(
            pupil_center.x() - pupil_radius * 0.3,
            pupil_center.y() - pupil_radius * 0.3,
            pupil_radius * 1.2
        )
        pupil_gradient.setColorAt(0, QColor(0, 0, 0))
        pupil_gradient.setColorAt(1.0, QColor(20, 20, 20))
        
        painter.setBrush(QBrush(pupil_gradient))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(pupil_rect)
        
    def draw_eye_highlights(self, painter):
        """Draw glossy highlights for realistic appearance"""
        iris_radius = self.eye_radius // 2
        iris_center = self.eye_center + self.pupil_offset
        
        # Main highlight
        highlight_radius = iris_radius // 3
        highlight_center = QPoint(
            int(iris_center.x() - iris_radius * 0.3),
            int(iris_center.y() - iris_radius * 0.3)
        )
        
        highlight_rect = QRectF(
            highlight_center.x() - highlight_radius,
            highlight_center.y() - highlight_radius,
            highlight_radius * 2,
            highlight_radius * 2
        )
        
        highlight_gradient = QRadialGradient(
            highlight_center.x(),
            highlight_center.y(),
            highlight_radius
        )
        highlight_gradient.setColorAt(0, QColor(255, 255, 255, 180))
        highlight_gradient.setColorAt(0.7, QColor(255, 255, 255, 100))
        highlight_gradient.setColorAt(1.0, QColor(255, 255, 255, 0))
        
        painter.setBrush(QBrush(highlight_gradient))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(highlight_rect)
        
        # Secondary smaller highlight
        small_highlight_radius = highlight_radius // 2
        small_highlight_center = QPoint(
            int(iris_center.x() + iris_radius * 0.2),
            int(iris_center.y() - iris_radius * 0.4)
        )
        
        small_highlight_rect = QRectF(
            small_highlight_center.x() - small_highlight_radius,
            small_highlight_center.y() - small_highlight_radius,
            small_highlight_radius * 2,
            small_highlight_radius * 2
        )
        
        painter.setBrush(QBrush(QColor(255, 255, 255, 120)))
        painter.drawEllipse(small_highlight_rect)
        
    def draw_eyelids(self, painter):
        """Draw realistic curved eyelids"""
        if not self.is_blinking:
            return
            
        # Calculate blink progress with easing
        blink_factor = self.ease_blink_progress(self.blink_progress)
        
        # Draw upper eyelid
        self.draw_eyelid(painter, blink_factor, True)
        
        # Draw lower eyelid
        self.draw_eyelid(painter, blink_factor, False)
        
    def draw_eyelid(self, painter, blink_factor, is_upper):
        """Draw a single eyelid"""
        eye_rect = QRectF(
            self.eye_center.x() - self.eye_radius,
            self.eye_center.y() - self.eye_radius,
            self.eye_radius * 2,
            self.eye_radius * 2
        )
        
        # Create eyelid path
        path = QPainterPath()
        
        if is_upper:
            # Upper eyelid curves downward
            start_y = self.eye_center.y() - self.eye_radius + (self.eye_radius * 2 * blink_factor * 0.8)
            control_y = self.eye_center.y() - self.eye_radius + (self.eye_radius * 2 * blink_factor * 0.6)
            end_y = self.eye_center.y() - self.eye_radius + (self.eye_radius * 2 * blink_factor * 0.4)
        else:
            # Lower eyelid curves upward
            start_y = self.eye_center.y() + self.eye_radius - (self.eye_radius * 2 * blink_factor * 0.8)
            control_y = self.eye_center.y() + self.eye_radius - (self.eye_radius * 2 * blink_factor * 0.6)
            end_y = self.eye_center.y() + self.eye_radius - (self.eye_radius * 2 * blink_factor * 0.4)
        
        # Create curved path
        path.moveTo(self.eye_center.x() - self.eye_radius, start_y)
        path.quadTo(self.eye_center.x(), control_y, self.eye_center.x() + self.eye_radius, end_y)
        
        # Fill eyelid with skin tone
        skin_gradient = QLinearGradient(
            self.eye_center.x() - self.eye_radius,
            start_y,
            self.eye_center.x() + self.eye_radius,
            end_y
        )
        skin_gradient.setColorAt(0, QColor(255, 220, 177))
        skin_gradient.setColorAt(1.0, QColor(255, 200, 150))
        
        painter.setBrush(QBrush(skin_gradient))
        painter.setPen(QPen(QColor(200, 180, 140), 1))
        painter.drawPath(path)
        
    def ease_blink_progress(self, progress):
        """Apply easing function to blink progress for natural motion"""
        # Smooth step function for natural blink
        if progress < 0.5:
            return 2 * progress * progress
        else:
            return 1 - 2 * (1 - progress) * (1 - progress)
            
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
        
    def resizeEvent(self, event):
        """Handle resize event"""
        super().resizeEvent(event)
        self.update_eye_dimensions()
        
    def set_iris_color(self, color_name):
        """Dynamically change iris color"""
        self.config.set("eye_color", color_name)
        self.update()
