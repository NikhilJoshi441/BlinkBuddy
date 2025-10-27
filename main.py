#!/usr/bin/env python3
"""
BlinkSync - Eye Care Desktop App
Main application entry point
"""

import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon

from blink_app import BlinkSyncApp



def main():
    """Main entry point for the BlinkSync application"""
    # Enable high DPI scaling
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    # Create the application
    app = QApplication(sys.argv)
    app.setApplicationName("BlinkSync")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("BlinkSync")
    
    # Create and show the main application window
    print("Creating BlinkSync app...")
    blink_app = BlinkSyncApp()
    print("Showing BlinkSync app...")
    blink_app.show()
    print("BlinkSync app started successfully!")
    
    # Start the event loop
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
