"""
Database API Service - Comprehensive Database Interface
Provides REST API endpoints for the comprehensive database system
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import logging
from datetime import datetime, timedelta
from comprehensive_database_manager import get_database_manager, log_security_event, log_threat_detection, log_neutralization

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Initialize database manager
db_manager = get_database_manager()

@app.route('/', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'online',
        'service': 'Database API Service',
        'timestamp': datetime.utcnow().isoformat(),
        'database_connected': db_manager.pg_connection is not None
    })

@app.route('/api/database/health', methods=['GET'])
def database_health():
    """Get database health status"""
    return jsonify(db_manager.get_system_status())

@app.route('/api/threats/log', methods=['POST'])
def log_threat():
    """Log a new threat detection"""
    try:
        data = request.get_json()
        threat_type = data.get('type', 'UNKNOWN')
        threat_data = data.get('data', {})
        
        threat_id = log_threat_detection(threat_type, threat_data)
        
        if threat_id:
            # Also log as security event
            log_security_event(
                "THREAT_DETECTED",
                threat_data.get('threat_level', 'MEDIUM'),
                data.get('source_service', 'UNKNOWN'),
                threat_data,
                (threat_data.get('latitude'), threat_data.get('longitude'))
            )
            
            return jsonify({
                'success': True,
                'threat_id': threat_id,
                'message': 'Threat logged successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to log threat'
            }), 500
    
    except Exception as e:
        logger.error(f"Error logging threat: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/neutralization/log', methods=['POST'])
def log_neutralization_endpoint():
    """Log a neutralization event"""
    try:
        data = request.get_json()
        threat_id = data.get('threat_id')
        method = data.get('method')
        energy_used = data.get('energy_used')
        
        success = log_neutralization(threat_id, method, energy_used)
        
        if success:
            # Log as security event
            log_security_event(
                "NEUTRALIZATION_COMPLETE",
                "HIGH",
                data.get('source_service', 'NEUTRALIZATION_SYSTEM'),
                {
                    'threat_id': threat_id,
                    'method': method,
                    'energy_used': energy_used
                }
            )
            
            return jsonify({
                'success': True,
                'message': 'Neutralization logged successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to log neutralization'
            }), 500
    
    except Exception as e:
        logger.error(f"Error logging neutralization: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/security/events', methods=['GET'])
def get_security_events():
    """Get recent security events"""
    try:
        limit = request.args.get('limit', 50, type=int)
        events = db_manager.get_recent_security_events(limit)
        
        return jsonify({
            'success': True,
            'events': events,
            'count': len(events)
        })
    
    except Exception as e:
        logger.error(f"Error getting security events: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/threats/active', methods=['GET'])
def get_active_threats():
    """Get active threats summary"""
    try:
        threats = db_manager.get_active_threats_summary()
        
        return jsonify({
            'success': True,
            'active_threats': threats,
            'total_active': sum(t.get('active_count', 0) for t in threats)
        })
    
    except Exception as e:
        logger.error(f"Error getting active threats: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/analytics/effectiveness', methods=['GET'])
def get_effectiveness():
    """Get neutralization effectiveness statistics"""
    try:
        days = request.args.get('days', 30, type=int)
        effectiveness = db_manager.get_neutralization_effectiveness(days)
        
        return jsonify({
            'success': True,
            'effectiveness': effectiveness,
            'period_days': days
        })
    
    except Exception as e:
        logger.error(f"Error getting effectiveness data: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/analytics/statistics', methods=['GET'])
def get_statistics():
    """Get comprehensive threat statistics"""
    try:
        stats = db_manager.get_threat_statistics()
        
        return jsonify({
            'success': True,
            'statistics': stats
        })
    
    except Exception as e:
        logger.error(f"Error getting statistics: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/phone/tracking/start', methods=['POST'])
def start_tracking():
    """Start phone tracking session"""
    try:
        data = request.get_json()
        phone_number = data.get('phone_number')
        priority = data.get('priority', 'HIGH')
        
        session_id = db_manager.start_phone_tracking_session(phone_number, priority)
        
        if session_id:
            log_security_event(
                "TRACKING_STARTED",
                priority,
                "PHONE_TRACKER",
                {
                    'session_id': session_id,
                    'phone_number': phone_number,
                    'priority': priority
                }
            )
            
            return jsonify({
                'success': True,
                'session_id': session_id,
                'phone_number': phone_number
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to start tracking session'
            }), 500
    
    except Exception as e:
        logger.error(f"Error starting tracking: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/abuse/incident', methods=['POST'])
def log_abuse_incident():
    """Log an abuse incident"""
    try:
        data = request.get_json()
        
        incident_id = db_manager.log_abuse_incident(data)
        
        if incident_id:
            log_security_event(
                "ABUSE_INCIDENT",
                data.get('severity_level', 'MEDIUM'),
                "ABUSE_DETECTION_SYSTEM",
                {
                    'incident_id': incident_id,
                    'incident_type': data.get('incident_type'),
                    'location': data.get('location_description')
                }
            )
            
            return jsonify({
                'success': True,
                'incident_id': incident_id,
                'message': 'Abuse incident logged successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to log abuse incident'
            }), 500
    
    except Exception as e:
        logger.error(f"Error logging abuse incident: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/reports/generate', methods=['POST'])
def generate_report():
    """Generate comprehensive threat report"""
    try:
        data = request.get_json()
        start_date = datetime.fromisoformat(data.get('start_date'))
        end_date = datetime.fromisoformat(data.get('end_date'))
        
        report = db_manager.generate_threat_report(start_date, end_date)
        
        return jsonify({
            'success': True,
            'report': report
        })
    
    except Exception as e:
        logger.error(f"Error generating report: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/system/health/log', methods=['POST'])
def log_system_health():
    """Log system health metrics"""
    try:
        data = request.get_json()
        service_name = data.get('service_name')
        status = data.get('status')
        metrics = data.get('metrics', {})
        
        db_manager.log_system_health(service_name, status, metrics)
        
        return jsonify({
            'success': True,
            'message': 'System health logged successfully'
        })
    
    except Exception as e:
        logger.error(f"Error logging system health: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/maintenance/cleanup', methods=['POST'])
def cleanup_database():
    """Cleanup old database records"""
    try:
        data = request.get_json()
        days_to_keep = data.get('days_to_keep', 90)
        
        db_manager.cleanup_old_records(days_to_keep)
        
        return jsonify({
            'success': True,
            'message': f'Database cleanup completed - kept {days_to_keep} days of records'
        })
    
    except Exception as e:
        logger.error(f"Error during cleanup: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    logger.info("Starting Database API Service on port 5003")
    app.run(host='0.0.0.0', port=5003, debug=False)