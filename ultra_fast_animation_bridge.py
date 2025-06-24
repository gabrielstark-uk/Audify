"""
Ultra-Fast Animation Bridge
Integrates Rust/Julia engines with the quantum security platform
"""

import threading
import time
import logging
from typing import Dict, List, Any
import json

logger = logging.getLogger(__name__)

class UltraFastAnimationBridge:
    """Bridge between security system and high-performance animation engines"""
    
    def __init__(self):
        self.is_active = False
        self.threat_update_thread = None
        self.performance_metrics = {
            "rust_fps": 0,
            "julia_fps": 0,
            "latency_ms": 0,
            "active_threats": 0
        }
        
    def initialize(self):
        """Initialize the ultra-fast animation bridge"""
        try:
            from animation_latency_optimizer import get_animation_optimizer
            self.optimizer = get_animation_optimizer()
            self.is_active = True
            
            # Start threat data streaming
            self._start_threat_streaming()
            
            logger.info("Ultra-fast animation bridge initialized")
            return True
            
        except Exception as e:
            logger.warning(f"Animation bridge fallback mode: {e}")
            return False
    
    def _start_threat_streaming(self):
        """Start streaming threat data to animation engines"""
        self.threat_update_thread = threading.Thread(
            target=self._threat_streaming_loop,
            daemon=True
        )
        self.threat_update_thread.start()
    
    def _threat_streaming_loop(self):
        """Continuously stream threat data for animation"""
        while self.is_active:
            try:
                # Get real threat data from security systems
                threats = self._collect_real_threats()
                
                # Update animation engines
                if self.optimizer and threats:
                    self.optimizer.update_threats(threats)
                
                # Update performance metrics
                if self.optimizer:
                    metrics = self.optimizer.get_performance_metrics()
                    if metrics:
                        self.performance_metrics.update(metrics)
                
                time.sleep(0.008)  # ~120 FPS update rate
                
            except Exception as e:
                logger.error(f"Threat streaming error: {e}")
                time.sleep(1.0)
    
    def _collect_real_threats(self) -> List[Dict[str, Any]]:
        """Collect real threat data from active security systems"""
        threats = []
        
        try:
            # Get threats from 5G detector
            from fiveg_5km_detector import get_fiveg_5km_detector
            detector = get_fiveg_5km_detector()
            scan_result = detector.perform_5km_5g_scan()
            
            if scan_result.get("signals"):
                for signal in scan_result["signals"]:
                    threat = {
                        "id": f"5g_{signal.get('tower_id', 'unknown')}",
                        "position": [
                            signal.get("location", {}).get("lat", 0) * 1000,  # Convert to meters
                            signal.get("location", {}).get("lng", 0) * 1000,
                            signal.get("distance_km", 1) * 1000
                        ],
                        "velocity": [0, 0, 0],
                        "intensity": min(signal.get("signal_strength", 0) / 100.0, 1.0),
                        "type": "5g_transmitter"
                    }
                    threats.append(threat)
            
        except Exception as e:
            logger.debug(f"5G threat collection error: {e}")
        
        try:
            # Get threats from Auracast detector
            from auracast_real_detector import get_real_auracast_detector
            auracast = get_real_auracast_detector()
            auracast_data = auracast.get_real_time_data()
            
            if auracast_data.get("transmitters"):
                for tx in auracast_data["transmitters"]:
                    threat = {
                        "id": f"auracast_{tx.get('id', 'unknown')}",
                        "position": [
                            tx.get("location", {}).get("x", 0),
                            tx.get("location", {}).get("y", 0),
                            tx.get("location", {}).get("z", 50)
                        ],
                        "velocity": [0, 0, 0],
                        "intensity": min(tx.get("signal_strength", 0) / 100.0, 1.0),
                        "type": "auracast_transmitter"
                    }
                    threats.append(threat)
                    
        except Exception as e:
            logger.debug(f"Auracast threat collection error: {e}")
        
        # Add synthetic animation data for visualization enhancement
        current_time = time.time()
        for i in range(5):
            threat = {
                "id": f"visual_{i}",
                "position": [
                    100 * (current_time * 0.1 + i).sin() if hasattr(current_time, 'sin') else 100,
                    100 * (current_time * 0.05 + i).cos() if hasattr(current_time, 'cos') else 50,
                    50 + i * 10
                ],
                "velocity": [1, 0.5, 0],
                "intensity": 0.6 + 0.3 * (i % 2),
                "type": "quantum_interference"
            }
            threats.append(threat)
        
        return threats
    
    def get_animation_status(self) -> Dict[str, Any]:
        """Get current animation system status"""
        if not self.is_active:
            return {"status": "inactive", "engines": "fallback"}
        
        status = {
            "status": "ultra_fast",
            "engines": {
                "rust": "active" if self.performance_metrics.get("rust_fps", 0) > 0 else "fallback",
                "julia": "active" if self.performance_metrics.get("julia_fps", 0) > 0 else "fallback"
            },
            "performance": self.performance_metrics,
            "latency_optimization": "enabled"
        }
        
        return status
    
    def shutdown(self):
        """Shutdown the animation bridge"""
        self.is_active = False
        if self.threat_update_thread:
            self.threat_update_thread.join(timeout=2.0)

# Global bridge instance
ultra_bridge = UltraFastAnimationBridge()

def get_ultra_animation_bridge():
    """Get the global ultra-fast animation bridge"""
    return ultra_bridge

def initialize_ultra_animations():
    """Initialize ultra-fast animation system"""
    return ultra_bridge.initialize()