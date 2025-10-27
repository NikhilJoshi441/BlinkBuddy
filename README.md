# BlinkSync - Eye Care Desktop App

A PyQt5 application to help reduce dry eyes and promote healthy screen habits by simulating human blinking behavior and reminding users to follow the 20-20-20 eye care rule.

## 🎯 Features

- **Realistic 3D animated eye** - Lifelike appearance with gradients, highlights, and depth
- **AI-Powered Blink Patterns** - Machine learning adapts to your blink timing (NEW!)
- **Human-Like Blink Speed** - Realistic 100-400ms blinks based on research (NEW!)
- **Microsaccade Movements** - Small pupil movements prevent visual saturation (NEW!)
- **Always-on-top floating window** - Stays visible above all windows
- **Smooth blinking animation** - Natural eyelid movement with realistic timing
- **Screen dimming simulation** - Brief screen dimming during blinks (300-500ms)
- **20-20-20 rule reminders** - Gentle pop-up reminders every 20 minutes
- **Screen time tracking** - Track total screen time since app launch
- **Customizable settings** - Eye color, size, blink rate, dimming intensity
- **Mouse-following pupil** - Smooth pupil animation that follows cursor
- **Draggable interface** - Move the eye around by dragging with mouse
- **Right-click context menu** - Access settings and controls

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- Windows 10/11

