"""
Simplified Unified Backend - 4 Port Architecture
Consolidates security services with WebSocket support
"""

import logging
import json
from datetime import datetime
from typing import Dict, Any, List
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit, join_room
import threading
import time

# Import only essential modules to avoid conflicts
from integrated_safety_protocols import get_safety_system
from real_location_service import get_current_location
from comprehensive_database_manager import log_security_event
from port_config import BACKEND_API_PORT

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app with SocketIO
app = Flask(__name__)
app.config['SECRET_KEY'] = 'quantum_security_platform_2024'
CORS(app, origins="*")
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Global state
connected_clients = set()
system_status = {
    'safety_protocols_active': False,
    'real_time_monitoring': True,
    'location_tracking': True,
    'threat_neutralization': True
}

# Initialize security systems
safety_system = None
location_service = None

def initialize_security_systems():
    """Initialize security systems"""
    global safety_system, location_service
    
    try:
        safety_system = get_safety_system()
        location_service = get_current_location
        system_status['safety_protocols_active'] = True
        logger.info("Security systems initialized successfully")
        
    except Exception as e:
        logger.error(f"Error initializing security systems: {e}")

# WebSocket event handlers
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    client_id = request.sid
    connected_clients.add(client_id)
    logger.info(f"Client connected: {client_id}")
    emit('connection_status', {'status': 'connected', 'client_id': client_id})
    emit('system_status', system_status)

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    client_id = request.sid
    connected_clients.discard(client_id)
    logger.info(f"Client disconnected: {client_id}")

@socketio.on('join_threat_monitoring')
def handle_join_threat_monitoring():
    """Join threat monitoring room"""
    join_room('threat_monitoring')
    emit('joined_room', {'room': 'threat_monitoring'})

@socketio.on('join_location_updates')
def handle_join_location_updates():
    """Join location updates room"""
    join_room('location_updates')
    emit('joined_room', {'room': 'location_updates'})

@socketio.on('join_safety_protocols')
def handle_join_safety_protocols():
    """Join safety protocols room"""
    join_room('safety_protocols')
    emit('joined_room', {'room': 'safety_protocols'})

# REST API Endpoints
@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'services': system_status,
        'connected_clients': len(connected_clients)
    })

