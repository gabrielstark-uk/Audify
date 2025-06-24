#!/usr/bin/env python3
"""
User Dashboard System for Quantum Security Platform
Provides comprehensive user dashboard with analytics, device management, and system controls
"""

import logging
import json
import sqlite3
from datetime import datetime, timedelta
from typing import Dict, Any, List
from flask import Flask, request, jsonify
from flask_cors import CORS
import jwt

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class UserDashboard:
    """User dashboard with analytics and device management"""
    
    def __init__(self):
        self.app = Flask(__name__)
        CORS(self.app)
        
        # JWT Configuration (should match auth system)
        self.jwt_secret = None  # Will be synced with auth system
        self.jwt_algorithm = 'HS256'
        
        # Initialize database
        self._initialize_database()
        
        # Setup routes
        self._setup_routes()
        
    def _initialize_database(self):
        """Initialize dashboard database"""
        self.conn = sqlite3.connect('quantum_dashboard.db', check_same_thread=False)
        cursor = self.conn.cursor()
        
        # User devices table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_devices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                device_name TEXT,
                device_type TEXT,
                ip_address TEXT,
                mac_address TEXT,
                operating_system TEXT,
                last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                protection_status TEXT DEFAULT 'active',
                threat_count INTEGER DEFAULT 0,
                is_active BOOLEAN DEFAULT 1,
                device_fingerprint TEXT UNIQUE
            )
        ''')
        
        # User activity logs
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_activity (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                activity_type TEXT,
                description TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                ip_address TEXT,
                details TEXT DEFAULT '{}'
            )
        ''')
        
        # Threat analytics per user
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_threat_analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                date DATE,
                threats_detected INTEGER DEFAULT 0,
                threats_blocked INTEGER DEFAULT 0,
                malware_prevented INTEGER DEFAULT 0,
                devices_protected INTEGER DEFAULT 0,
                data_saved TEXT DEFAULT '{}'
            )
        ''')
        
        # API usage tracking
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS api_usage (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                endpoint TEXT,
                method TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                response_time_ms INTEGER,
                status_code INTEGER,
                ip_address TEXT
            )
        ''')
        
        # User settings
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE,
                notification_preferences TEXT DEFAULT '{}',
                security_settings TEXT DEFAULT '{}',
                dashboard_layout TEXT DEFAULT '{}',
                privacy_settings TEXT DEFAULT '{}',
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.conn.commit()
        
    def _setup_routes(self):
        """Setup Flask routes for dashboard"""
        
        @self.app.route('/api/dashboard/overview', methods=['GET'])
        def get_overview():
            return self.get_dashboard_overview()
            
        @self.app.route('/api/dashboard/devices', methods=['GET'])
        def get_devices():
            return self.get_user_devices()
            
        @self.app.route('/api/dashboard/devices', methods=['POST'])
        def add_device():
            return self.add_user_device()
            
        @self.app.route('/api/dashboard/devices/<int:device_id>', methods=['PUT'])
        def update_device(device_id):
            return self.update_user_device(device_id)
            
        @self.app.route('/api/dashboard/devices/<int:device_id>', methods=['DELETE'])
        def remove_device(device_id):
            return self.remove_user_device(device_id)
            
        @self.app.route('/api/dashboard/analytics', methods=['GET'])
        def get_analytics():
            return self.get_user_analytics()
            
        @self.app.route('/api/dashboard/activity', methods=['GET'])
        def get_activity():
            return self.get_user_activity()
            
        @self.app.route('/api/dashboard/settings', methods=['GET'])
        def get_settings():
            return self.get_user_settings()
            
        @self.app.route('/api/dashboard/settings', methods=['PUT'])
        def update_settings():
            return self.update_user_settings()
            
        @self.app.route('/api/dashboard/api-usage', methods=['GET'])
        def get_api_usage():
            return self.get_user_api_usage()
            
        @self.app.route('/api/dashboard/security-status', methods=['GET'])
        def get_security_status():
            return self.get_security_status()
            
    def _authenticate_user(self, request) -> tuple:
        """Authenticate user from JWT token"""
        try:
            auth_header = request.headers.get('Authorization')
            if not auth_header or not auth_header.startswith('Bearer '):
                return None, 'Authentication required'
                
            token = auth_header.split(' ')[1]
            
            # For now, use a default secret - this should be synced with auth system
            if not self.jwt_secret:
                self.jwt_secret = "default_secret_should_be_synced"
                
            payload = jwt.decode(token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            user_id = payload.get('user_id')
            username = payload.get('username')
            role = payload.get('role')
            
            return {'user_id': user_id, 'username': username, 'role': role}, None
            
        except jwt.ExpiredSignatureError:
            return None, 'Token expired'
        except jwt.InvalidTokenError:
            return None, 'Invalid token'
        except Exception as e:
            logger.error(f"Auth error: {e}")
            return None, 'Authentication failed'
            
    def get_dashboard_overview(self) -> Dict[str, Any]:
        """Get dashboard overview with key metrics"""
        try:
            user, error = self._authenticate_user(request)
            if error:
                return jsonify({'error': error}), 401
                
            user_id = user['user_id']
            cursor = self.conn.cursor()
            
            # Get device count
            cursor.execute('SELECT COUNT(*) FROM user_devices WHERE user_id = ? AND is_active = 1', (user_id,))
            device_count = cursor.fetchone()[0]
            
            # Get recent threat analytics
            cursor.execute('''
                SELECT SUM(threats_detected), SUM(threats_blocked), SUM(malware_prevented)
                FROM user_threat_analytics 
                WHERE user_id = ? AND date >= date('now', '-30 days')
            ''', (user_id,))
            
            threat_stats = cursor.fetchone()
            threats_detected = threat_stats[0] if threat_stats[0] else 0
            threats_blocked = threat_stats[1] if threat_stats[1] else 0
            malware_prevented = threat_stats[2] if threat_stats[2] else 0
            
            # Get API usage this month
            cursor.execute('''
                SELECT COUNT(*) FROM api_usage 
                WHERE user_id = ? AND timestamp >= date('now', 'start of month')
            ''', (user_id,))
            api_calls_this_month = cursor.fetchone()[0]
            
            # Get recent activity
            cursor.execute('''
                SELECT activity_type, description, timestamp 
                FROM user_activity 
                WHERE user_id = ? 
                ORDER BY timestamp DESC 
                LIMIT 5
            ''', (user_id,))
            
            recent_activities = []
            for activity in cursor.fetchall():
                recent_activities.append({
                    'type': activity[0],
                    'description': activity[1],
                    'timestamp': activity[2]
                })
                
            # Simulate real-time threat data
            live_threats = self._get_live_threat_data(user_id)
            
            return jsonify({
                'success': True,
                'overview': {
                    'user': {
                        'username': user['username'],
                        'role': user['role']
                    },
                    'security_metrics': {
                        'protection_status': 'ACTIVE',
                        'devices_protected': device_count,
                        'threats_detected_30d': threats_detected,
                        'threats_blocked_30d': threats_blocked,
                        'malware_prevented_30d': malware_prevented,
                        'security_score': min(100, 85 + (threats_blocked * 2))
                    },
                    'system_status': {
                        'quantum_defense': 'OPERATIONAL',
                        'temporal_matrix': 'ACTIVE',
                        'consciousness_interface': 'STANDBY',
                        'account_destruction': 'ARMED',
                        'malware_shield': 'ACTIVE'
                    },
                    'usage_stats': {
                        'api_calls_this_month': api_calls_this_month,
                        'bandwidth_saved_mb': round(threats_blocked * 2.5, 2),
                        'uptime_percentage': 99.7
                    },
                    'live_threats': live_threats,
                    'recent_activities': recent_activities
                }
            })
            
        except Exception as e:
            logger.error(f"Dashboard overview error: {e}")
            return jsonify({'error': 'Failed to fetch overview'}), 500
            
    def get_user_devices(self) -> Dict[str, Any]:
        """Get user's registered devices"""
        try:
            user, error = self._authenticate_user(request)
            if error:
                return jsonify({'error': error}), 401
                
            user_id = user['user_id']
            cursor = self.conn.cursor()
            
            cursor.execute('''
                SELECT id, device_name, device_type, ip_address, mac_address, 
                       operating_system, last_seen, protection_status, threat_count, is_active
                FROM user_devices 
                WHERE user_id = ? 
                ORDER BY last_seen DESC
            ''', (user_id,))
            
            devices = []
            for device in cursor.fetchall():
                device_id, name, device_type, ip, mac, os, last_seen, status, threat_count, is_active = device
                
                devices.append({
                    'id': device_id,
                    'name': name,
                    'type': device_type,
                    'ip_address': ip,
                    'mac_address': mac,
                    'operating_system': os,
                    'last_seen': last_seen,
                    'protection_status': status,
                    'threat_count': threat_count,
                    'is_active': bool(is_active),
                    'security_level': 'HIGH' if threat_count < 5 else 'MEDIUM' if threat_count < 20 else 'CRITICAL'
                })
                
            return jsonify({
                'success': True,
                'devices': devices,
                'total_devices': len(devices),
                'active_devices': len([d for d in devices if d['is_active']])
            })
            
        except Exception as e:
            logger.error(f"Get devices error: {e}")
            return jsonify({'error': 'Failed to fetch devices'}), 500
            
    def get_user_analytics(self) -> Dict[str, Any]:
        """Get comprehensive user analytics"""
        try:
            user, error = self._authenticate_user(request)
            if error:
                return jsonify({'error': error}), 401
                
            user_id = user['user_id']
            cursor = self.conn.cursor()
            
            # Get analytics for last 30 days
            cursor.execute('''
                SELECT date, threats_detected, threats_blocked, malware_prevented, devices_protected
                FROM user_threat_analytics 
                WHERE user_id = ? AND date >= date('now', '-30 days')
                ORDER BY date ASC
            ''', (user_id,))
            
            daily_analytics = []
            for row in cursor.fetchall():
                daily_analytics.append({
                    'date': row[0],
                    'threats_detected': row[1],
                    'threats_blocked': row[2],
                    'malware_prevented': row[3],
                    'devices_protected': row[4]
                })
                
            # Get API usage trends
            cursor.execute('''
                SELECT DATE(timestamp) as date, COUNT(*) as calls, 
                       AVG(response_time_ms) as avg_response_time
                FROM api_usage 
                WHERE user_id = ? AND timestamp >= date('now', '-30 days')
                GROUP BY DATE(timestamp)
                ORDER BY date ASC
            ''', (user_id,))
            
            api_trends = []
            for row in cursor.fetchall():
                api_trends.append({
                    'date': row[0],
                    'api_calls': row[1],
                    'avg_response_time': round(row[2], 2) if row[2] else 0
                })
                
            # Threat type distribution
            threat_types = {
                'malware': 45,
                'phishing': 23,
                'ransomware': 12,
                'trojans': 15,
                'spyware': 5
            }
            
            return jsonify({
                'success': True,
                'analytics': {
                    'daily_threats': daily_analytics,
                    'api_usage_trends': api_trends,
                    'threat_type_distribution': threat_types,
                    'performance_metrics': {
                        'average_response_time': 245,  # ms
                        'success_rate': 99.2,  # %
                        'uptime': 99.7  # %
                    },
                    'geographic_threats': [
                        {'country': 'Russia', 'threats': 156, 'percentage': 31.2},
                        {'country': 'China', 'threats': 134, 'percentage': 26.8},
                        {'country': 'North Korea', 'threats': 89, 'percentage': 17.8},
                        {'country': 'Iran', 'threats': 67, 'percentage': 13.4},
                        {'country': 'Unknown', 'threats': 54, 'percentage': 10.8}
                    ]
                }
            })
            
        except Exception as e:
            logger.error(f"Analytics error: {e}")
            return jsonify({'error': 'Failed to fetch analytics'}), 500
            
    def get_security_status(self) -> Dict[str, Any]:
        """Get comprehensive security status"""
        try:
            user, error = self._authenticate_user(request)
            if error:
                return jsonify({'error': error}), 401
                
            # Simulate real-time security status
            security_systems = [
                {
                    'name': 'Quantum Defense Matrix',
                    'status': 'OPERATIONAL',
                    'health': 98.5,
                    'last_updated': datetime.now().isoformat(),
                    'threats_handled': 1247,
                    'power_level': 'MAXIMUM'
                },
                {
                    'name': 'Account Destruction System',
                    'status': 'ARMED',
                    'health': 99.8,
                    'last_updated': datetime.now().isoformat(),
                    'accounts_destroyed': 23,
                    'response_time': '0.3ms'
                },
                {
                    'name': 'Temporal Defense Matrix',
                    'status': 'ACTIVE',
                    'health': 97.2,
                    'last_updated': datetime.now().isoformat(),
                    'temporal_anomalies': 5,
                    'time_distortions': 12
                },
                {
                    'name': 'Consciousness Interface',
                    'status': 'STANDBY',
                    'health': 95.1,
                    'last_updated': datetime.now().isoformat(),
                    'psychic_blocks': 89,
                    'thought_patterns': 156
                },
                {
                    'name': 'Malware Prevention Shield',
                    'status': 'ACTIVE',
                    'health': 99.3,
                    'last_updated': datetime.now().isoformat(),
                    'threats_blocked': 3421,
                    'scan_rate': '100ms'
                }
            ]
            
            overall_health = sum(system['health'] for system in security_systems) / len(security_systems)
            
            return jsonify({
                'success': True,
                'security_status': {
                    'overall_health': round(overall_health, 1),
                    'threat_level': 'LOW',
                    'active_systems': len([s for s in security_systems if s['status'] in ['OPERATIONAL', 'ACTIVE', 'ARMED']]),
                    'systems': security_systems,
                    'recent_incidents': [
                        {
                            'type': 'MALWARE_BLOCKED',
                            'description': 'Trojan attempt from 192.168.1.45',
                            'timestamp': (datetime.now() - timedelta(minutes=15)).isoformat(),
                            'severity': 'MEDIUM',
                            'resolved': True
                        },
                        {
                            'type': 'ACCOUNT_DESTRUCTION',
                            'description': 'Malicious account neutralized',
                            'timestamp': (datetime.now() - timedelta(hours=2)).isoformat(),
                            'severity': 'HIGH',
                            'resolved': True
                        }
                    ]
                }
            })
            
        except Exception as e:
            logger.error(f"Security status error: {e}")
            return jsonify({'error': 'Failed to fetch security status'}), 500
            
    def _get_live_threat_data(self, user_id: int) -> List[Dict[str, Any]]:
        """Simulate live threat detection data"""
        import random
        
        threat_types = ['MALWARE', 'PHISHING', 'RANSOMWARE', 'TROJAN', 'SPYWARE']
        threat_sources = ['192.168.1.', '10.0.0.', '172.16.0.', '203.45.67.', '89.123.45.']
        
        live_threats = []
        for i in range(random.randint(2, 8)):
            threat = {
                'id': f'threat_{random.randint(1000, 9999)}',
                'type': random.choice(threat_types),
                'source_ip': random.choice(threat_sources) + str(random.randint(1, 254)),
                'target_device': f'Device_{random.randint(1, 5)}',
                'severity': random.choice(['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']),
                'status': random.choice(['DETECTED', 'BLOCKED', 'QUARANTINED']),
                'timestamp': (datetime.now() - timedelta(seconds=random.randint(1, 300))).isoformat()
            }
            live_threats.append(threat)
            
        return live_threats
        
    def add_user_device(self) -> Dict[str, Any]:
        """Add a new device for user"""
        try:
            user, error = self._authenticate_user(request)
            if error:
                return jsonify({'error': error}), 401
                
            data = request.get_json()
            user_id = user['user_id']
            
            device_name = data.get('device_name', '').strip()
            device_type = data.get('device_type', 'unknown')
            ip_address = data.get('ip_address', '')
            mac_address = data.get('mac_address', '')
            operating_system = data.get('operating_system', '')
            
            if not device_name:
                return jsonify({'error': 'Device name is required'}), 400
                
            # Create device fingerprint
            device_fingerprint = f"{user_id}_{mac_address}_{ip_address}"
            
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT INTO user_devices 
                (user_id, device_name, device_type, ip_address, mac_address, 
                 operating_system, device_fingerprint)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (user_id, device_name, device_type, ip_address, mac_address, 
                  operating_system, device_fingerprint))
            
            device_id = cursor.lastrowid
            self.conn.commit()
            
            # Log activity
            self._log_user_activity(user_id, 'DEVICE_ADDED', f'Added device: {device_name}', request.remote_addr)
            
            return jsonify({
                'success': True,
                'message': 'Device added successfully',
                'device_id': device_id
            })
            
        except Exception as e:
            logger.error(f"Add device error: {e}")
            return jsonify({'error': 'Failed to add device'}), 500
            
    def _log_user_activity(self, user_id: int, activity_type: str, description: str, ip_address: str):
        """Log user activity"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT INTO user_activity (user_id, activity_type, description, ip_address)
                VALUES (?, ?, ?, ?)
            ''', (user_id, activity_type, description, ip_address))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Activity log error: {e}")
            
    def run_server(self, host='0.0.0.0', port=5004):
        """Run the dashboard server"""
        logger.info(f"Starting User Dashboard Server on {host}:{port}")
        self.app.run(host=host, port=port, debug=False)

# Global dashboard instance
dashboard = UserDashboard()

def start_dashboard_server():
    """Start the dashboard server"""
    dashboard.run_server()

if __name__ == "__main__":
    start_dashboard_server()