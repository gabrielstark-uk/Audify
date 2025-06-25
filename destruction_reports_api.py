#!/usr/bin/env python3
"""
Destruction Reports API
Provides REST API endpoints for accessing comprehensive destruction reports
"""

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import sqlite3
import json
import os
from datetime import datetime, date
from comprehensive_device_destruction_reporter import get_destruction_reporter
# from daily_destruction_report_generator import manual_daily_report

app = Flask(__name__)
CORS(app)

# Initialize reporter
reporter = get_destruction_reporter()

@app.route('/api/destruction-reports/daily', methods=['GET'])
def get_daily_report():
    """Get daily destruction report"""
    try:
        report_date = request.args.get('date')
        
        if report_date:
            report_date = datetime.strptime(report_date, '%Y-%m-%d').date()
        else:
            report_date = date.today()
        
        report_file = reporter.generate_comprehensive_daily_report(report_date)
        
        if report_file and os.path.exists(report_file):
            with open(report_file, 'r') as f:
                report_data = json.load(f)
            return jsonify(report_data)
        else:
            return jsonify({
                'error': 'No destruction report available for this date',
                'date': report_date.isoformat()
            }), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/destruction-reports/statistics', methods=['GET'])
def get_destruction_statistics():
    """Get comprehensive destruction statistics"""
    try:
        stats = reporter.get_destruction_statistics()
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/destruction-reports/device/<destruction_id>', methods=['GET'])
def get_device_destruction_report(destruction_id):
    """Get individual device destruction report"""
    try:
        report_file = f"destruction_reports/destruction_{destruction_id}.json"
        
        if os.path.exists(report_file):
            with open(report_file, 'r') as f:
                report_data = json.load(f)
            return jsonify(report_data)
        else:
            return jsonify({
                'error': 'Destruction report not found',
                'destruction_id': destruction_id
            }), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/destruction-reports/recent', methods=['GET'])
def get_recent_destructions():
    """Get recent destruction events with exact locations"""
    try:
        limit = request.args.get('limit', 50, type=int)
        
        conn = sqlite3.connect(reporter.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT destruction_id, timestamp, device_type, device_model,
                   exact_latitude, exact_longitude, exact_altitude,
                   utm_easting, utm_northing, utm_zone, mgrs_coordinates,
                   distance_from_user, signal_strength, threat_level,
                   destruction_method, destruction_power, neutralization_success
            FROM device_destructions 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (limit,))
        
        destructions = cursor.fetchall()
        conn.close()
        
        result = []
        for destruction in destructions:
            result.append({
                'destruction_id': destruction[0],
                'timestamp': destruction[1],
                'device_type': destruction[2],
                'device_model': destruction[3],
                'exact_location': {
                    'latitude': destruction[4],
                    'longitude': destruction[5],
                    'altitude': destruction[6]
                },
                'utm_coordinates': {
                    'easting': destruction[7],
                    'northing': destruction[8],
                    'zone': destruction[9]
                },
                'mgrs_coordinates': destruction[10],
                'distance_from_user': destruction[11],
                'signal_strength': destruction[12],
                'threat_level': destruction[13],
                'destruction_method': destruction[14],
                'destruction_power': destruction[15],
                'neutralization_successful': destruction[16]
            })
        
        return jsonify({
            'recent_destructions': result,
            'total_count': len(result)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/destruction-reports/download/daily/<date_str>', methods=['GET'])
def download_daily_report(date_str):
    """Download daily report file"""
    try:
        report_file = f"destruction_reports/daily_comprehensive_report_{date_str}.json"
        
        if os.path.exists(report_file):
            return send_file(report_file, as_attachment=True)
        else:
            return jsonify({
                'error': 'Daily report file not found',
                'date': date_str
            }), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/destruction-reports/generate-daily', methods=['POST'])
def generate_daily_report():
    """Generate new daily report"""
    try:
        report_date = date.today()
        report_file = reporter.generate_comprehensive_daily_report(report_date)
        
        if report_file:
            return jsonify({
                'message': 'Daily report generated successfully',
                'report_file': report_file
            })
        else:
            return jsonify({
                'message': 'No destructions to report for today'
            })
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/destruction-reports/locations', methods=['GET'])
def get_destruction_locations():
    """Get all destruction locations for mapping"""
    try:
        conn = sqlite3.connect(reporter.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT destruction_id, device_type, exact_latitude, exact_longitude,
                   exact_altitude, destruction_power, timestamp, threat_level
            FROM device_destructions 
            ORDER BY timestamp DESC
        ''')
        
        locations = cursor.fetchall()
        conn.close()
        
        result = []
        for location in locations:
            result.append({
                'destruction_id': location[0],
                'device_type': location[1],
                'coordinates': {
                    'lat': location[2],
                    'lng': location[3],
                    'altitude': location[4]
                },
                'destruction_power': location[5],
                'timestamp': location[6],
                'threat_level': location[7]
            })
        
        return jsonify({
            'destruction_locations': result,
            'total_locations': len(result)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Starting Destruction Reports API on port 5003")
    app.run(host='0.0.0.0', port=5003, debug=True)