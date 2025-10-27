"""
AI-based Blink Pattern Analyzer
Analyzes and learns from blinking patterns to create realistic eye behavior
"""

import numpy as np
from collections import deque
from datetime import datetime, timedelta
import json
import os


class BlinkPatternAnalyzer:
    """AI module for analyzing and predicting blink patterns"""
    
    def __init__(self, config_manager):
        self.config = config_manager
        self.blink_history = deque(maxlen=100)  # Store last 100 blinks
        self.pattern_window = 10  # Analyze last 10 blinks
        self.current_state = "normal"  # normal, focused, tired
        
        # Load existing pattern data if available
        self.load_patterns()
        
    def record_blink(self, timestamp=None):
        """Record a blink event"""
        if timestamp is None:
            timestamp = datetime.now()
            
        self.blink_history.append({
            'timestamp': timestamp,
            'interval': None
        })
        
        # Calculate interval since last blink
        if len(self.blink_history) >= 2:
            interval = (timestamp - self.blink_history[-2]['timestamp']).total_seconds()
            self.blink_history[-1]['interval'] = interval
            self.blink_history[-2]['interval'] = interval
        
        # Analyze pattern to determine state
        self.analyze_pattern()
        
        # Save patterns periodically
        if len(self.blink_history) % 10 == 0:
            self.save_patterns()
    
    def analyze_pattern(self):
        """Analyze recent blink patterns using AI logic"""
        if len(self.blink_history) < self.pattern_window:
            return "normal"
        
        # Get recent blink intervals
        recent_intervals = [
            blink['interval'] 
            for blink in list(self.blink_history)[-self.pattern_window:] 
            if blink['interval'] is not None
        ]
        
        if not recent_intervals:
            return "normal"
        
        avg_interval = np.mean(recent_intervals)
        std_interval = np.std(recent_intervals)
        
        # Pattern classification based on research:
        # Normal: 2-10 blinks/min (6-30s intervals)
        # Focused: <2 blinks/min (>30s intervals)  
        # Tired: >15 blinks/min (<4s intervals)
        
        if avg_interval > 30:
            self.current_state = "focused"
        elif avg_interval < 4:
            self.current_state = "tired"
        else:
            self.current_state = "normal"
        
        return self.current_state
    
    def predict_next_blink_interval(self):
        """Predict next blink interval based on learned patterns"""
        if len(self.blink_history) < 5:
            return np.random.uniform(3, 8)  # Default: 3-8 seconds
        
        # Get recent intervals
        recent_intervals = [
            blink['interval'] 
            for blink in list(self.blink_history)[-20:] 
            if blink['interval'] is not None
        ]
        
        if not recent_intervals:
            return np.random.uniform(3, 8)
        
        # Use weighted average with more recent blinks having higher weight
        weights = np.exp(np.linspace(-2, 0, len(recent_intervals)))
        weights = weights / weights.sum()
        
        predicted_interval = np.average(recent_intervals, weights=weights)
        
        # Add some natural variation
        variation = np.random.uniform(0.8, 1.2)
        
        return max(2, min(30, predicted_interval * variation))
    
    def get_blink_duration(self):
        """Get realistic blink duration (100-400ms based on research)"""
        # Human blinks last 100-400ms
        # Add some randomness for realism
        base_duration = np.random.uniform(100, 400)
        
        # Adjust based on state
        if self.current_state == "tired":
            base_duration *= 1.2  # Slower when tired
        elif self.current_state == "focused":
            base_duration *= 0.9  # Faster when focused
        
        return base_duration
    
    def get_microsaccade_timing(self, time_since_blink):
        """Calculate timing for microsaccade (pupil micro-movement)"""
        # Research shows microsaccades occur every 1-3 seconds
        # Higher probability after a blink
        
        if time_since_blink < 2.0:
            # High probability right after blink
            return np.random.random() < 0.3
        elif time_since_blink < 5.0:
            # Medium probability
            return np.random.random() < 0.15
        else:
            # Low but steady probability
            return np.random.random() < 0.05
    
    def get_microsaccade_magnitude(self):
        """Get magnitude of microsaccade (1-3 degrees of visual angle)"""
        # In pixels, this translates to small movements
        # Typical screen DPI: ~100 pixels per degree
        
        magnitude = np.random.uniform(2, 8)  # pixels
        angle = np.random.uniform(0, 2 * np.pi)
        
        return {
            'x': magnitude * np.cos(angle),
            'y': magnitude * np.sin(angle)
        }
    
    def get_statistics(self):
        """Get statistics about blinking patterns"""
        if len(self.blink_history) < 2:
            return {
                'total_blinks': 0,
                'avg_interval': 0,
                'state': 'normal',
                'session_duration': 0
            }
        
        intervals = [
            blink['interval'] 
            for blink in list(self.blink_history) 
            if blink['interval'] is not None
        ]
        
        if not intervals:
            avg_interval = 0
        else:
            avg_interval = np.mean(intervals)
        
        session_start = self.blink_history[0]['timestamp']
        session_duration = (datetime.now() - session_start).total_seconds()
        
        return {
            'total_blinks': len(self.blink_history),
            'avg_interval': avg_interval,
            'state': self.current_state,
            'session_duration': session_duration,
            'blinks_per_minute': len(self.blink_history) / (session_duration / 60) if session_duration > 0 else 0
        }
    
    def save_patterns(self):
        """Save blink patterns to disk"""
        try:
            patterns_file = os.path.join(os.path.dirname(__file__), "blink_patterns.json")
            data = {
                'blink_history': [
                    {
                        'timestamp': blink['timestamp'].isoformat(),
                        'interval': blink['interval']
                    }
                    for blink in self.blink_history
                ],
                'current_state': self.current_state,
                'last_updated': datetime.now().isoformat()
            }
            
            with open(patterns_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving blink patterns: {e}")
    
    def load_patterns(self):
        """Load blink patterns from disk"""
        try:
            patterns_file = os.path.join(os.path.dirname(__file__), "blink_patterns.json")
            if os.path.exists(patterns_file):
                with open(patterns_file, 'r') as f:
                    data = json.load(f)
                    
                # Restore blink history
                for blink_data in data.get('blink_history', []):
                    timestamp = datetime.fromisoformat(blink_data['timestamp'])
                    self.blink_history.append({
                        'timestamp': timestamp,
                        'interval': blink_data.get('interval')
                    })
                
                self.current_state = data.get('current_state', 'normal')
        except Exception as e:
            print(f"Error loading blink patterns: {e}")
    
    def reset(self):
        """Reset analyzer for new session"""
        self.blink_history.clear()
        self.current_state = "normal"

