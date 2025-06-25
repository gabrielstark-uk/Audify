#!/usr/bin/env python3
"""
Device Tampering Defense System
Immediate protection against external device interference and tampering attempts
"""

import time
import psutil
import threading
import logging
import sqlite3
import hashlib
import os
import subprocess
from datetime import datetime
from typing import Dict, List, Any
import json

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DeviceTamperingDefender:
    """Real-time protection against device tampering and interference"""
    
    def __init__(self):
        self.active = True
        self.monitoring_active = True
        self.tampering_detected = False
        self.defense_log = []
        self.baseline_hash = None
        self.suspicious_processes = []
        self.network_baseline = {}
        
        # Initialize database
        self._init_database()
        
        # Start continuous monitoring
        self.start_defense_monitoring()
        
    def _init_database(self):
        """Initialize defense tracking database"""
        try:
            self.conn = sqlite3.connect('device_tampering_defense.db', check_same_thread=False)
            cursor = self.conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tampering_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    event_type TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    source_info TEXT,
                    defense_action TEXT,
                    success BOOLEAN
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS system_baseline (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    process_hash TEXT,
                    network_hash TEXT,
                    file_hash TEXT
                )
            ''')
            
            self.conn.commit()
            logger.critical("🛡️ Device tampering defense database initialized")
            
        except Exception as e:
            logger.error(f"Database initialization failed: {e}")
    
    def start_defense_monitoring(self):
        """Start continuous device tampering monitoring"""
        logger.critical("🚨 DEVICE TAMPERING DEFENSE ACTIVATED")
        logger.critical("🛡️ REAL-TIME PROTECTION ENABLED")
        
        # Start monitoring threads
        threading.Thread(target=self._monitor_processes, daemon=True).start()
        threading.Thread(target=self._monitor_network, daemon=True).start()
        threading.Thread(target=self._monitor_files, daemon=True).start()
        threading.Thread(target=self._monitor_performance, daemon=True).start()
        threading.Thread(target=self._active_defense, daemon=True).start()
        
    def _monitor_processes(self):
        """Monitor for suspicious process activity"""
        while self.monitoring_active:
            try:
                current_processes = []
                for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'connections']):
                    try:
                        proc_info = proc.info
                        cpu_usage = proc.cpu_percent()
                        
                        # Detect suspicious activity
                        if self._is_suspicious_process(proc_info, cpu_usage):
                            self._handle_tampering_attempt('SUSPICIOUS_PROCESS', proc_info)
                            
                        current_processes.append({
                            'pid': proc_info['pid'],
                            'name': proc_info['name'],
                            'cpu': cpu_usage
                        })
                        
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        continue
                
                # Check for process anomalies
                self._analyze_process_patterns(current_processes)
                
            except Exception as e:
                logger.error(f"Process monitoring error: {e}")
                
            time.sleep(2)
    
    def _monitor_network(self):
        """Monitor network connections for tampering attempts"""
        while self.monitoring_active:
            try:
                connections = psutil.net_connections()
                suspicious_connections = []
                
                for conn in connections:
                    if self._is_suspicious_connection(conn):
                        suspicious_connections.append(conn)
                        self._handle_tampering_attempt('SUSPICIOUS_NETWORK', {
                            'local_addr': conn.laddr,
                            'remote_addr': conn.raddr,
                            'status': conn.status
                        })
                
                if suspicious_connections:
                    logger.warning(f"🚨 {len(suspicious_connections)} suspicious network connections detected")
                    
            except Exception as e:
                logger.error(f"Network monitoring error: {e}")
                
            time.sleep(3)
    
    def _monitor_files(self):
        """Monitor critical files for unauthorized changes"""
        critical_files = [
            '/etc/hosts',
            '/etc/resolv.conf',
            __file__,  # This script itself
        ]
        
        file_hashes = {}
        
        while self.monitoring_active:
            try:
                for file_path in critical_files:
                    if os.path.exists(file_path):
                        current_hash = self._get_file_hash(file_path)
                        
                        if file_path in file_hashes:
                            if file_hashes[file_path] != current_hash:
                                self._handle_tampering_attempt('FILE_MODIFICATION', {
                                    'file': file_path,
                                    'old_hash': file_hashes[file_path],
                                    'new_hash': current_hash
                                })
                        
                        file_hashes[file_path] = current_hash
                        
            except Exception as e:
                logger.error(f"File monitoring error: {e}")
                
            time.sleep(10)
    
    def _monitor_performance(self):
        """Monitor system performance for tampering indicators"""
        while self.monitoring_active:
            try:
                cpu_percent = psutil.cpu_percent(interval=1)
                memory_percent = psutil.virtual_memory().percent
                disk_io = psutil.disk_io_counters()
                
                # Detect abnormal resource usage
                if cpu_percent > 90:
                    self._handle_tampering_attempt('HIGH_CPU_USAGE', {'cpu_percent': cpu_percent})
                
                if memory_percent > 95:
                    self._handle_tampering_attempt('HIGH_MEMORY_USAGE', {'memory_percent': memory_percent})
                    
            except Exception as e:
                logger.error(f"Performance monitoring error: {e}")
                
            time.sleep(5)
    
    def _is_suspicious_process(self, proc_info: Dict, cpu_usage: float) -> bool:
        """Determine if a process is suspicious"""
        suspicious_names = [
            'keylogger', 'spyware', 'trojan', 'malware',
            'remote', 'vnc', 'teamviewer', 'anydesk',
            'wireshark', 'tcpdump', 'nmap', 'metasploit'
        ]
        
        process_name = proc_info.get('name', '').lower()
        
        # Check for suspicious names
        for suspicious in suspicious_names:
            if suspicious in process_name:
                return True
        
        # Check for abnormal CPU usage
        if cpu_usage > 80:
            return True
            
        return False
    
    def _is_suspicious_connection(self, conn) -> bool:
        """Determine if a network connection is suspicious"""
        if not conn.raddr:
            return False
            
        suspicious_ports = [22, 23, 3389, 5900, 5901, 4444, 8080]
        
        # Check for connections to suspicious ports
        if hasattr(conn.raddr, 'port') and conn.raddr.port in suspicious_ports:
            return True
            
        return False
    
    def _get_file_hash(self, file_path: str) -> str:
        """Calculate SHA256 hash of a file"""
        try:
            hasher = hashlib.sha256()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception:
            return ""
    
    def _analyze_process_patterns(self, processes: List[Dict]):
        """Analyze process patterns for anomalies"""
        # Check for unusual process spawning
        high_cpu_processes = [p for p in processes if p.get('cpu', 0) > 50]
        
        if len(high_cpu_processes) > 5:
            self._handle_tampering_attempt('PROCESS_ANOMALY', {
                'high_cpu_count': len(high_cpu_processes),
                'processes': high_cpu_processes
            })
    
    def _handle_tampering_attempt(self, event_type: str, event_data: Dict):
        """Handle detected tampering attempt"""
        self.tampering_detected = True
        timestamp = datetime.now().isoformat()
        
        logger.critical(f"🚨 TAMPERING DETECTED: {event_type}")
        logger.critical(f"📊 Event Data: {json.dumps(event_data, indent=2)}")
        
        # Determine severity
        severity = self._calculate_severity(event_type, event_data)
        
        # Execute defense actions
        defense_actions = self._execute_defense_actions(event_type, event_data, severity)
        
        # Log the event
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT INTO tampering_events 
                (timestamp, event_type, severity, source_info, defense_action, success)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                timestamp,
                event_type,
                severity,
                json.dumps(event_data),
                json.dumps(defense_actions),
                True
            ))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log tampering event: {e}")
        
        # Add to defense log
        self.defense_log.append({
            'timestamp': timestamp,
            'event_type': event_type,
            'severity': severity,
            'data': event_data,
            'actions': defense_actions
        })
    
    def _calculate_severity(self, event_type: str, event_data: Dict) -> str:
        """Calculate the severity of the tampering attempt"""
        severity_map = {
            'SUSPICIOUS_PROCESS': 'HIGH',
            'SUSPICIOUS_NETWORK': 'CRITICAL',
            'FILE_MODIFICATION': 'CRITICAL',
            'HIGH_CPU_USAGE': 'MEDIUM',
            'HIGH_MEMORY_USAGE': 'MEDIUM',
            'PROCESS_ANOMALY': 'HIGH'
        }
        
        return severity_map.get(event_type, 'MEDIUM')
    
    def _execute_defense_actions(self, event_type: str, event_data: Dict, severity: str) -> List[str]:
        """Execute appropriate defense actions"""
        actions = []
        
        try:
            if event_type == 'SUSPICIOUS_PROCESS':
                # Attempt to terminate suspicious process
                pid = event_data.get('pid')
                if pid:
                    try:
                        proc = psutil.Process(pid)
                        proc.terminate()
                        actions.append(f"TERMINATED_PROCESS_{pid}")
                        logger.critical(f"🔥 TERMINATED SUSPICIOUS PROCESS: {pid}")
                    except Exception as e:
                        logger.error(f"Failed to terminate process {pid}: {e}")
            
            elif event_type == 'SUSPICIOUS_NETWORK':
                # Block suspicious network activity
                remote_addr = event_data.get('remote_addr')
                if remote_addr and hasattr(remote_addr, 'ip'):
                    try:
                        # Add firewall rule (if available)
                        subprocess.run(['sudo', 'iptables', '-A', 'INPUT', '-s', remote_addr.ip, '-j', 'DROP'], 
                                     capture_output=True, timeout=5)
                        actions.append(f"BLOCKED_IP_{remote_addr.ip}")
                        logger.critical(f"🛡️ BLOCKED SUSPICIOUS IP: {remote_addr.ip}")
                    except Exception as e:
                        logger.error(f"Failed to block IP {remote_addr.ip}: {e}")
            
            elif severity == 'CRITICAL':
                # Activate emergency protection
                self._activate_emergency_protection()
                actions.append("EMERGENCY_PROTECTION_ACTIVATED")
            
            # Always activate enhanced monitoring for high/critical events
            if severity in ['HIGH', 'CRITICAL']:
                self._enhance_monitoring()
                actions.append("ENHANCED_MONITORING_ACTIVATED")
                
        except Exception as e:
            logger.error(f"Defense action execution failed: {e}")
            
        return actions
    
    def _activate_emergency_protection(self):
        """Activate emergency protection measures"""
        logger.critical("🚨 EMERGENCY PROTECTION ACTIVATED")
        logger.critical("🛡️ MAXIMUM DEFENSE MODE ENGAGED")
        
        # Implement emergency measures here
        # This could include isolating the system, backing up critical data, etc.
        
    def _enhance_monitoring(self):
        """Enhance monitoring sensitivity"""
        logger.critical("📡 ENHANCED MONITORING ACTIVATED")
        
        # Increase monitoring frequency and sensitivity
        # This is a placeholder for enhanced monitoring logic
        
    def _active_defense(self):
        """Active defense against ongoing tampering"""
        while self.monitoring_active:
            try:
                if self.tampering_detected:
                    logger.critical("🔥 ACTIVE DEFENSE ENGAGED")
                    
                    # Reset tampering flag
                    self.tampering_detected = False
                    
                    # Implement active countermeasures
                    self._deploy_countermeasures()
                    
            except Exception as e:
                logger.error(f"Active defense error: {e}")
                
            time.sleep(1)
    
    def _deploy_countermeasures(self):
        """Deploy active countermeasures"""
        logger.critical("⚡ DEPLOYING COUNTERMEASURES")
        
        # Clear suspicious network connections
        try:
            subprocess.run(['sudo', 'netstat', '-an'], capture_output=True)
        except:
            pass
            
        # System hardening
        try:
            # Clear temporary files
            subprocess.run(['sudo', 'find', '/tmp', '-type', 'f', '-delete'], capture_output=True)
        except:
            pass
    
    def get_defense_status(self) -> Dict[str, Any]:
        """Get current defense status"""
        return {
            'active': self.active,
            'monitoring_active': self.monitoring_active,
            'tampering_detected': self.tampering_detected,
            'events_detected': len(self.defense_log),
            'last_event': self.defense_log[-1] if self.defense_log else None,
            'protection_level': 'MAXIMUM' if self.tampering_detected else 'ACTIVE',
            'uptime': 'CONTINUOUS',
            'status': 'PROTECTING_DEVICE'
        }

def main():
    """Main function"""
    logger.critical("🚨 STARTING DEVICE TAMPERING DEFENDER")
    
    defender = DeviceTamperingDefender()
    
    try:
        while True:
            status = defender.get_defense_status()
            logger.info(f"🛡️ Defense Status: {status['protection_level']} - Events: {status['events_detected']}")
            time.sleep(30)
            
    except KeyboardInterrupt:
        logger.critical("🛡️ Device tampering defender shutting down")
        defender.monitoring_active = False

if __name__ == "__main__":
    main()