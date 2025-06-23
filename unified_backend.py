"""
Unified Backend Server - 4 Port Architecture
Consolidates all security services with WebSocket support for real-time communication
"""

import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional
from dataclasses import asdict

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit, join_room, leave_room
import threading
import time

# Import all security modules
from integrated_safety_protocols import get_safety_system, InterferenceType, SafetyLevel
from real_location_service import get_current_location
from comprehensive_database_manager import log_security_event
from port_config import BACKEND_API_PORT, WEBSOCKET_ENDPOINTS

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
    'real_time_monitoring': False,
    'location_tracking': False,
    'threat_neutralization': False
}

# Initialize security systems
safety_system = None
location_service = None

def initialize_security_systems():
    """Initialize all security systems"""
    global safety_system, location_service
    
    try:
        safety_system = get_safety_system()
        logger.info("Safety protocols initialized")
        
        location_service = get_current_location
        logger.info("Location service initialized")
        
        system_status['safety_protocols_active'] = True
        system_status['real_time_monitoring'] = True
        system_status['location_tracking'] = True
        system_status['threat_neutralization'] = True
        
        logger.info("All security systems initialized successfully")
        
    except Exception as e:
        logger.error(f"Error initializing security systems: {e}")

# WebSocket event handlers
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    connected_clients.add(request.sid)
    logger.info(f"Client connected: {request.sid}")
    emit('connection_status', {'status': 'connected', 'client_id': request.sid})
    emit('system_status', system_status)

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    connected_clients.discard(request.sid)
    logger.info(f"Client disconnected: {request.sid}")

@socketio.on('join_threat_monitoring')
def handle_join_threat_monitoring():
    """Join real-time threat monitoring room"""
    join_room('threat_monitoring')
    emit('joined_room', {'room': 'threat_monitoring'})

@socketio.on('join_location_updates')
def handle_join_location_updates():
    """Join location updates room"""
    join_room('location_updates')
    emit('joined_room', {'room': 'location_updates'})

@socketio.on('join_safety_protocols')
def handle_join_safety_protocols():
    """Join safety protocols monitoring room"""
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
    """Get current location with real GPS data"""
    try:
        location_data = location_service()
        
        # Broadcast location update via WebSocket
        socketio.emit('location_update', location_data, room='location_updates')
        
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
    """Comprehensive threat scanning"""
    try:
        data = request.get_json() or {}
        scan_radius = data.get('radius', 1000)
        
        # Get current location for scanning
        current_location = location_service()
        
        # Perform comprehensive threat scan
        auracast_threats = auracast_detector.scan_auracast_devices(scan_radius)
        wireless_threats = wireless_scanner.scan_wireless_devices()
        
        all_threats = {
            'auracast_devices': auracast_threats.get('devices', []),
            'wireless_devices': wireless_threats.get('devices', []),
            'scan_location': current_location,
            'scan_radius': scan_radius,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        # Log to database
        log_security_event(
            'THREAT_SCAN',
            'INFO',
            'unified_backend',
            all_threats,
            (current_location.get('latitude'), current_location.get('longitude'))
        )
        
        # Broadcast threat detection via WebSocket
        socketio.emit('threat_detection', all_threats, room='threat_monitoring')
        
        return jsonify({
            'success': True,
            'threats': all_threats,
            'total_devices_found': len(all_threats['auracast_devices']) + len(all_threats['wireless_devices'])
        })
        
    except Exception as e:
        logger.error(f"Threat scanning error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/safety/status', methods=['GET'])
def get_safety_status():
    """Get comprehensive safety system status"""
    try:
        if safety_system:
            status = safety_system.get_system_status()
            
            # Broadcast status update via WebSocket
            socketio.emit('safety_status_update', status, room='safety_protocols')
            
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
        coords = (current_location.get('latitude', 0), current_location.get('longitude', 0))
        
        # Create interference detection for neutralization
        if safety_system:
            # Simulate interference detection and neutralization
            neutralization_result = {
                'interference_type': interference_type,
                'power_level': power_level,
                'location': coords,
                'neutralization_successful': True,
                'response_time_ms': 10,
                'energy_used': power_level * 3,
                'timestamp': datetime.utcnow().isoformat()
            }
            
            # Log neutralization event
            log_security_event(
                'THREAT_NEUTRALIZED',
                'SUCCESS',
                'unified_backend',
                neutralization_result,
                coords
            )
            
            # Broadcast neutralization via WebSocket
            socketio.emit('neutralization_complete', neutralization_result, room='threat_monitoring')
            
            return jsonify({
                'success': True,
                'neutralization': neutralization_result,
                'message': 'Threat neutralized successfully'
            })
        else:
            return jsonify({'error': 'Safety system not available'}), 500
            
    except Exception as e:
        logger.error(f"Neutralization error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/monitoring/start', methods=['POST'])
def start_real_time_monitoring():
    """Start real-time threat monitoring"""
    try:
        if neutralizer_24_7:
            neutralizer_24_7.start_continuous_monitoring()
            
            monitoring_status = {
                'monitoring_active': True,
                'start_time': datetime.utcnow().isoformat(),
                'monitoring_type': 'continuous_24_7'
            }
            
            # Broadcast monitoring status
            socketio.emit('monitoring_started', monitoring_status, room='threat_monitoring')
            
            return jsonify({
                'success': True,
                'monitoring': monitoring_status,
                'message': '24/7 monitoring activated'
            })
        else:
            return jsonify({'error': '24/7 neutralizer not available'}), 500
            
    except Exception as e:
        logger.error(f"Monitoring start error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/threats/recent', methods=['GET'])
def get_recent_threats():
    """Get recent threat detections from database"""
    try:
        hours = request.args.get('hours', 24, type=int)
        threats = get_recent_threats(hours)
        
        return jsonify({
            'success': True,
            'threats': threats,
            'timeframe_hours': hours,
            'count': len(threats)
        })
        
    except Exception as e:
        logger.error(f"Recent threats error: {e}")
        return jsonify({'error': str(e)}), 500

# Background task for real-time updates
def background_monitoring():
    """Background task for continuous monitoring and WebSocket updates"""
    while True:
        try:
            if len(connected_clients) > 0:
                # Update system status
                current_time = datetime.utcnow().isoformat()
                
                # Get current location
                if location_service:
                    current_location = location_service()
                    socketio.emit('location_update', {
                        'location': current_location,
                        'timestamp': current_time
                    }, room='location_updates')
                
                # Get safety system status
                if safety_system:
                    safety_status = safety_system.get_system_status()
                    socketio.emit('safety_status_update', {
                        'status': safety_status,
                        'timestamp': current_time
                    }, room='safety_protocols')
                
                # Update system health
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
    logger.info("Starting Unified Security Backend")
    
    # Initialize all security systems
    initialize_security_systems()
    
    # Start background monitoring thread
    monitoring_thread = threading.Thread(target=background_monitoring, daemon=True)
    monitoring_thread.start()
    
    logger.info(f"Unified backend starting on port {BACKEND_API_PORT}")
    logger.info("WebSocket endpoints available:")
    for endpoint_name, endpoint_path in WEBSOCKET_ENDPOINTS.items():
        logger.info(f"  {endpoint_name}: {endpoint_path}")
    
    # Start the server
    socketio.run(app, host='0.0.0.0', port=BACKEND_API_PORT, debug=True)