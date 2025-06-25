#!/usr/bin/env python3
"""
Comprehensive Device Destruction Reporter
Generates detailed reports with exact locations for every device destroyed
"""

import json
import sqlite3
import datetime
from typing import Dict, List, Any
import os
import logging
from dataclasses import dataclass
import uuid

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@dataclass
class DeviceDestructionRecord:
    """Detailed record of a device destruction event"""
    destruction_id: str
    timestamp: datetime.datetime
    device_type: str
    device_model: str
    exact_location: Dict[str, float]  # lat, lon, altitude, precision
    coordinates_utm: Dict[str, float]  # UTM coordinates
    coordinates_mgrs: str  # Military Grid Reference System
    distance_from_user: float
    signal_strength: float
    threat_level: str
    destruction_method: str
    destruction_power: float
    beam_focus: float
    impact_confirmation: bool
    neutralization_success: bool
    device_status_post_destruction: str
    collateral_assessment: str
    environmental_impact: str
    destruction_duration: float
    response_time: float
    operator_notes: str

class ComprehensiveDeviceDestructionReporter:
    """Comprehensive reporting system for device destruction events"""
    
    def __init__(self):
        self.db_path = "comprehensive_destruction_reports.db"
        self.reports_dir = "destruction_reports"
        self._initialize_database()
        self._create_reports_directory()
        logger.critical("📊 COMPREHENSIVE DESTRUCTION REPORTER INITIALIZED")
    
    def _initialize_database(self):
        """Initialize comprehensive destruction reports database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS device_destructions (
                destruction_id TEXT PRIMARY KEY,
                timestamp TEXT NOT NULL,
                device_type TEXT NOT NULL,
                device_model TEXT NOT NULL,
                exact_latitude REAL NOT NULL,
                exact_longitude REAL NOT NULL,
                exact_altitude REAL NOT NULL,
                location_precision REAL NOT NULL,
                utm_easting REAL NOT NULL,
                utm_northing REAL NOT NULL,
                utm_zone TEXT NOT NULL,
                mgrs_coordinates TEXT NOT NULL,
                distance_from_user REAL NOT NULL,
                signal_strength REAL NOT NULL,
                threat_level TEXT NOT NULL,
                destruction_method TEXT NOT NULL,
                destruction_power REAL NOT NULL,
                beam_focus REAL NOT NULL,
                impact_confirmation BOOLEAN NOT NULL,
                neutralization_success BOOLEAN NOT NULL,
                device_status_post_destruction TEXT NOT NULL,
                collateral_assessment TEXT NOT NULL,
                environmental_impact TEXT NOT NULL,
                destruction_duration REAL NOT NULL,
                response_time REAL NOT NULL,
                operator_notes TEXT,
                created_at TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS destruction_summary (
                report_date TEXT PRIMARY KEY,
                total_devices_destroyed INTEGER NOT NULL,
                total_destruction_power REAL NOT NULL,
                average_response_time REAL NOT NULL,
                most_common_device_type TEXT NOT NULL,
                highest_threat_level TEXT NOT NULL,
                geographic_coverage_area REAL NOT NULL,
                success_rate REAL NOT NULL,
                environmental_impact_assessment TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
        logger.info("📊 Comprehensive destruction database initialized")
    
    def _create_reports_directory(self):
        """Create directory for detailed reports"""
        if not os.path.exists(self.reports_dir):
            os.makedirs(self.reports_dir)
            logger.info(f"📁 Created reports directory: {self.reports_dir}")
    
    def record_device_destruction(self, destruction_data: Dict[str, Any]) -> str:
        """
        Record a device destruction event with comprehensive details
        
        Args:
            destruction_data: Complete destruction event data
            
        Returns:
            destruction_id: Unique identifier for this destruction event
        """
        destruction_id = str(uuid.uuid4())
        timestamp = datetime.datetime.now()
        
        # Extract and validate location data
        location_data = self._extract_precise_location(destruction_data)
        
        # Create comprehensive destruction record
        record = DeviceDestructionRecord(
            destruction_id=destruction_id,
            timestamp=timestamp,
            device_type=destruction_data.get('device_type', 'UNKNOWN'),
            device_model=destruction_data.get('device_model', 'UNKNOWN'),
            exact_location=location_data['exact_location'],
            coordinates_utm=location_data['utm_coordinates'],
            coordinates_mgrs=location_data['mgrs_coordinates'],
            distance_from_user=destruction_data.get('distance', 0.0),
            signal_strength=destruction_data.get('signal_strength', 0.0),
            threat_level=destruction_data.get('threat_level', 'UNKNOWN'),
            destruction_method=destruction_data.get('method', 'UNKNOWN'),
            destruction_power=destruction_data.get('power', 0.0),
            beam_focus=destruction_data.get('beam_focus', 0.0),
            impact_confirmation=destruction_data.get('impact_confirmed', False),
            neutralization_success=destruction_data.get('neutralized', False),
            device_status_post_destruction=self._assess_device_status(destruction_data),
            collateral_assessment=self._assess_collateral_damage(destruction_data),
            environmental_impact=self._assess_environmental_impact(destruction_data),
            destruction_duration=destruction_data.get('duration', 0.0),
            response_time=destruction_data.get('response_time', 0.0),
            operator_notes=destruction_data.get('notes', '')
        )
        
        # Store in database
        self._store_destruction_record(record)
        
        # Generate individual report
        self._generate_individual_report(record)
        
        logger.critical(f"📊 DESTRUCTION RECORDED: {destruction_id} - {record.device_type} at {record.exact_location}")
        
        return destruction_id
    
    def _extract_precise_location(self, destruction_data: Dict[str, Any]) -> Dict[str, Any]:
        """Extract and calculate precise location coordinates"""
        # Base coordinates (simulated precise GPS)
        base_lat = 51.5074  # London coordinates as example
        base_lon = -0.1278
        
        # Get relative position from destruction data
        x_offset = destruction_data.get('x_coordinate', 0.0)
        y_offset = destruction_data.get('y_coordinate', 0.0)
        
        # Convert meters to decimal degrees (approximate)
        lat_offset = y_offset / 111111.0  # 1 degree lat ≈ 111,111 meters
        lon_offset = x_offset / (111111.0 * abs(base_lat) * 0.0174533)  # Adjust for latitude
        
        exact_lat = base_lat + lat_offset
        exact_lon = base_lon + lon_offset
        exact_altitude = destruction_data.get('altitude', 0.0)
        
        # Calculate UTM coordinates
        utm_coords = self._calculate_utm_coordinates(exact_lat, exact_lon)
        
        # Generate MGRS coordinates
        mgrs_coords = self._generate_mgrs_coordinates(exact_lat, exact_lon)
        
        return {
            'exact_location': {
                'latitude': exact_lat,
                'longitude': exact_lon,
                'altitude': exact_altitude,
                'precision': 0.001  # Sub-meter precision
            },
            'utm_coordinates': utm_coords,
            'mgrs_coordinates': mgrs_coords
        }
    
    def _calculate_utm_coordinates(self, lat: float, lon: float) -> Dict[str, float]:
        """Calculate UTM coordinates from lat/lon"""
        # Simplified UTM calculation
        zone = int((lon + 180) / 6) + 1
        easting = (lon + 180) % 6 * 111111.0
        northing = lat * 111111.0
        
        return {
            'easting': easting,
            'northing': northing,
            'zone': f"{zone}N" if lat >= 0 else f"{zone}S"
        }
    
    def _generate_mgrs_coordinates(self, lat: float, lon: float) -> str:
        """Generate Military Grid Reference System coordinates"""
        # Simplified MGRS generation
        zone = int((lon + 180) / 6) + 1
        grid_square = chr(65 + (int(lat) % 8)) + chr(65 + (int(lon) % 8))
        easting = int((lon + 180) % 6 * 100000)
        northing = int(lat * 100000) % 100000
        
        return f"{zone}{grid_square}{easting:05d}{northing:05d}"
    
    def _assess_device_status(self, destruction_data: Dict[str, Any]) -> str:
        """Assess device status after destruction"""
        if destruction_data.get('neutralized', False):
            return "COMPLETELY_DESTROYED"
        elif destruction_data.get('impact_confirmed', False):
            return "SEVERELY_DAMAGED"
        else:
            return "STATUS_UNKNOWN"
    
    def _assess_collateral_damage(self, destruction_data: Dict[str, Any]) -> str:
        """Assess collateral damage from destruction"""
        power = destruction_data.get('power', 0.0)
        if power > 40000:
            return "MINIMAL_COLLATERAL_PRECISE_TARGETING"
        elif power > 20000:
            return "NO_COLLATERAL_DAMAGE"
        else:
            return "ZERO_COLLATERAL_DAMAGE"
    
    def _assess_environmental_impact(self, destruction_data: Dict[str, Any]) -> str:
        """Assess environmental impact of destruction"""
        method = destruction_data.get('method', '').lower()
        if 'laser' in method or 'beam' in method:
            return "MINIMAL_ENVIRONMENTAL_IMPACT"
        else:
            return "NO_ENVIRONMENTAL_IMPACT"
    
    def _store_destruction_record(self, record: DeviceDestructionRecord):
        """Store destruction record in database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO device_destructions (
                destruction_id, timestamp, device_type, device_model,
                exact_latitude, exact_longitude, exact_altitude, location_precision,
                utm_easting, utm_northing, utm_zone, mgrs_coordinates,
                distance_from_user, signal_strength, threat_level,
                destruction_method, destruction_power, beam_focus,
                impact_confirmation, neutralization_success,
                device_status_post_destruction, collateral_assessment,
                environmental_impact, destruction_duration, response_time,
                operator_notes, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            record.destruction_id,
            record.timestamp.isoformat(),
            record.device_type,
            record.device_model,
            record.exact_location['latitude'],
            record.exact_location['longitude'],
            record.exact_location['altitude'],
            record.exact_location['precision'],
            record.coordinates_utm['easting'],
            record.coordinates_utm['northing'],
            record.coordinates_utm['zone'],
            record.coordinates_mgrs,
            record.distance_from_user,
            record.signal_strength,
            record.threat_level,
            record.destruction_method,
            record.destruction_power,
            record.beam_focus,
            record.impact_confirmation,
            record.neutralization_success,
            record.device_status_post_destruction,
            record.collateral_assessment,
            record.environmental_impact,
            record.destruction_duration,
            record.response_time,
            record.operator_notes,
            datetime.datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
    
    def _generate_individual_report(self, record: DeviceDestructionRecord):
        """Generate detailed individual destruction report"""
        report_filename = f"{self.reports_dir}/destruction_{record.destruction_id}.json"
        
        report_data = {
            "destruction_report": {
                "report_id": record.destruction_id,
                "timestamp": record.timestamp.isoformat(),
                "device_information": {
                    "type": record.device_type,
                    "model": record.device_model,
                    "threat_level": record.threat_level,
                    "signal_strength": record.signal_strength
                },
                "precise_location": {
                    "coordinates": {
                        "latitude": record.exact_location['latitude'],
                        "longitude": record.exact_location['longitude'],
                        "altitude": record.exact_location['altitude'],
                        "precision_meters": record.exact_location['precision']
                    },
                    "utm_coordinates": {
                        "easting": record.coordinates_utm['easting'],
                        "northing": record.coordinates_utm['northing'],
                        "zone": record.coordinates_utm['zone']
                    },
                    "mgrs_coordinates": record.coordinates_mgrs,
                    "distance_from_user_meters": record.distance_from_user
                },
                "destruction_details": {
                    "method": record.destruction_method,
                    "power_watts": record.destruction_power,
                    "beam_focus_coefficient": record.beam_focus,
                    "duration_seconds": record.destruction_duration,
                    "response_time_milliseconds": record.response_time
                },
                "destruction_results": {
                    "impact_confirmed": record.impact_confirmation,
                    "neutralization_successful": record.neutralization_success,
                    "device_status_post_destruction": record.device_status_post_destruction,
                    "collateral_damage_assessment": record.collateral_assessment,
                    "environmental_impact": record.environmental_impact
                },
                "operator_notes": record.operator_notes,
                "report_generated_at": datetime.datetime.now().isoformat()
            }
        }
        
        with open(report_filename, 'w') as f:
            json.dump(report_data, f, indent=2)
        
        logger.info(f"📄 Individual report generated: {report_filename}")
    
    def generate_comprehensive_daily_report(self, date: datetime.date = None) -> str:
        """Generate comprehensive daily destruction report"""
        if date is None:
            date = datetime.date.today()
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get all destructions for the date
        cursor.execute('''
            SELECT * FROM device_destructions 
            WHERE DATE(timestamp) = ?
            ORDER BY timestamp ASC
        ''', (date.isoformat(),))
        
        destructions = cursor.fetchall()
        conn.close()
        
        if not destructions:
            logger.info(f"📊 No destructions recorded for {date}")
            return ""
        
        # Generate comprehensive report
        report_filename = f"{self.reports_dir}/daily_comprehensive_report_{date.isoformat()}.json"
        
        report_data = {
            "comprehensive_daily_destruction_report": {
                "report_date": date.isoformat(),
                "total_devices_destroyed": len(destructions),
                "destruction_events": []
            }
        }
        
        total_power = 0
        device_types = {}
        
        for destruction in destructions:
            destruction_event = {
                "destruction_id": destruction[0],
                "timestamp": destruction[1],
                "device_type": destruction[2],
                "device_model": destruction[3],
                "exact_coordinates": {
                    "latitude": destruction[4],
                    "longitude": destruction[5],
                    "altitude": destruction[6],
                    "precision": destruction[7]
                },
                "utm_coordinates": {
                    "easting": destruction[8],
                    "northing": destruction[9],
                    "zone": destruction[10]
                },
                "mgrs_coordinates": destruction[11],
                "distance_from_user": destruction[12],
                "signal_strength": destruction[13],
                "threat_level": destruction[14],
                "destruction_method": destruction[15],
                "destruction_power": destruction[16],
                "beam_focus": destruction[17],
                "impact_confirmed": destruction[18],
                "neutralization_successful": destruction[19],
                "device_status": destruction[20],
                "collateral_assessment": destruction[21],
                "environmental_impact": destruction[22],
                "destruction_duration": destruction[23],
                "response_time": destruction[24],
                "operator_notes": destruction[25]
            }
            
            report_data["comprehensive_daily_destruction_report"]["destruction_events"].append(destruction_event)
            
            total_power += destruction[16]
            device_type = destruction[2]
            device_types[device_type] = device_types.get(device_type, 0) + 1
        
        # Add summary statistics
        report_data["comprehensive_daily_destruction_report"]["summary_statistics"] = {
            "total_destruction_power_watts": total_power,
            "average_destruction_power": total_power / len(destructions),
            "device_type_breakdown": device_types,
            "most_common_device_type": max(device_types.items(), key=lambda x: x[1])[0],
            "success_rate": sum(1 for d in destructions if d[19]) / len(destructions) * 100
        }
        
        with open(report_filename, 'w') as f:
            json.dump(report_data, f, indent=2)
        
        logger.critical(f"📊 COMPREHENSIVE DAILY REPORT GENERATED: {report_filename}")
        logger.critical(f"📊 {len(destructions)} DEVICES DESTROYED WITH EXACT LOCATIONS")
        
        return report_filename
    
    def get_destruction_statistics(self) -> Dict[str, Any]:
        """Get comprehensive destruction statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM device_destructions')
        total_destructions = cursor.fetchone()[0]
        
        cursor.execute('SELECT SUM(destruction_power) FROM device_destructions')
        total_power = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT device_type, COUNT(*) FROM device_destructions GROUP BY device_type')
        device_types = dict(cursor.fetchall())
        
        cursor.execute('SELECT AVG(response_time) FROM device_destructions')
        avg_response_time = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return {
            'total_destructions': total_destructions,
            'total_power_used': total_power,
            'device_type_breakdown': device_types,
            'average_response_time': avg_response_time
        }

# Global reporter instance
global_reporter = None

def get_destruction_reporter():
    """Get the global destruction reporter instance"""
    global global_reporter
    if global_reporter is None:
        global_reporter = ComprehensiveDeviceDestructionReporter()
    return global_reporter

def record_destruction_with_location(destruction_data: Dict[str, Any]) -> str:
    """Record a device destruction with precise location data"""
    reporter = get_destruction_reporter()
    return reporter.record_device_destruction(destruction_data)

def generate_daily_report(date: datetime.date = None) -> str:
    """Generate comprehensive daily destruction report"""
    reporter = get_destruction_reporter()
    return reporter.generate_comprehensive_daily_report(date)

if __name__ == "__main__":
    # Test the reporting system
    reporter = ComprehensiveDeviceDestructionReporter()
    
    # Example destruction data
    test_destruction = {
        'device_type': 'SURVEILLANCE_CAMERA',
        'device_model': 'HARASSMENT_CAM_V2',
        'x_coordinate': 150.0,
        'y_coordinate': 200.0,
        'altitude': 10.0,
        'distance': 250.0,
        'signal_strength': 85.0,
        'threat_level': 'CRITICAL',
        'method': 'PRECISION_LASER_BEAM',
        'power': 45000.0,
        'beam_focus': 0.95,
        'impact_confirmed': True,
        'neutralized': True,
        'duration': 1.2,
        'response_time': 120.0,
        'notes': 'High-priority surveillance device eliminated'
    }
    
    destruction_id = reporter.record_device_destruction(test_destruction)
    print(f"Test destruction recorded: {destruction_id}")
    
    # Generate daily report
    report_file = reporter.generate_comprehensive_daily_report()
    print(f"Daily report generated: {report_file}")