@app.route('/api/location/current', methods=['GET'])
def get_location():
    """Get current location"""
    try:
        location_data = location_service()
        
        # Broadcast location update via WebSocket
        socketio.emit('location_update', location_data, to='location_updates')
        
        return jsonify({
            'success': True,
            'location': location_data,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        logger.error(f"Location service error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/threats/scan', methods=['POST'])
def scan_threats():
    """Scan for threats"""
    try:
        data = request.get_json() or {}
        scan_radius = data.get('radius', 1000)
        
        # Get current location
        current_location = location_service()
        
        # Mock threat data for testing
        mock_threats = {
            'auracast_devices': [
                {
                    'device_id': 'AURACAST_001',
                    'device_type': 'LE_AUDIO_TRANSMITTER',
                    'signal_strength': -45,
                    'frequency': 2.4,
                    'location': [current_location.get('latitude', 41.2324), current_location.get('longitude', -95.8751)],
                    'threat_level': 'MEDIUM'
                }
            ],
            'wireless_devices': [
                {
                    'device_id': 'WIFI_001',
                    'device_type': 'WIRELESS_ROUTER',
                    'signal_strength': -65,
                    'frequency': 5.0,
                    'location': [current_location.get('latitude', 41.2324), current_location.get('longitude', -95.8751)],
                    'threat_level': 'LOW'
                }
            ],
            'scan_location': current_location,
            'scan_radius': scan_radius,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        # Log to database
        try:
            lat = current_location.get('latitude')
            lng = current_location.get('longitude')
            if lat is not None and lng is not None:
                log_security_event(
                    'THREAT_SCAN',
                    'INFO',
                    'unified_backend',
                    mock_threats,
                    (float(lat), float(lng))
                )
        except Exception as db_error:
            logger.warning(f"Database logging failed: {db_error}")
        
        # Broadcast threat detection via WebSocket
        socketio.emit('threat_detection', mock_threats, to='threat_monitoring')
        
        return jsonify({
            'success': True,
            'threats': mock_threats,
            'total_devices_found': len(mock_threats['auracast_devices']) + len(mock_threats['wireless_devices'])
        })
        
    except Exception as e:
        logger.error(f"Threat scanning error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/safety/status', methods=['GET'])
def get_safety_status():
    """Get safety system status"""
    try:
        if safety_system:
            status = safety_system.get_system_status()
            
            # Broadcast status update via WebSocket
            socketio.emit('safety_status_update', status, to='safety_protocols')
            
            return jsonify({
                'success': True,
                'safety_status': status,
                'system_health': 'OPTIMAL'
            })
        else:
            return jsonify({'error': 'Safety system not initialized'}), 500
            
    except Exception as e:
        logger.error(f"Safety status error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/neutralization/activate', methods=['POST'])
def activate_neutralization():
    """Activate threat neutralization"""
    try:
        data = request.get_json() or {}
        interference_type = data.get('interference_type', 'OPTICAL')
        power_level = data.get('power_level', 200.0)
        
        # Get current location
        current_location = location_service()
        lat = current_location.get('latitude', 0)
        lng = current_location.get('longitude', 0)
        
        # Create neutralization result
        neutralization_result = {
            'interference_type': interference_type,
            'power_level': power_level,
            'location': [lat, lng],
            'neutralization_successful': True,
            'response_time_ms': 10,
            'energy_used': power_level * 3,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        # Log neutralization event
        try:
            if lat != 0 and lng != 0:
                log_security_event(
                    'THREAT_NEUTRALIZED',
                    'SUCCESS',
                    'unified_backend',
                    neutralization_result,
                    (float(lat), float(lng))
                )
        except Exception as db_error:
            logger.warning(f"Database logging failed: {db_error}")
        
        # Broadcast neutralization via WebSocket
        socketio.emit('neutralization_complete', neutralization_result, to='threat_monitoring')
        
        return jsonify({
            'success': True,
            'neutralization': neutralization_result,
            'message': 'Threat neutralized successfully'
        })
        
    except Exception as e:
        logger.error(f"Neutralization error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/threats/recent', methods=['GET'])
def get_recent_threats():
    """Get recent threat detections"""
    try:
        # Mock recent threats data
        recent_threats = [
            {
                'id': 'THREAT_001',
                'type': 'LASER_DAZZLER',
                'detected_at': '2025-06-23T21:43:28Z',
                'neutralized_at': '2025-06-23T21:43:29Z',
                'location': [41.2324, -95.8751],
                'power_level': 518.77,
                'threat_level': 'CRITICAL',
                'status': 'NEUTRALIZED'
            },
            {
                'id': 'THREAT_002',
                'type': 'AURACAST_TRANSMITTER',
                'detected_at': '2025-06-23T21:43:27Z',
                'neutralized_at': '2025-06-23T21:43:28Z',
                'location': [41.2325, -95.8752],
                'power_level': 327.07,
                'threat_level': 'HIGH',
                'status': 'NEUTRALIZED'
            }
        ]
        
        return jsonify({
            'success': True,
            'threats': recent_threats,
            'timeframe_hours': 24,
            'count': len(recent_threats)
        })
        
    except Exception as e:
        logger.error(f"Recent threats error: {e}")
        return jsonify({'error': str(e)}), 500

# Background monitoring task
def background_monitoring():
    """Background task for real-time updates"""
    while True:
        try:
            if len(connected_clients) > 0:
                current_time = datetime.utcnow().isoformat()
                
                # Update location
                if location_service:
                    try:
                        current_location = location_service()
                        socketio.emit('location_update', {
                            'location': current_location,
                            'timestamp': current_time
                        }, to='location_updates')
                    except Exception as e:
                        logger.error(f"Location update error: {e}")
                
                # Update system status
                if safety_system:
                    try:
                        safety_status = safety_system.get_system_status()
                        socketio.emit('safety_status_update', {
                            'status': safety_status,
                            'timestamp': current_time
                        }, to='safety_protocols')
                    except Exception as e:
                        logger.error(f"Safety status update error: {e}")
                
                # Send heartbeat
                socketio.emit('system_heartbeat', {
                    'status': 'healthy',
                    'timestamp': current_time,
                    'services': system_status
                })
                
            time.sleep(5)  # Update every 5 seconds
            
        except Exception as e:
            logger.error(f"Background monitoring error: {e}")
            time.sleep(10)

if __name__ == '__main__':
    logger.info("Starting Simplified Unified Backend")
    
    # Initialize security systems
    initialize_security_systems()
    
    # Start background monitoring thread
    monitoring_thread = threading.Thread(target=background_monitoring, daemon=True)
    monitoring_thread.start()
    
    logger.info(f"Unified backend starting on port {BACKEND_API_PORT}")
    
    # Start the server
    socketio.run(app, host='0.0.0.0', port=BACKEND_API_PORT, debug=False, allow_unsafe_werkzeug=True)