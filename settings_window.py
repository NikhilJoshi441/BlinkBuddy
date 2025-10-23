"""
Settings window for BlinkSync
Provides a GUI for customizing all app settings
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, 
                             QComboBox, QSlider, QSpinBox, QCheckBox, QLabel, 
                             QPushButton, QGroupBox, QTabWidget, QTextEdit)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
import datetime


class SettingsWindow(QDialog):
    """Settings dialog for customizing BlinkSync behavior"""
    
    # Signal emitted when settings are changed
    settings_changed = pyqtSignal()
    
    def __init__(self, config_manager, parent=None):
        super().__init__(parent)
        self.config = config_manager
        self.setup_ui()
        self.load_settings()
        
    def setup_ui(self):
        """Setup the user interface"""
        self.setWindowTitle("BlinkSync Settings")
        self.setFixedSize(500, 600)
        self.setModal(True)
        
        # Main layout
        main_layout = QVBoxLayout()
        
        # Create tab widget
        tab_widget = QTabWidget()
        
        # Appearance tab
        appearance_tab = self.create_appearance_tab()
        tab_widget.addTab(appearance_tab, "Appearance")
        
        # Behavior tab
        behavior_tab = self.create_behavior_tab()
        tab_widget.addTab(behavior_tab, "Behavior")
        
        # Statistics tab
        stats_tab = self.create_statistics_tab()
        tab_widget.addTab(stats_tab, "Statistics")
        
        main_layout.addWidget(tab_widget)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.reset_button = QPushButton("Reset to Defaults")
        self.reset_button.clicked.connect(self.reset_to_defaults)
        button_layout.addWidget(self.reset_button)
        
        button_layout.addStretch()
        
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)
        
        self.save_button = QPushButton("Save")
        self.save_button.clicked.connect(self.save_settings)
        button_layout.addWidget(self.save_button)
        
        main_layout.addLayout(button_layout)
        self.setLayout(main_layout)
        
    def create_appearance_tab(self):
        """Create appearance settings tab"""
        tab = QGroupBox()
        layout = QFormLayout()
        
        # Eye color
        self.eye_color_combo = QComboBox()
        self.eye_color_combo.addItems(["blue", "brown", "green", "grey"])
        layout.addRow("Eye Color:", self.eye_color_combo)
        
        # Eye size
        self.eye_size_combo = QComboBox()
        self.eye_size_combo.addItems(["small", "medium", "large"])
        layout.addRow("Eye Size:", self.eye_size_combo)
        
        # Mouse following
        self.mouse_following_checkbox = QCheckBox("Enable pupil following mouse")
        layout.addRow(self.mouse_following_checkbox)
        
        tab.setLayout(layout)
        return tab
        
    def create_behavior_tab(self):
        """Create behavior settings tab"""
        tab = QGroupBox()
        layout = QFormLayout()
        
        # Blink interval
        blink_layout = QHBoxLayout()
        self.blink_interval_slider = QSlider(Qt.Horizontal)
        self.blink_interval_slider.setMinimum(1)
        self.blink_interval_slider.setMaximum(20)
        self.blink_interval_slider.setValue(5)
        self.blink_interval_label = QLabel("5.0 seconds")
        self.blink_interval_slider.valueChanged.connect(
            lambda v: self.blink_interval_label.setText(f"{v}.0 seconds")
        )
        blink_layout.addWidget(self.blink_interval_slider)
        blink_layout.addWidget(self.blink_interval_label)
        layout.addRow("Blink Interval:", blink_layout)
        
        # Dimming intensity
        dimming_layout = QHBoxLayout()
        self.dimming_slider = QSlider(Qt.Horizontal)
        self.dimming_slider.setMinimum(0)
        self.dimming_slider.setMaximum(40)
        self.dimming_slider.setValue(30)
        self.dimming_label = QLabel("30%")
        self.dimming_slider.valueChanged.connect(
            lambda v: self.dimming_label.setText(f"{v}%")
        )
        dimming_layout.addWidget(self.dimming_slider)
        dimming_layout.addWidget(self.dimming_label)
        layout.addRow("Dimming Intensity:", dimming_layout)
        
        # 20-20-20 reminders
        self.reminder_checkbox = QCheckBox("Enable 20-20-20 reminders")
        layout.addRow(self.reminder_checkbox)
        
        # Reminder interval
        reminder_layout = QHBoxLayout()
        self.reminder_interval_spinbox = QSpinBox()
        self.reminder_interval_spinbox.setMinimum(5)
        self.reminder_interval_spinbox.setMaximum(60)
        self.reminder_interval_spinbox.setValue(20)
        self.reminder_interval_spinbox.setSuffix(" minutes")
        reminder_layout.addWidget(self.reminder_interval_spinbox)
        layout.addRow("Reminder Interval:", reminder_layout)
        
        tab.setLayout(layout)
        return tab
        
    def create_statistics_tab(self):
        """Create statistics tab"""
        tab = QGroupBox()
        layout = QVBoxLayout()
        
        # Screen time display
        self.screen_time_label = QLabel("Screen Time Today: 0h 0m")
        self.screen_time_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(self.screen_time_label)
        
        # Reset button
        self.reset_stats_button = QPushButton("Reset Today's Statistics")
        self.reset_stats_button.clicked.connect(self.reset_statistics)
        layout.addWidget(self.reset_stats_button)
        
        # Info text
        info_text = QTextEdit()
        info_text.setReadOnly(True)
        info_text.setMaximumHeight(200)
        info_text.setPlainText(
            "BlinkSync Statistics:\n\n"
            "• Screen time is tracked from when the app starts\n"
            "• Statistics reset daily at midnight\n"
            "• The 20-20-20 rule: Every 20 minutes, look at something 20 feet away for 20 seconds\n"
            "• This helps reduce eye strain and dry eyes\n"
            "• Regular blinking helps keep your eyes moist"
        )
        layout.addWidget(info_text)
        
        tab.setLayout(layout)
        return tab
        
    def load_settings(self):
        """Load current settings into the UI"""
        # Appearance settings
        eye_color = self.config.get("eye_color", "blue")
        self.eye_color_combo.setCurrentText(eye_color)
        
        eye_size = self.config.get("eye_size", "medium")
        self.eye_size_combo.setCurrentText(eye_size)
        
        mouse_following = self.config.get("mouse_following", True)
        self.mouse_following_checkbox.setChecked(mouse_following)
        
        # Behavior settings
        blink_interval = self.config.get("blink_interval", 5.0)
        self.blink_interval_slider.setValue(int(blink_interval))
        
        dimming_intensity = self.config.get("dimming_intensity", 0.3)
        self.dimming_slider.setValue(int(dimming_intensity * 100))
        
        reminder_enabled = self.config.get("reminder_enabled", True)
        self.reminder_checkbox.setChecked(reminder_enabled)
        
        reminder_interval = self.config.get("reminder_interval", 20.0)
        self.reminder_interval_spinbox.setValue(int(reminder_interval))
        
        # Statistics
        self.update_statistics_display()
        
    def save_settings(self):
        """Save settings from UI to config"""
        # Appearance settings
        self.config.set("eye_color", self.eye_color_combo.currentText())
        self.config.set("eye_size", self.eye_size_combo.currentText())
        self.config.set("mouse_following", self.mouse_following_checkbox.isChecked())
        
        # Behavior settings
        self.config.set("blink_interval", float(self.blink_interval_slider.value()))
        self.config.set("dimming_intensity", self.dimming_slider.value() / 100.0)
        self.config.set("reminder_enabled", self.reminder_checkbox.isChecked())
        self.config.set("reminder_interval", float(self.reminder_interval_spinbox.value()))
        
        # Save to file
        self.config.save_config()
        
        # Emit signal that settings changed
        self.settings_changed.emit()
        
        # Accept dialog
        self.accept()
        
    def reset_to_defaults(self):
        """Reset all settings to default values"""
        self.config.reset_to_defaults()
        self.load_settings()
        
    def reset_statistics(self):
        """Reset today's statistics"""
        self.config.set("screen_time_today", 0.0)
        self.config.set("last_reset_date", datetime.date.today().isoformat())
        self.update_statistics_display()
        
    def update_statistics_display(self):
        """Update the statistics display"""
        screen_time = self.config.get("screen_time_today", 0.0)
        hours = int(screen_time)
        minutes = int((screen_time - hours) * 60)
        self.screen_time_label.setText(f"Screen Time Today: {hours}h {minutes}m")
        
    def showEvent(self, event):
        """Update statistics when window is shown"""
        self.update_statistics_display()
        super().showEvent(event)
