"""
20-20-20 reminder system for BlinkSync
Shows gentle pop-up reminders to follow the 20-20-20 eye care rule
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTextEdit)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap, QIcon


class ReminderDialog(QDialog):
    """Dialog that shows 20-20-20 rule reminders"""
    
    # Signals
    snooze_requested = pyqtSignal()
    dismissed = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the reminder dialog UI"""
        self.setWindowTitle("👁️ Eye Care Reminder")
        self.setFixedSize(400, 300)
        self.setModal(False)  # Non-modal so it doesn't block the eye
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.Dialog)
        
        # Main layout
        layout = QVBoxLayout()
        
        # Title
        title_label = QLabel("👁️ Look 20 feet away for 20 seconds")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setWordWrap(True)
        layout.addWidget(title_label)
        
        # Message
        message_text = QTextEdit()
        message_text.setReadOnly(True)
        message_text.setMaximumHeight(120)
        message_text.setPlainText(
            "Your eyes need a break! Following the 20-20-20 rule helps:\n\n"
            "• Reduce eye strain\n"
            "• Prevent dry eyes\n"
            "• Improve focus and productivity\n"
            "• Maintain healthy vision\n\n"
            "Take a moment to look at something 20 feet away for 20 seconds."
        )
        layout.addWidget(message_text)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.snooze_button = QPushButton("Snooze (5 min)")
        self.snooze_button.clicked.connect(self.snooze_reminder)
        button_layout.addWidget(self.snooze_button)
        
        button_layout.addStretch()
        
        self.dismiss_button = QPushButton("Dismiss")
        self.dismiss_button.clicked.connect(self.dismiss_reminder)
        button_layout.addWidget(self.dismiss_button)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
        
        # Auto-dismiss timer
        self.auto_dismiss_timer = QTimer()
        self.auto_dismiss_timer.timeout.connect(self.dismiss_reminder)
        self.auto_dismiss_timer.setSingleShot(True)
        
    def snooze_reminder(self):
        """Snooze the reminder for 5 minutes"""
        self.snooze_requested.emit()
        self.accept()
        
    def dismiss_reminder(self):
        """Dismiss the reminder"""
        self.dismissed.emit()
        self.accept()
        
    def show_reminder(self, auto_dismiss_seconds=30):
        """Show the reminder with optional auto-dismiss"""
        self.show()
        self.raise_()
        self.activateWindow()
        
        # Start auto-dismiss timer
        if auto_dismiss_seconds > 0:
            self.auto_dismiss_timer.start(auto_dismiss_seconds * 1000)
            
    def closeEvent(self, event):
        """Handle close event"""
        self.auto_dismiss_timer.stop()
        event.accept()
