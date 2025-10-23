#!/usr/bin/env python3
"""
Test script for the realistic eye widget
Demonstrates the realistic eye animation and features
"""

import sys
from PyQt5.QtWidgets import QApplication, QVBoxLayout, QWidget, QPushButton, QHBoxLayout, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from config_manager import ConfigManager
from realistic_eye import RealisticEyeWidget


class EyeTestWindow(QWidget):
    """Test window for the realistic eye widget"""
    
    def __init__(self):
        super().__init__()
        self.config = ConfigManager("test_config.json")
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the test UI"""
        self.setWindowTitle("Realistic Eye Test - BlinkSync")
        self.setFixedSize(400, 300)
        
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Realistic Eye Widget Test")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Instructions
        instructions = QLabel(
            "The realistic eye should appear on your screen.\n"
            "Features to test:\n"
            "• 3D appearance with gradients and highlights\n"
            "• Smooth blinking animation\n"
            "• Mouse-following pupil\n"
            "• Realistic eyelid movement\n"
            "• Customizable colors and sizes"
        )
        instructions.setWordWrap(True)
        layout.addWidget(instructions)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        self.color_button = QPushButton("Change Color")
        self.color_button.clicked.connect(self.change_color)
        button_layout.addWidget(self.color_button)
        
        self.size_button = QPushButton("Change Size")
        self.size_button.clicked.connect(self.change_size)
        button_layout.addWidget(self.size_button)
        
        self.blink_button = QPushButton("Force Blink")
        self.blink_button.clicked.connect(self.force_blink)
        button_layout.addWidget(self.blink_button)
        
        layout.addLayout(button_layout)
        
        # Status
        self.status_label = QLabel("Eye widget created successfully!")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
        
        # Create the realistic eye widget
        self.eye_widget = RealisticEyeWidget(self.config)
        self.eye_widget.show()
        
        # Color cycling
        self.current_color_index = 0
        self.colors = ["blue", "brown", "green", "grey"]
        
        self.current_size_index = 0
        self.sizes = ["small", "medium", "large"]
        
    def change_color(self):
        """Cycle through eye colors"""
        self.current_color_index = (self.current_color_index + 1) % len(self.colors)
        color = self.colors[self.current_color_index]
        self.eye_widget.set_iris_color(color)
        self.status_label.setText(f"Eye color changed to: {color}")
        
    def change_size(self):
        """Cycle through eye sizes"""
        self.current_size_index = (self.current_size_index + 1) % len(self.sizes)
        size = self.sizes[self.current_size_index]
        self.config.set("eye_size", size)
        self.eye_widget.update_eye_dimensions()
        self.status_label.setText(f"Eye size changed to: {size}")
        
    def force_blink(self):
        """Force the eye to blink"""
        self.eye_widget.start_blink()
        self.status_label.setText("Eye blinked!")


def main():
    """Run the realistic eye test"""
    app = QApplication(sys.argv)
    
    # Enable high DPI scaling
    app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    # Create test window
    test_window = EyeTestWindow()
    test_window.show()
    
    print("Realistic Eye Test Started!")
    print("You should see:")
    print("1. A realistic 3D-looking eye on your screen")
    print("2. Smooth blinking animation every 5 seconds")
    print("3. Pupil following your mouse cursor")
    print("4. A test window with controls")
    print("\nTest the controls in the test window!")
    
    # Start event loop
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