### Installation
1. Clone or download this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python main.py` or double-click `run_blinksync.bat`

**New Dependencies:**
- numpy (for AI calculations)

### First Run
- The animated eye will appear on your screen
- Right-click the eye to access settings
- Drag the eye to move it around
- The app will automatically remind you to follow the 20-20-20 rule

## 🎮 Usage

### Basic Controls
- **Left-click and drag**: Move the eye around the screen
- **Right-click**: Open context menu with settings and options
- **Eye blinks**: Automatically every 5 seconds (customizable)
- **Screen dimming**: Occurs during each blink
- **20-20-20 reminders**: Pop-up every 20 minutes (customizable)

### Settings Customization
Access settings by right-clicking the eye and selecting "Settings":

#### Appearance Tab
- **Eye Color**: Choose from blue, brown, green, or grey
- **Eye Size**: Small (60px), Medium (80px), or Large (100px)
- **Mouse Following**: Enable/disable pupil following cursor

#### Behavior Tab
- **Blink Interval**: 1-20 seconds between blinks
- **AI Blink Prediction**: Enable AI to learn and adapt to your blink patterns (NEW!)
- **Microsaccade Movements**: Enable tiny pupil movements to prevent visual saturation (NEW!)
- **Realistic Blink Speed**: Use human-like 100-400ms blink durations (NEW!)
- **Dimming Intensity**: 0-40% screen dimming opacity
- **20-20-20 Reminders**: Enable/disable reminders
- **Reminder Interval**: 5-60 minutes between reminders

#### Statistics Tab
- **Screen Time Today**: View total screen time
- **Reset Statistics**: Clear today's statistics

## 📁 Project Structure

```
LaptopBlinkApp/
├── main.py                 # Application entry point
├── blink_app.py           # Main application class
├── realistic_eye.py       # Realistic eye widget (enhanced)
├── blink_analyzer.py     # AI module for pattern analysis (NEW!)
├── animated_eye.py        # Animated eye widget
├── config_manager.py     # Configuration management
├── screen_overlay.py     # Screen dimming overlay
├── settings_window.py    # Settings dialog
├── reminder_dialog.py    # 20-20-20 reminder popup
├── screen_tracker.py     # Screen time tracking
├── test_components.py   # Component testing script
├── run_blinksync.bat     # Windows batch file launcher
├── requirements.txt      # Python dependencies
├── ENHANCEMENTS.md      # Detailed enhancement documentation (NEW!)
└── README.md            # This file
```

## ⚙️ Configuration

Settings are automatically saved to `config.json` in the application directory. You can manually edit this file or use the settings window.

### Default Configuration
```json
{
  "eye_color": "blue",
  "eye_size": "medium",
  "blink_interval": 5.0,
  "dimming_intensity": 0.3,
  "reminder_enabled": true,
  "reminder_interval": 20.0,
  "mouse_following": true,
  "ai_blink_prediction": true,
  "microsaccade_enabled": true,
  "realistic_blink_speed": true,
  "window_position": {"x": 100, "y": 100},
  "screen_time_today": 0.0,
  "last_reset_date": ""
}
```

## 🔧 Technical Details

### Architecture
- **Object-oriented design** with separate classes for each component
- **PyQt5 framework** for cross-platform GUI
- **QTimer-based animations** for smooth performance
- **JSON configuration** for persistent settings
- **Signal-slot architecture** for component communication

### Performance
- **Minimal CPU usage** with efficient timer-based animations
- **Smooth 60 FPS** eye blinking animation
- **Low memory footprint** with optimized widget rendering
- **Non-blocking UI** with proper event handling

### Compatibility
- **Windows 10/11** (primary target)
- **Python 3.10+** required
- **PyQt5 5.15+** required
- **NumPy 1.21+** required (for AI features)

## 🧪 Testing

Run the component test to verify everything works:
```bash
python test_components.py
```

This will test:
- All module imports
- Configuration management
- Basic functionality

## 🎨 Realistic Eye Features

### 3D Visual Design
- **Spherical sclera** with radial gradients for depth
- **Detailed iris patterns** with radial texture lines
- **Glossy highlights** with multiple specular reflections
- **Subtle shadows** for realistic depth perception
- **Skin-toned eyelids** with natural curves

### Smooth Animations
- **Natural blink timing** - faster closing, slower opening
- **Eased transitions** using smooth step functions
- **60 FPS rendering** for fluid motion
- **Realistic eyelid curves** that follow natural eye anatomy

### Interactive Features
- **Mouse-following pupil** with smooth interpolation
- **No jitter** - pupil movement is buttery smooth
- **Constrained movement** - pupil stays within realistic bounds
- **Responsive tracking** - updates every 50ms for smooth following

### Customization Options
- **4 eye colors**: Blue, Brown, Green, Grey (each with realistic gradients)
- **3 sizes**: Small (80px), Medium (100px), Large (120px)
- **Proportional scaling** - all features scale naturally
- **Dynamic color changes** - update colors without restart

## 🤖 AI-Powered Features (NEW!)

### Blink Pattern Learning
The AI system learns from your natural blink patterns and adapts accordingly:

- **Pattern Recording**: Tracks all blinks with timestamps
- **State Detection**: Automatically identifies if you're focused, normal, or tired based on blink rates
- **Predictive Timing**: Uses weighted averages to predict when you'll blink next
- **Adaptive Behavior**: Adjusts blink intervals based on learned patterns

**Research-Based States:**
- **Focused**: <2 blinks/minute (>30s intervals)
- **Normal**: 10-20 blinks/minute (6-30s intervals)
- **Tired**: >15 blinks/minute (<4s intervals)

### Microsaccade Movements
Prevents visual saturation with tiny pupil movements:

- **Natural Eye Behavior**: Mimics real human eye microsaccades
- **Anti-Saturation**: Keeps photoreceptors active to prevent image fading
- **Probabilistic Timing**: Higher chance after blinks, naturally occurring
- **Smooth Interpolation**: Buttery-smooth tiny movements (2-8 pixels)

### Realistic Blink Timing
Based on published research from PubMed:

- **Duration**: 100-400ms (variable based on state)
- **Natural Speed**: Faster closing (40%), slower opening (60%)
- **State-Dependent**: Adjusts based on detected state (focused/normal/tired)
- **Smooth Animation**: 60 FPS with proper easing curves

**Pattern Data Storage:**
- Blink patterns are saved to `blink_patterns.json`
- Data persists across sessions
- Can be analyzed for research or debugging

For detailed technical information, see `ENHANCEMENTS.md`.

## 🚨 Troubleshooting

### Common Issues

**App won't start**
- Ensure Python 3.10+ is installed
- Install PyQt5: `pip install PyQt5`
- Check for missing dependencies

**Eye not visible**
- Check if eye is hidden (right-click → "Hide Eye")
- Verify window position in settings
- Ensure no other apps are blocking the eye

**Settings not saving**
- Check file permissions in app directory
- Verify `config.json` is writable
- Try running as administrator if needed

**Performance issues**
- Reduce blink frequency in settings
- Disable mouse following if not needed
- Close other resource-intensive applications

### Getting Help
- Check the console output for error messages
- Run `python test_components.py` to verify installation
- Ensure all files are present in the application directory

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## 📞 Support

For support or questions:
1. Check this README for common solutions
2. Run the test script to verify installation
3. Check the console output for error messages
4. Create an issue with detailed information

---

**BlinkSync** - Keeping your eyes healthy, one blink at a time! 👁️