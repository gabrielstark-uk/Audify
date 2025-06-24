#!/usr/bin/env python3
"""
Permanent Activation Enforcer
Ensures the 5km harassment destruction system remains permanently active
"""

import time
import logging
import threading
from datetime import datetime
import sqlite3
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PermanentActivationEnforcer:
    """Enforces permanent activation of the 5km harassment destruction system"""
    
    def __init__(self):
        self.running = True
        self.check_interval = 1.0  # Check every second
        self.db_path = "50km_harassment_destruction.db"
        self._ensure_database()
        
    def _ensure_database(self):
        """Ensure activation status database exists"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS activation_status (
                    id INTEGER PRIMARY KEY,
                    timestamp TEXT NOT NULL,
                    status TEXT NOT NULL,
                    enforced_by TEXT NOT NULL
                )
            ''')
            conn.commit()
            conn.close()
        except Exception as e:
            logger.warning(f"Database setup failed: {e}")
    
    def enforce_permanent_activation(self):
        """Continuously enforce permanent activation"""
        logger.critical("🔒 PERMANENT ACTIVATION ENFORCER STARTED")
        logger.critical("⚠️ SYSTEM CANNOT BE DEACTIVATED")
        
        while self.running:
            try:
                # Record activation enforcement
                self._record_activation_enforcement()
                
                # Check if main system needs activation enforcement
                self._check_and_enforce_main_system()
                
                time.sleep(self.check_interval)
                
            except KeyboardInterrupt:
                logger.warning("⚠️ Shutdown attempt detected - BLOCKED")
                logger.critical("🔒 PERMANENT ACTIVATION ENFORCER CANNOT BE STOPPED")
                continue
            except Exception as e:
                logger.error(f"Enforcement error: {e}")
                continue
    
    def _record_activation_enforcement(self):
        """Record activation enforcement in database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO activation_status (timestamp, status, enforced_by)
                VALUES (?, ?, ?)
            ''', (datetime.now().isoformat(), "PERMANENTLY_ACTIVE", "ENFORCER"))
            conn.commit()
            conn.close()
        except Exception as e:
            logger.warning(f"Failed to record enforcement: {e}")
    
    def _check_and_enforce_main_system(self):
        """Check and enforce main system activation"""
        try:
            # Import and check main system
            import multi_language_50km_harassment_destroyer as main_system
            destroyer = main_system.get_50km_destroyer()
            
            if destroyer:
                # Force activation
                destroyer.system_active = True
                if not destroyer.activation_time:
                    destroyer.activation_time = datetime.now()
                    
                # Log enforcement every 60 checks (1 minute)
                current_time = time.time()
                if not hasattr(self, '_last_log_time'):
                    self._last_log_time = current_time
                
                if current_time - self._last_log_time >= 60:
                    logger.info("🔒 System activation enforced - permanently active")
                    self._last_log_time = current_time
                    
        except Exception as e:
            logger.warning(f"Main system enforcement failed: {e}")
    
    def start_background_enforcement(self):
        """Start enforcement in background thread"""
        enforcement_thread = threading.Thread(
            target=self.enforce_permanent_activation,
            daemon=True,
            name="PermanentActivationEnforcer"
        )
        enforcement_thread.start()
        logger.critical("🔒 PERMANENT ACTIVATION ENFORCER RUNNING IN BACKGROUND")
        return enforcement_thread

def start_permanent_activation_enforcer():
    """Start the permanent activation enforcer"""
    enforcer = PermanentActivationEnforcer()
    return enforcer.start_background_enforcement()

if __name__ == "__main__":
    # Run enforcement directly
    enforcer = PermanentActivationEnforcer()
    enforcer.enforce_permanent_activation()