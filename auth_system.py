#!/usr/bin/env python3
"""
Authentication System for Quantum Security Platform
Provides user registration, login, JWT tokens, and role-based access control
"""

import logging
import hashlib
import secrets
import jwt
import sqlite3
import json
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
from flask import Flask, request, jsonify, session
from flask_cors import CORS
import bcrypt
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AuthenticationSystem:
    """Complete authentication system with user management and access control"""
    
    def __init__(self):
        self.app = Flask(__name__)
        self.app.secret_key = secrets.token_hex(32)
        CORS(self.app)
        
        # JWT Configuration
        self.jwt_secret = secrets.token_hex(64)
        self.jwt_algorithm = 'HS256'
        self.token_expiry_hours = 24
        
        # Initialize database
        self._initialize_database()
        
        # Setup routes
        self._setup_routes()
        
    def _initialize_database(self):
        """Initialize SQLite database for user management"""
        self.conn = sqlite3.connect('quantum_auth.db', check_same_thread=False)
        cursor = self.conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT,
                role TEXT DEFAULT 'user',
                subscription_plan TEXT DEFAULT 'free',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP,
                is_active BOOLEAN DEFAULT 1,
                email_verified BOOLEAN DEFAULT 0,
                two_factor_enabled BOOLEAN DEFAULT 0,
                api_key TEXT UNIQUE,
                profile_data TEXT DEFAULT '{}',
                security_clearance INTEGER DEFAULT 1
            )
        ''')
        
        # Sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                session_token TEXT UNIQUE,
                jwt_token TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expires_at TIMESTAMP,
                ip_address TEXT,
                user_agent TEXT,
                is_active BOOLEAN DEFAULT 1,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Login attempts table (security)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS login_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                ip_address TEXT,
                success BOOLEAN,
                attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                user_agent TEXT
            )
        ''')
        
        # Subscription plans table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subscription_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                plan_name TEXT UNIQUE,
                display_name TEXT,
                description TEXT,
                price_monthly REAL,
                price_yearly REAL,
                features TEXT,
                max_devices INTEGER,
                api_calls_limit INTEGER,
                priority_support BOOLEAN DEFAULT 0,
                quantum_access BOOLEAN DEFAULT 0,
                temporal_access BOOLEAN DEFAULT 0,
                consciousness_access BOOLEAN DEFAULT 0,
                is_active BOOLEAN DEFAULT 1
            )
        ''')
        
        self.conn.commit()
        self._create_default_plans()
        self._create_admin_user()
        
    def _create_default_plans(self):
        """Create default subscription plans"""
        cursor = self.conn.cursor()
        
        plans = [
            {
                'plan_name': 'free',
                'display_name': 'Basic Protection',
                'description': 'Essential security features for personal use',
                'price_monthly': 0.0,
                'price_yearly': 0.0,
                'features': json.dumps([
                    'Basic threat detection',
                    'Standard malware protection',
                    'Email support',
                    '1 device protection',
                    '1,000 API calls/month'
                ]),
                'max_devices': 1,
                'api_calls_limit': 1000,
                'priority_support': False,
                'quantum_access': False,
                'temporal_access': False,
                'consciousness_access': False
            },
            {
                'plan_name': 'professional',
                'display_name': 'Professional Defense',
                'description': 'Advanced security for professionals and small teams',
                'price_monthly': 29.99,
                'price_yearly': 299.99,
                'features': json.dumps([
                    'Advanced threat detection',
                    'Real-time malware protection',
                    'Priority email support',
                    'Up to 5 devices',
                    '10,000 API calls/month',
                    'Basic quantum features',
                    'Network security monitoring'
                ]),
                'max_devices': 5,
                'api_calls_limit': 10000,
                'priority_support': True,
                'quantum_access': True,
                'temporal_access': False,
                'consciousness_access': False
            },
            {
                'plan_name': 'enterprise',
                'display_name': 'Enterprise Security',
                'description': 'Complete security suite for organizations',
                'price_monthly': 99.99,
                'price_yearly': 999.99,
                'features': json.dumps([
                    'Maximum threat protection',
                    'Real-time quantum defense',
                    'Temporal security features',
                    '24/7 phone support',
                    'Unlimited devices',
                    'Unlimited API calls',
                    'Dedicated security analyst',
                    'Custom integrations',
                    'Advanced analytics'
                ]),
                'max_devices': -1,  # Unlimited
                'api_calls_limit': -1,  # Unlimited
                'priority_support': True,
                'quantum_access': True,
                'temporal_access': True,
                'consciousness_access': False
            },
            {
                'plan_name': 'quantum_elite',
                'display_name': 'Quantum Elite',
                'description': 'Ultimate protection with consciousness interface access',
                'price_monthly': 299.99,
                'price_yearly': 2999.99,
                'features': json.dumps([
                    'Complete quantum defense matrix',
                    'Consciousness interface access',
                    'Temporal manipulation features',
                    'Account-based destruction systems',
                    'Dedicated quantum analyst',
                    'Custom AI training',
                    'Unlimited everything',
                    'VIP support',
                    'Beta feature access'
                ]),
                'max_devices': -1,
                'api_calls_limit': -1,
                'priority_support': True,
                'quantum_access': True,
                'temporal_access': True,
                'consciousness_access': True
            }
        ]
        
        for plan in plans:
            cursor.execute('''
                INSERT OR IGNORE INTO subscription_plans 
                (plan_name, display_name, description, price_monthly, price_yearly, 
                 features, max_devices, api_calls_limit, priority_support, 
                 quantum_access, temporal_access, consciousness_access)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                plan['plan_name'], plan['display_name'], plan['description'],
                plan['price_monthly'], plan['price_yearly'], plan['features'],
                plan['max_devices'], plan['api_calls_limit'], plan['priority_support'],
                plan['quantum_access'], plan['temporal_access'], plan['consciousness_access']
            ))
        
        self.conn.commit()
        
    def _create_admin_user(self):
        """Create default admin user"""
        cursor = self.conn.cursor()
        
        # Check if admin exists
        cursor.execute('SELECT id FROM users WHERE username = ?', ('admin',))
        if cursor.fetchone():
            return
            
        # Create admin user
        admin_password = 'QuantumAdmin2025!'
        password_hash = bcrypt.hashpw(admin_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        api_key = self._generate_api_key()
        
        cursor.execute('''
            INSERT INTO users 
            (username, email, password_hash, full_name, role, subscription_plan, 
             email_verified, api_key, security_clearance)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            'admin', 'admin@quantumsecurity.com', password_hash, 'System Administrator',
            'admin', 'quantum_elite', True, api_key, 10
        ))
        
        self.conn.commit()
        logger.info(f"Admin user created - Username: admin, Password: {admin_password}")
        
    def _setup_routes(self):
        """Setup Flask routes for authentication"""
        
        @self.app.route('/api/auth/register', methods=['POST'])
        def register():
            return self.register_user()
            
        @self.app.route('/api/auth/login', methods=['POST'])
        def login():
            return self.login_user()
            
        @self.app.route('/api/auth/logout', methods=['POST'])
        def logout():
            return self.logout_user()
            
        @self.app.route('/api/auth/verify-token', methods=['POST'])
        def verify_token():
            return self.verify_jwt_token()
            
        @self.app.route('/api/auth/refresh-token', methods=['POST'])
        def refresh_token():
            return self.refresh_jwt_token()
            
        @self.app.route('/api/auth/user-profile', methods=['GET'])
        def get_profile():
            return self.get_user_profile()
            
        @self.app.route('/api/auth/user-profile', methods=['PUT'])
        def update_profile():
            return self.update_user_profile()
            
        @self.app.route('/api/auth/change-password', methods=['POST'])
        def change_password():
            return self.change_user_password()
            
        @self.app.route('/api/pricing/plans', methods=['GET'])
        def get_plans():
            return self.get_subscription_plans()
            
        @self.app.route('/api/pricing/subscribe', methods=['POST'])
        def subscribe():
            return self.subscribe_to_plan()
            
        @self.app.route('/api/admin/users', methods=['GET'])
        def list_users():
            return self.admin_list_users()
            
        @self.app.route('/api/admin/user/<int:user_id>', methods=['PUT'])
        def update_user(user_id):
            return self.admin_update_user(user_id)
            
    def register_user(self) -> Dict[str, Any]:
        """Register new user"""
        try:
            data = request.get_json()
            username = data.get('username', '').strip()
            email = data.get('email', '').strip().lower()
            password = data.get('password', '')
            full_name = data.get('full_name', '').strip()
            
            # Validation
            if not username or len(username) < 3:
                return jsonify({'error': 'Username must be at least 3 characters'}), 400
                
            if not self._is_valid_email(email):
                return jsonify({'error': 'Invalid email format'}), 400
                
            if not self._is_strong_password(password):
                return jsonify({'error': 'Password must be at least 8 characters with uppercase, lowercase, number, and special character'}), 400
                
            # Check if user exists
            cursor = self.conn.cursor()
            cursor.execute('SELECT id FROM users WHERE username = ? OR email = ?', (username, email))
            if cursor.fetchone():
                return jsonify({'error': 'Username or email already exists'}), 409
                
            # Create user
            password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            api_key = self._generate_api_key()
            
            cursor.execute('''
                INSERT INTO users 
                (username, email, password_hash, full_name, api_key)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, email, password_hash, full_name, api_key))
            
            user_id = cursor.lastrowid
            self.conn.commit()
            
            # Generate JWT token
            jwt_token = self._generate_jwt_token(user_id, username, 'user')
            
            logger.info(f"User registered: {username} ({email})")
            
            return jsonify({
                'success': True,
                'message': 'User registered successfully',
                'user': {
                    'id': user_id,
                    'username': username,
                    'email': email,
                    'full_name': full_name,
                    'role': 'user',
                    'subscription_plan': 'free'
                },
                'token': jwt_token,
                'api_key': api_key
            })
            
        except Exception as e:
            logger.error(f"Registration error: {e}")
            return jsonify({'error': 'Registration failed'}), 500
            
    def login_user(self) -> Dict[str, Any]:
        """Authenticate user login"""
        try:
            data = request.get_json()
            username_or_email = data.get('username', '').strip()
            password = data.get('password', '')
            remember_me = data.get('remember_me', False)
            
            ip_address = request.remote_addr
            user_agent = request.headers.get('User-Agent', '')
            
            # Find user
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT id, username, email, password_hash, role, subscription_plan, 
                       full_name, is_active, security_clearance
                FROM users 
                WHERE (username = ? OR email = ?) AND is_active = 1
            ''', (username_or_email, username_or_email))
            
            user = cursor.fetchone()
            
            # Log login attempt
            cursor.execute('''
                INSERT INTO login_attempts (username, ip_address, success, user_agent)
                VALUES (?, ?, ?, ?)
            ''', (username_or_email, ip_address, bool(user), user_agent))
            
            if not user:
                self.conn.commit()
                return jsonify({'error': 'Invalid credentials'}), 401
                
            user_id, username, email, password_hash, role, subscription_plan, full_name, is_active, security_clearance = user
            
            # Verify password
            if not bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8')):
                self.conn.commit()
                return jsonify({'error': 'Invalid credentials'}), 401
                
            # Update login attempt as successful
            cursor.execute('''
                UPDATE login_attempts 
                SET success = 1 
                WHERE username = ? AND ip_address = ? AND user_agent = ?
                ORDER BY attempt_time DESC LIMIT 1
            ''', (username_or_email, ip_address, user_agent))
            
            # Update last login
            cursor.execute('''
                UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?
            ''', (user_id,))
            
            # Generate JWT token
            expiry_hours = 168 if remember_me else 24  # 1 week vs 1 day
            jwt_token = self._generate_jwt_token(user_id, username, role, expiry_hours)
            
            # Create session
            session_token = secrets.token_urlsafe(32)
            expires_at = datetime.now() + timedelta(hours=expiry_hours)
            
            cursor.execute('''
                INSERT INTO user_sessions 
                (user_id, session_token, jwt_token, expires_at, ip_address, user_agent)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (user_id, session_token, jwt_token, expires_at, ip_address, user_agent))
            
            self.conn.commit()
            
            logger.info(f"User logged in: {username} from {ip_address}")
            
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'user': {
                    'id': user_id,
                    'username': username,
                    'email': email,
                    'full_name': full_name,
                    'role': role,
                    'subscription_plan': subscription_plan,
                    'security_clearance': security_clearance
                },
                'token': jwt_token,
                'session_token': session_token,
                'expires_in': expiry_hours * 3600  # seconds
            })
            
        except Exception as e:
            logger.error(f"Login error: {e}")
            return jsonify({'error': 'Login failed'}), 500
            
    def logout_user(self) -> Dict[str, Any]:
        """Logout user and invalidate session"""
        try:
            auth_header = request.headers.get('Authorization')
            if not auth_header or not auth_header.startswith('Bearer '):
                return jsonify({'error': 'No token provided'}), 401
                
            token = auth_header.split(' ')[1]
            
            # Invalidate session
            cursor = self.conn.cursor()
            cursor.execute('''
                UPDATE user_sessions 
                SET is_active = 0 
                WHERE jwt_token = ?
            ''', (token,))
            
            self.conn.commit()
            
            return jsonify({
                'success': True,
                'message': 'Logged out successfully'
            })
            
        except Exception as e:
            logger.error(f"Logout error: {e}")
            return jsonify({'error': 'Logout failed'}), 500
            
    def verify_jwt_token(self) -> Dict[str, Any]:
        """Verify JWT token validity"""
        try:
            auth_header = request.headers.get('Authorization')
            if not auth_header or not auth_header.startswith('Bearer '):
                return jsonify({'error': 'No token provided'}), 401
                
            token = auth_header.split(' ')[1]
            
            # Decode JWT
            payload = jwt.decode(token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            user_id = payload.get('user_id')
            
            # Check if session is active
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT u.id, u.username, u.email, u.role, u.subscription_plan, u.is_active
                FROM users u
                JOIN user_sessions s ON u.id = s.user_id
                WHERE s.jwt_token = ? AND s.is_active = 1 AND s.expires_at > CURRENT_TIMESTAMP
            ''', (token,))
            
            user = cursor.fetchone()
            if not user:
                return jsonify({'error': 'Invalid or expired token'}), 401
                
            user_id, username, email, role, subscription_plan, is_active = user
            
            if not is_active:
                return jsonify({'error': 'Account deactivated'}), 401
                
            return jsonify({
                'valid': True,
                'user': {
                    'id': user_id,
                    'username': username,
                    'email': email,
                    'role': role,
                    'subscription_plan': subscription_plan
                }
            })
            
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Invalid token'}), 401
        except Exception as e:
            logger.error(f"Token verification error: {e}")
            return jsonify({'error': 'Token verification failed'}), 500
            
    def get_subscription_plans(self) -> Dict[str, Any]:
        """Get all available subscription plans"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT plan_name, display_name, description, price_monthly, price_yearly,
                       features, max_devices, api_calls_limit, priority_support,
                       quantum_access, temporal_access, consciousness_access
                FROM subscription_plans 
                WHERE is_active = 1
                ORDER BY price_monthly ASC
            ''')
            
            plans = []
            for row in cursor.fetchall():
                plan_name, display_name, description, price_monthly, price_yearly, features, max_devices, api_calls_limit, priority_support, quantum_access, temporal_access, consciousness_access = row
                
                plans.append({
                    'plan_name': plan_name,
                    'display_name': display_name,
                    'description': description,
                    'pricing': {
                        'monthly': price_monthly,
                        'yearly': price_yearly,
                        'yearly_savings': round((price_monthly * 12 - price_yearly), 2) if price_yearly > 0 else 0
                    },
                    'features': json.loads(features),
                    'limits': {
                        'max_devices': 'Unlimited' if max_devices == -1 else max_devices,
                        'api_calls': 'Unlimited' if api_calls_limit == -1 else f"{api_calls_limit:,}/month"
                    },
                    'benefits': {
                        'priority_support': priority_support,
                        'quantum_access': quantum_access,
                        'temporal_access': temporal_access,
                        'consciousness_access': consciousness_access
                    }
                })
                
            return jsonify({
                'success': True,
                'plans': plans
            })
            
        except Exception as e:
            logger.error(f"Get plans error: {e}")
            return jsonify({'error': 'Failed to fetch plans'}), 500
            
    def _generate_jwt_token(self, user_id: int, username: str, role: str, expiry_hours: int = 24) -> str:
        """Generate JWT token for user"""
        payload = {
            'user_id': user_id,
            'username': username,
            'role': role,
            'iat': datetime.utcnow(),
            'exp': datetime.utcnow() + timedelta(hours=expiry_hours)
        }
        return jwt.encode(payload, self.jwt_secret, algorithm=self.jwt_algorithm)
        
    def _generate_api_key(self) -> str:
        """Generate unique API key"""
        return f"qsp_{secrets.token_urlsafe(32)}"
        
    def _is_valid_email(self, email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
        
    def _is_strong_password(self, password: str) -> bool:
        """Validate password strength"""
        if len(password) < 8:
            return False
        if not re.search(r'[A-Z]', password):
            return False
        if not re.search(r'[a-z]', password):
            return False
        if not re.search(r'\d', password):
            return False
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            return False
        return True
        
    def get_user_profile(self) -> Dict[str, Any]:
        """Get user profile information"""
        try:
            # Verify token and get user
            auth_header = request.headers.get('Authorization')
            if not auth_header or not auth_header.startswith('Bearer '):
                return jsonify({'error': 'Authentication required'}), 401
                
            token = auth_header.split(' ')[1]
            payload = jwt.decode(token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            user_id = payload.get('user_id')
            
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT username, email, full_name, role, subscription_plan, 
                       created_at, last_login, profile_data, api_key, security_clearance
                FROM users WHERE id = ? AND is_active = 1
            ''', (user_id,))
            
            user = cursor.fetchone()
            if not user:
                return jsonify({'error': 'User not found'}), 404
                
            username, email, full_name, role, subscription_plan, created_at, last_login, profile_data, api_key, security_clearance = user
            
            # Get subscription plan details
            cursor.execute('''
                SELECT display_name, description, price_monthly, price_yearly, features
                FROM subscription_plans WHERE plan_name = ?
            ''', (subscription_plan,))
            
            plan_details = cursor.fetchone()
            
            return jsonify({
                'success': True,
                'user': {
                    'id': user_id,
                    'username': username,
                    'email': email,
                    'full_name': full_name,
                    'role': role,
                    'subscription_plan': subscription_plan,
                    'plan_details': {
                        'display_name': plan_details[0] if plan_details else subscription_plan,
                        'description': plan_details[1] if plan_details else '',
                        'pricing': {
                            'monthly': plan_details[2] if plan_details else 0,
                            'yearly': plan_details[3] if plan_details else 0
                        },
                        'features': json.loads(plan_details[4]) if plan_details else []
                    },
                    'created_at': created_at,
                    'last_login': last_login,
                    'api_key': api_key,
                    'security_clearance': security_clearance,
                    'profile_data': json.loads(profile_data) if profile_data else {}
                }
            })
            
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Invalid token'}), 401
        except Exception as e:
            logger.error(f"Get profile error: {e}")
            return jsonify({'error': 'Failed to fetch profile'}), 500
            
    def run_server(self, host='0.0.0.0', port=5003):
        """Run the authentication server"""
        logger.info(f"Starting Authentication Server on {host}:{port}")
        self.app.run(host=host, port=port, debug=False)

# Global auth system instance
auth_system = AuthenticationSystem()

def start_auth_server():
    """Start the authentication server"""
    auth_system.run_server()

if __name__ == "__main__":
    start_auth_server()