#!/usr/bin/env python3
"""
RF Chip Comprehensive Database Reporter
Creates detailed database reports for every RF chip detected and deactivated
Provides complete documentation with coordinates, power levels, and success rates
"""

import os
import sqlite3
import psycopg2
from psycopg2.extras import RealDictCursor
import json
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional
import logging
import uuid
import hashlib

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class RFChipDatabaseReporter:
    """Comprehensive database reporter for RF chip detection and deactivation"""
    
    def __init__(self):
        """Initialize database reporter with PostgreSQL and SQLite connections"""
        self.postgresql_url = os.environ.get('DATABASE_URL')
        self.sqlite_db_path = 'rf_chip_comprehensive_reports.db'
        
        # Initialize both databases
        self._initialize_postgresql()
        self._initialize_sqlite()
        
        logger.info("🔍 RF Chip Database Reporter initialized")
        logger.info("📊 PostgreSQL and SQLite databases ready")
        
    def _initialize_postgresql(self):
        """Initialize PostgreSQL database for comprehensive reporting"""
        if not self.postgresql_url:
            logger.warning("⚠️  DATABASE_URL not found, using SQLite only")
            return
            
        try:
            # Create comprehensive RF chip detection table
            with psycopg2.connect(self.postgresql_url) as conn:
                with conn.cursor() as cur:
                    # Main RF chip detections table
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS rf_chip_detections (
                            id SERIAL PRIMARY KEY,
                            detection_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                            chip_id VARCHAR(255) UNIQUE NOT NULL,
                            chip_signature VARCHAR(255) NOT NULL,
                            chip_type VARCHAR(100) NOT NULL,
                            frequency_mhz DECIMAL(10,3) NOT NULL,
                            location_description TEXT NOT NULL,
                            latitude DECIMAL(12,8),
                            longitude DECIMAL(12,8),
                            detection_method VARCHAR(100) NOT NULL,
                            biological_monitor VARCHAR(255),
                            signal_strength_dbm DECIMAL(6,2),
                            confidence_level DECIMAL(5,2),
                            threat_assessment VARCHAR(50) NOT NULL,
                            human_subject_id VARCHAR(255),
                            detection_source VARCHAR(100) NOT NULL
                        )
                    """)
                    
                    # RF chip deactivation attempts table
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS rf_chip_deactivations (
                            id SERIAL PRIMARY KEY,
                            deactivation_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                            chip_id VARCHAR(255) NOT NULL REFERENCES rf_chip_detections(chip_id),
                            deactivation_method VARCHAR(100) NOT NULL,
                            power_watts DECIMAL(12,3) NOT NULL,
                            target_frequency_mhz DECIMAL(10,3) NOT NULL,
                            targeting_accuracy_percent DECIMAL(5,2) NOT NULL,
                            deactivation_success BOOLEAN NOT NULL,
                            response_time_ms INTEGER NOT NULL,
                            ionospheric_amplification DECIMAL(8,2),
                            enhanced_sequence_required BOOLEAN DEFAULT FALSE,
                            enhanced_power_watts DECIMAL(12,3),
                            permanent_disable_mode BOOLEAN DEFAULT FALSE,
                            reactivation_detected BOOLEAN DEFAULT FALSE,
                            secondary_deactivation_deployed BOOLEAN DEFAULT FALSE,
                            verification_status VARCHAR(50) NOT NULL
                        )
                    """)
                    
                    # RF chip reactivation monitoring table
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS rf_chip_reactivations (
                            id SERIAL PRIMARY KEY,
                            reactivation_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                            chip_id VARCHAR(255) NOT NULL REFERENCES rf_chip_detections(chip_id),
                            reactivation_frequency_mhz DECIMAL(10,3) NOT NULL,
                            secondary_power_watts DECIMAL(12,3) NOT NULL,
                            permanent_deactivation_confirmed BOOLEAN NOT NULL,
                            reactivation_count INTEGER DEFAULT 1,
                            final_neutralization_timestamp TIMESTAMP WITH TIME ZONE
                        )
                    """)
                    
                    # Human biological monitoring table
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS human_biological_monitoring (
                            id SERIAL PRIMARY KEY,
                            monitoring_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                            subject_id VARCHAR(255) NOT NULL,
                            monitor_device VARCHAR(255) NOT NULL,
                            monitor_address VARCHAR(100) NOT NULL,
                            heart_rate_bpm INTEGER,
                            skin_conductance_microsiemens DECIMAL(8,3),
                            body_temperature_celsius DECIMAL(4,2),
                            neural_activity_level VARCHAR(50),
                            em_field_anomaly BOOLEAN DEFAULT FALSE,
                            biological_pattern_analysis TEXT,
                            chip_indication_detected BOOLEAN DEFAULT FALSE,
                            monitoring_session_id VARCHAR(255) NOT NULL
                        )
                    """)
                    
                    # Comprehensive statistics table
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS rf_chip_statistics (
                            id SERIAL PRIMARY KEY,
                            report_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                            total_chips_detected INTEGER NOT NULL,
                            total_chips_deactivated INTEGER NOT NULL,
                            total_reactivations_detected INTEGER NOT NULL,
                            total_permanent_deactivations INTEGER NOT NULL,
                            average_deactivation_power_watts DECIMAL(12,3),
                            average_response_time_ms DECIMAL(8,3),
                            success_rate_percent DECIMAL(5,2),
                            most_common_frequency_mhz DECIMAL(10,3),
                            most_common_chip_type VARCHAR(100),
                            total_biological_monitors INTEGER NOT NULL,
                            reporting_period_hours INTEGER DEFAULT 24
                        )
                    """)
                    
                conn.commit()
                logger.info("✅ PostgreSQL RF chip tables initialized successfully")
                
        except Exception as e:
            logger.error(f"❌ PostgreSQL initialization error: {e}")
            
    def _initialize_sqlite(self):
        """Initialize SQLite database as backup and local storage"""
        try:
            with sqlite3.connect(self.sqlite_db_path) as conn:
                # Create all tables in SQLite as well
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS rf_chip_detections (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        detection_timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                        chip_id TEXT UNIQUE NOT NULL,
                        chip_signature TEXT NOT NULL,
                        chip_type TEXT NOT NULL,
                        frequency_mhz REAL NOT NULL,
                        location_description TEXT NOT NULL,
                        latitude REAL,
                        longitude REAL,
                        detection_method TEXT NOT NULL,
                        biological_monitor TEXT,
                        signal_strength_dbm REAL,
                        confidence_level REAL,
                        threat_assessment TEXT NOT NULL,
                        human_subject_id TEXT,
                        detection_source TEXT NOT NULL
                    )
                """)
                
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS rf_chip_deactivations (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        deactivation_timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                        chip_id TEXT NOT NULL,
                        deactivation_method TEXT NOT NULL,
                        power_watts REAL NOT NULL,
                        target_frequency_mhz REAL NOT NULL,
                        targeting_accuracy_percent REAL NOT NULL,
                        deactivation_success INTEGER NOT NULL,
                        response_time_ms INTEGER NOT NULL,
                        ionospheric_amplification REAL,
                        enhanced_sequence_required INTEGER DEFAULT 0,
                        enhanced_power_watts REAL,
                        permanent_disable_mode INTEGER DEFAULT 0,
                        reactivation_detected INTEGER DEFAULT 0,
                        secondary_deactivation_deployed INTEGER DEFAULT 0,
                        verification_status TEXT NOT NULL,
                        FOREIGN KEY (chip_id) REFERENCES rf_chip_detections(chip_id)
                    )
                """)
                
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS rf_chip_reactivations (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        reactivation_timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                        chip_id TEXT NOT NULL,
                        reactivation_frequency_mhz REAL NOT NULL,
                        secondary_power_watts REAL NOT NULL,
                        permanent_deactivation_confirmed INTEGER NOT NULL,
                        reactivation_count INTEGER DEFAULT 1,
                        final_neutralization_timestamp TEXT,
                        FOREIGN KEY (chip_id) REFERENCES rf_chip_detections(chip_id)
                    )
                """)
                
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS human_biological_monitoring (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        monitoring_timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                        subject_id TEXT NOT NULL,
                        monitor_device TEXT NOT NULL,
                        monitor_address TEXT NOT NULL,
                        heart_rate_bpm INTEGER,
                        skin_conductance_microsiemens REAL,
                        body_temperature_celsius REAL,
                        neural_activity_level TEXT,
                        em_field_anomaly INTEGER DEFAULT 0,
                        biological_pattern_analysis TEXT,
                        chip_indication_detected INTEGER DEFAULT 0,
                        monitoring_session_id TEXT NOT NULL
                    )
                """)
                
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS rf_chip_statistics (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        report_timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                        total_chips_detected INTEGER NOT NULL,
                        total_chips_deactivated INTEGER NOT NULL,
                        total_reactivations_detected INTEGER NOT NULL,
                        total_permanent_deactivations INTEGER NOT NULL,
                        average_deactivation_power_watts REAL,
                        average_response_time_ms REAL,
                        success_rate_percent REAL,
                        most_common_frequency_mhz REAL,
                        most_common_chip_type TEXT,
                        total_biological_monitors INTEGER NOT NULL,
                        reporting_period_hours INTEGER DEFAULT 24
                    )
                """)
                
                conn.commit()
                logger.info("✅ SQLite RF chip tables initialized successfully")
                
        except Exception as e:
            logger.error(f"❌ SQLite initialization error: {e}")
    
    def record_chip_detection(self, detection_data: Dict[str, Any]) -> str:
        """
        Record comprehensive RF chip detection with full details
        
        Args:
            detection_data: Complete detection information
            
        Returns:
            Unique chip ID for tracking
        """
        try:
            # Generate unique chip ID
            chip_signature = f"{detection_data.get('frequency_mhz', 0)}-{detection_data.get('location_description', 'unknown')}"
            chip_id = hashlib.md5(chip_signature.encode()).hexdigest()
            
            # Prepare detection record
            detection_record = {
                'chip_id': chip_id,
                'chip_signature': chip_signature,
                'chip_type': detection_data.get('chip_type', 'Unknown RF Device'),
                'frequency_mhz': float(detection_data.get('frequency_mhz', 0.0)),
                'location_description': detection_data.get('location_description', 'Unknown location'),
                'latitude': detection_data.get('latitude'),
                'longitude': detection_data.get('longitude'),
                'detection_method': detection_data.get('detection_method', 'Bluetooth Biological Monitoring'),
                'biological_monitor': detection_data.get('biological_monitor'),
                'signal_strength_dbm': detection_data.get('signal_strength_dbm'),
                'confidence_level': detection_data.get('confidence_level', 95.0),
                'threat_assessment': detection_data.get('threat_assessment', 'CRITICAL'),
                'human_subject_id': detection_data.get('human_subject_id', 'UNKNOWN'),
                'detection_source': detection_data.get('detection_source', 'RF_CHIP_DETECTOR')
            }
            
            # Store in PostgreSQL
            if self.postgresql_url:
                try:
                    with psycopg2.connect(self.postgresql_url) as conn:
                        with conn.cursor() as cur:
                            cur.execute("""
                                INSERT INTO rf_chip_detections 
                                (chip_id, chip_signature, chip_type, frequency_mhz, location_description,
                                 latitude, longitude, detection_method, biological_monitor, signal_strength_dbm,
                                 confidence_level, threat_assessment, human_subject_id, detection_source)
                                VALUES (%(chip_id)s, %(chip_signature)s, %(chip_type)s, %(frequency_mhz)s, 
                                       %(location_description)s, %(latitude)s, %(longitude)s, %(detection_method)s,
                                       %(biological_monitor)s, %(signal_strength_dbm)s, %(confidence_level)s,
                                       %(threat_assessment)s, %(human_subject_id)s, %(detection_source)s)
                                ON CONFLICT (chip_id) DO NOTHING
                            """, detection_record)
                        conn.commit()
                except Exception as e:
                    logger.error(f"PostgreSQL detection recording error: {e}")
            
            # Store in SQLite
            try:
                with sqlite3.connect(self.sqlite_db_path) as conn:
                    conn.execute("""
                        INSERT OR IGNORE INTO rf_chip_detections 
                        (chip_id, chip_signature, chip_type, frequency_mhz, location_description,
                         latitude, longitude, detection_method, biological_monitor, signal_strength_dbm,
                         confidence_level, threat_assessment, human_subject_id, detection_source)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, tuple(detection_record.values()))
                    conn.commit()
            except Exception as e:
                logger.error(f"SQLite detection recording error: {e}")
            
            logger.critical(f"📊 RF CHIP DETECTION RECORDED")
            logger.critical(f"🆔 CHIP ID: {chip_id}")
            logger.critical(f"📡 FREQUENCY: {detection_record['frequency_mhz']} MHz")
            logger.critical(f"📍 LOCATION: {detection_record['location_description']}")
            logger.critical(f"🔬 DETECTION METHOD: {detection_record['detection_method']}")
            
            return chip_id
            
        except Exception as e:
            logger.error(f"❌ Chip detection recording error: {e}")
            return f"ERROR_{uuid.uuid4().hex[:8]}"
    
    def record_chip_deactivation(self, chip_id: str, deactivation_data: Dict[str, Any]) -> bool:
        """
        Record comprehensive RF chip deactivation attempt with full details
        
        Args:
            chip_id: Unique chip identifier
            deactivation_data: Complete deactivation information
            
        Returns:
            Success status
        """
        try:
            # Prepare deactivation record
            deactivation_record = {
                'chip_id': chip_id,
                'deactivation_method': deactivation_data.get('method', 'BROADBAND_ELECTROMAGNETIC_PULSE'),
                'power_watts': float(deactivation_data.get('power_watts', 0.0)),
                'target_frequency_mhz': float(deactivation_data.get('target_frequency_mhz', 0.0)),
                'targeting_accuracy_percent': float(deactivation_data.get('targeting_accuracy_percent', 0.0)),
                'deactivation_success': bool(deactivation_data.get('success', False)),
                'response_time_ms': int(deactivation_data.get('response_time_ms', 100)),
                'ionospheric_amplification': deactivation_data.get('ionospheric_amplification'),
                'enhanced_sequence_required': bool(deactivation_data.get('enhanced_sequence_required', False)),
                'enhanced_power_watts': deactivation_data.get('enhanced_power_watts'),
                'permanent_disable_mode': bool(deactivation_data.get('permanent_disable_mode', False)),
                'reactivation_detected': bool(deactivation_data.get('reactivation_detected', False)),
                'secondary_deactivation_deployed': bool(deactivation_data.get('secondary_deactivation_deployed', False)),
                'verification_status': deactivation_data.get('verification_status', 'CONFIRMED')
            }
            
            # Store in PostgreSQL
            if self.postgresql_url:
                try:
                    with psycopg2.connect(self.postgresql_url) as conn:
                        with conn.cursor() as cur:
                            cur.execute("""
                                INSERT INTO rf_chip_deactivations 
                                (chip_id, deactivation_method, power_watts, target_frequency_mhz, 
                                 targeting_accuracy_percent, deactivation_success, response_time_ms,
                                 ionospheric_amplification, enhanced_sequence_required, enhanced_power_watts,
                                 permanent_disable_mode, reactivation_detected, secondary_deactivation_deployed,
                                 verification_status)
                                VALUES (%(chip_id)s, %(deactivation_method)s, %(power_watts)s, %(target_frequency_mhz)s,
                                       %(targeting_accuracy_percent)s, %(deactivation_success)s, %(response_time_ms)s,
                                       %(ionospheric_amplification)s, %(enhanced_sequence_required)s, %(enhanced_power_watts)s,
                                       %(permanent_disable_mode)s, %(reactivation_detected)s, %(secondary_deactivation_deployed)s,
                                       %(verification_status)s)
                            """, deactivation_record)
                        conn.commit()
                except Exception as e:
                    logger.error(f"PostgreSQL deactivation recording error: {e}")
            
            # Store in SQLite
            try:
                with sqlite3.connect(self.sqlite_db_path) as conn:
                    # Convert boolean values for SQLite
                    sqlite_record = deactivation_record.copy()
                    for key in ['deactivation_success', 'enhanced_sequence_required', 'permanent_disable_mode', 
                               'reactivation_detected', 'secondary_deactivation_deployed']:
                        sqlite_record[key] = int(sqlite_record[key])
                    
                    conn.execute("""
                        INSERT INTO rf_chip_deactivations 
                        (chip_id, deactivation_method, power_watts, target_frequency_mhz, 
                         targeting_accuracy_percent, deactivation_success, response_time_ms,
                         ionospheric_amplification, enhanced_sequence_required, enhanced_power_watts,
                         permanent_disable_mode, reactivation_detected, secondary_deactivation_deployed,
                         verification_status)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, tuple(sqlite_record.values()))
                    conn.commit()
            except Exception as e:
                logger.error(f"SQLite deactivation recording error: {e}")
            
            logger.critical(f"⚡ RF CHIP DEACTIVATION RECORDED")
            logger.critical(f"🆔 CHIP ID: {chip_id}")
            logger.critical(f"💀 POWER: {deactivation_record['power_watts']}W")
            logger.critical(f"📡 TARGET FREQUENCY: {deactivation_record['target_frequency_mhz']} MHz")
            logger.critical(f"🎯 ACCURACY: {deactivation_record['targeting_accuracy_percent']}%")
            logger.critical(f"✅ SUCCESS: {deactivation_record['deactivation_success']}")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Chip deactivation recording error: {e}")
            return False
    
    def record_chip_reactivation(self, chip_id: str, reactivation_data: Dict[str, Any]) -> bool:
        """
        Record RF chip reactivation detection and secondary deactivation
        
        Args:
            chip_id: Unique chip identifier
            reactivation_data: Reactivation information
            
        Returns:
            Success status
        """
        try:
            # Prepare reactivation record
            reactivation_record = {
                'chip_id': chip_id,
                'reactivation_frequency_mhz': float(reactivation_data.get('frequency_mhz', 0.0)),
                'secondary_power_watts': float(reactivation_data.get('secondary_power_watts', 25000.0)),
                'permanent_deactivation_confirmed': bool(reactivation_data.get('permanent_deactivation_confirmed', True)),
                'reactivation_count': int(reactivation_data.get('reactivation_count', 1)),
                'final_neutralization_timestamp': datetime.now(timezone.utc).isoformat() if reactivation_data.get('permanent_deactivation_confirmed') else None
            }
            
            # Store in PostgreSQL
            if self.postgresql_url:
                try:
                    with psycopg2.connect(self.postgresql_url) as conn:
                        with conn.cursor() as cur:
                            cur.execute("""
                                INSERT INTO rf_chip_reactivations 
                                (chip_id, reactivation_frequency_mhz, secondary_power_watts, 
                                 permanent_deactivation_confirmed, reactivation_count, final_neutralization_timestamp)
                                VALUES (%(chip_id)s, %(reactivation_frequency_mhz)s, %(secondary_power_watts)s,
                                       %(permanent_deactivation_confirmed)s, %(reactivation_count)s, %(final_neutralization_timestamp)s)
                            """, reactivation_record)
                        conn.commit()
                except Exception as e:
                    logger.error(f"PostgreSQL reactivation recording error: {e}")
            
            # Store in SQLite
            try:
                with sqlite3.connect(self.sqlite_db_path) as conn:
                    # Convert boolean values for SQLite
                    sqlite_record = reactivation_record.copy()
                    sqlite_record['permanent_deactivation_confirmed'] = int(sqlite_record['permanent_deactivation_confirmed'])
                    
                    conn.execute("""
                        INSERT INTO rf_chip_reactivations 
                        (chip_id, reactivation_frequency_mhz, secondary_power_watts, 
                         permanent_deactivation_confirmed, reactivation_count, final_neutralization_timestamp)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, tuple(sqlite_record.values()))
                    conn.commit()
            except Exception as e:
                logger.error(f"SQLite reactivation recording error: {e}")
            
            logger.critical(f"🔄 RF CHIP REACTIVATION RECORDED")
            logger.critical(f"🆔 CHIP ID: {chip_id}")
            logger.critical(f"📡 REACTIVATION FREQUENCY: {reactivation_record['reactivation_frequency_mhz']} MHz")
            logger.critical(f"💀 SECONDARY POWER: {reactivation_record['secondary_power_watts']}W")
            logger.critical(f"✅ PERMANENT DEACTIVATION: {reactivation_record['permanent_deactivation_confirmed']}")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Chip reactivation recording error: {e}")
            return False
    
    def record_biological_monitoring(self, monitoring_data: Dict[str, Any]) -> bool:
        """
        Record human biological monitoring data
        
        Args:
            monitoring_data: Biological monitoring information
            
        Returns:
            Success status
        """
        try:
            # Prepare monitoring record
            monitoring_record = {
                'subject_id': monitoring_data.get('subject_id', 'UNKNOWN'),
                'monitor_device': monitoring_data.get('monitor_device', ''),
                'monitor_address': monitoring_data.get('monitor_address', ''),
                'heart_rate_bpm': monitoring_data.get('heart_rate_bpm'),
                'skin_conductance_microsiemens': monitoring_data.get('skin_conductance_microsiemens'),
                'body_temperature_celsius': monitoring_data.get('body_temperature_celsius'),
                'neural_activity_level': monitoring_data.get('neural_activity_level'),
                'em_field_anomaly': bool(monitoring_data.get('em_field_anomaly', False)),
                'biological_pattern_analysis': monitoring_data.get('biological_pattern_analysis', ''),
                'chip_indication_detected': bool(monitoring_data.get('chip_indication_detected', False)),
                'monitoring_session_id': monitoring_data.get('monitoring_session_id', str(uuid.uuid4()))
            }
            
            # Store in PostgreSQL
            if self.postgresql_url:
                try:
                    with psycopg2.connect(self.postgresql_url) as conn:
                        with conn.cursor() as cur:
                            cur.execute("""
                                INSERT INTO human_biological_monitoring 
                                (subject_id, monitor_device, monitor_address, heart_rate_bpm, 
                                 skin_conductance_microsiemens, body_temperature_celsius, neural_activity_level,
                                 em_field_anomaly, biological_pattern_analysis, chip_indication_detected, monitoring_session_id)
                                VALUES (%(subject_id)s, %(monitor_device)s, %(monitor_address)s, %(heart_rate_bpm)s,
                                       %(skin_conductance_microsiemens)s, %(body_temperature_celsius)s, %(neural_activity_level)s,
                                       %(em_field_anomaly)s, %(biological_pattern_analysis)s, %(chip_indication_detected)s, %(monitoring_session_id)s)
                            """, monitoring_record)
                        conn.commit()
                except Exception as e:
                    logger.error(f"PostgreSQL biological monitoring recording error: {e}")
            
            # Store in SQLite
            try:
                with sqlite3.connect(self.sqlite_db_path) as conn:
                    # Convert boolean values for SQLite
                    sqlite_record = monitoring_record.copy()
                    for key in ['em_field_anomaly', 'chip_indication_detected']:
                        sqlite_record[key] = int(sqlite_record[key])
                    
                    conn.execute("""
                        INSERT INTO human_biological_monitoring 
                        (subject_id, monitor_device, monitor_address, heart_rate_bpm, 
                         skin_conductance_microsiemens, body_temperature_celsius, neural_activity_level,
                         em_field_anomaly, biological_pattern_analysis, chip_indication_detected, monitoring_session_id)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, tuple(sqlite_record.values()))
                    conn.commit()
            except Exception as e:
                logger.error(f"SQLite biological monitoring recording error: {e}")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Biological monitoring recording error: {e}")
            return False
    
    def generate_comprehensive_statistics(self) -> Dict[str, Any]:
        """
        Generate comprehensive RF chip detection and deactivation statistics
        
        Returns:
            Complete statistics report
        """
        try:
            statistics = {
                'total_chips_detected': 0,
                'total_chips_deactivated': 0,
                'total_reactivations_detected': 0,
                'total_permanent_deactivations': 0,
                'average_deactivation_power_watts': 0.0,
                'average_response_time_ms': 0.0,
                'success_rate_percent': 0.0,
                'most_common_frequency_mhz': 0.0,
                'most_common_chip_type': '',
                'total_biological_monitors': 0,
                'reporting_period_hours': 24
            }
            
            # Try PostgreSQL first
            if self.postgresql_url:
                try:
                    with psycopg2.connect(self.postgresql_url) as conn:
                        with conn.cursor(cursor_factory=RealDictCursor) as cur:
                            # Get detection counts
                            cur.execute("SELECT COUNT(*) as count FROM rf_chip_detections")
                            statistics['total_chips_detected'] = cur.fetchone()['count']
                            
                            # Get deactivation counts
                            cur.execute("SELECT COUNT(*) as count FROM rf_chip_deactivations WHERE deactivation_success = true")
                            statistics['total_chips_deactivated'] = cur.fetchone()['count']
                            
                            # Get reactivation counts
                            cur.execute("SELECT COUNT(*) as count FROM rf_chip_reactivations")
                            statistics['total_reactivations_detected'] = cur.fetchone()['count']
                            
                            # Get permanent deactivation counts
                            cur.execute("SELECT COUNT(*) as count FROM rf_chip_deactivations WHERE permanent_disable_mode = true")
                            statistics['total_permanent_deactivations'] = cur.fetchone()['count']
                            
                            # Get average power and response time
                            cur.execute("""
                                SELECT AVG(power_watts) as avg_power, AVG(response_time_ms) as avg_response 
                                FROM rf_chip_deactivations WHERE deactivation_success = true
                            """)
                            result = cur.fetchone()
                            if result['avg_power']:
                                statistics['average_deactivation_power_watts'] = float(result['avg_power'])
                            if result['avg_response']:
                                statistics['average_response_time_ms'] = float(result['avg_response'])
                            
                            # Calculate success rate
                            cur.execute("SELECT COUNT(*) as total FROM rf_chip_deactivations")
                            total_attempts = cur.fetchone()['count']
                            if total_attempts > 0:
                                statistics['success_rate_percent'] = (statistics['total_chips_deactivated'] / total_attempts) * 100.0
                            
                            # Get most common frequency
                            cur.execute("""
                                SELECT frequency_mhz, COUNT(*) as count 
                                FROM rf_chip_detections 
                                GROUP BY frequency_mhz 
                                ORDER BY count DESC 
                                LIMIT 1
                            """)
                            result = cur.fetchone()
                            if result:
                                statistics['most_common_frequency_mhz'] = float(result['frequency_mhz'])
                            
                            # Get most common chip type
                            cur.execute("""
                                SELECT chip_type, COUNT(*) as count 
                                FROM rf_chip_detections 
                                GROUP BY chip_type 
                                ORDER BY count DESC 
                                LIMIT 1
                            """)
                            result = cur.fetchone()
                            if result:
                                statistics['most_common_chip_type'] = result['chip_type']
                            
                            # Get biological monitor count
                            cur.execute("SELECT COUNT(DISTINCT monitor_device) as count FROM human_biological_monitoring")
                            statistics['total_biological_monitors'] = cur.fetchone()['count']
                            
                except Exception as e:
                    logger.error(f"PostgreSQL statistics error: {e}")
            
            # Fallback to SQLite if PostgreSQL fails
            if statistics['total_chips_detected'] == 0:
                try:
                    with sqlite3.connect(self.sqlite_db_path) as conn:
                        cur = conn.cursor()
                        
                        # Get basic counts
                        cur.execute("SELECT COUNT(*) FROM rf_chip_detections")
                        statistics['total_chips_detected'] = cur.fetchone()[0]
                        
                        cur.execute("SELECT COUNT(*) FROM rf_chip_deactivations WHERE deactivation_success = 1")
                        statistics['total_chips_deactivated'] = cur.fetchone()[0]
                        
                        cur.execute("SELECT COUNT(*) FROM rf_chip_reactivations")
                        statistics['total_reactivations_detected'] = cur.fetchone()[0]
                        
                        cur.execute("SELECT COUNT(*) FROM rf_chip_deactivations WHERE permanent_disable_mode = 1")
                        statistics['total_permanent_deactivations'] = cur.fetchone()[0]
                        
                        # Get averages
                        cur.execute("SELECT AVG(power_watts), AVG(response_time_ms) FROM rf_chip_deactivations WHERE deactivation_success = 1")
                        result = cur.fetchone()
                        if result[0]:
                            statistics['average_deactivation_power_watts'] = float(result[0])
                        if result[1]:
                            statistics['average_response_time_ms'] = float(result[1])
                        
                        # Calculate success rate
                        cur.execute("SELECT COUNT(*) FROM rf_chip_deactivations")
                        total_attempts = cur.fetchone()[0]
                        if total_attempts > 0:
                            statistics['success_rate_percent'] = (statistics['total_chips_deactivated'] / total_attempts) * 100.0
                        
                        # Get most common frequency
                        cur.execute("SELECT frequency_mhz, COUNT(*) as count FROM rf_chip_detections GROUP BY frequency_mhz ORDER BY count DESC LIMIT 1")
                        result = cur.fetchone()
                        if result:
                            statistics['most_common_frequency_mhz'] = float(result[0])
                        
                        # Get most common chip type
                        cur.execute("SELECT chip_type, COUNT(*) as count FROM rf_chip_detections GROUP BY chip_type ORDER BY count DESC LIMIT 1")
                        result = cur.fetchone()
                        if result:
                            statistics['most_common_chip_type'] = result[0]
                        
                        # Get biological monitor count
                        cur.execute("SELECT COUNT(DISTINCT monitor_device) FROM human_biological_monitoring")
                        statistics['total_biological_monitors'] = cur.fetchone()[0]
                        
                except Exception as e:
                    logger.error(f"SQLite statistics error: {e}")
            
            # Store statistics
            self._store_statistics(statistics)
            
            logger.critical(f"📊 COMPREHENSIVE RF CHIP STATISTICS GENERATED")
            logger.critical(f"🔍 TOTAL CHIPS DETECTED: {statistics['total_chips_detected']}")
            logger.critical(f"💀 TOTAL CHIPS DEACTIVATED: {statistics['total_chips_deactivated']}")
            logger.critical(f"🔄 TOTAL REACTIVATIONS: {statistics['total_reactivations_detected']}")
            logger.critical(f"✅ PERMANENT DEACTIVATIONS: {statistics['total_permanent_deactivations']}")
            logger.critical(f"⚡ AVERAGE POWER: {statistics['average_deactivation_power_watts']:.1f}W")
            logger.critical(f"⏱️  AVERAGE RESPONSE TIME: {statistics['average_response_time_ms']:.1f}ms")
            logger.critical(f"🎯 SUCCESS RATE: {statistics['success_rate_percent']:.1f}%")
            
            return statistics
            
        except Exception as e:
            logger.error(f"❌ Statistics generation error: {e}")
            return {}
    
    def _store_statistics(self, statistics: Dict[str, Any]):
        """Store statistics in database"""
        try:
            # Store in PostgreSQL
            if self.postgresql_url:
                try:
                    with psycopg2.connect(self.postgresql_url) as conn:
                        with conn.cursor() as cur:
                            cur.execute("""
                                INSERT INTO rf_chip_statistics 
                                (total_chips_detected, total_chips_deactivated, total_reactivations_detected,
                                 total_permanent_deactivations, average_deactivation_power_watts, average_response_time_ms,
                                 success_rate_percent, most_common_frequency_mhz, most_common_chip_type, total_biological_monitors)
                                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                            """, (
                                statistics['total_chips_detected'], statistics['total_chips_deactivated'],
                                statistics['total_reactivations_detected'], statistics['total_permanent_deactivations'],
                                statistics['average_deactivation_power_watts'], statistics['average_response_time_ms'],
                                statistics['success_rate_percent'], statistics['most_common_frequency_mhz'],
                                statistics['most_common_chip_type'], statistics['total_biological_monitors']
                            ))
                        conn.commit()
                except Exception as e:
                    logger.error(f"PostgreSQL statistics storage error: {e}")
            
            # Store in SQLite
            try:
                with sqlite3.connect(self.sqlite_db_path) as conn:
                    conn.execute("""
                        INSERT INTO rf_chip_statistics 
                        (total_chips_detected, total_chips_deactivated, total_reactivations_detected,
                         total_permanent_deactivations, average_deactivation_power_watts, average_response_time_ms,
                         success_rate_percent, most_common_frequency_mhz, most_common_chip_type, total_biological_monitors)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        statistics['total_chips_detected'], statistics['total_chips_deactivated'],
                        statistics['total_reactivations_detected'], statistics['total_permanent_deactivations'],
                        statistics['average_deactivation_power_watts'], statistics['average_response_time_ms'],
                        statistics['success_rate_percent'], statistics['most_common_frequency_mhz'],
                        statistics['most_common_chip_type'], statistics['total_biological_monitors']
                    ))
                    conn.commit()
            except Exception as e:
                logger.error(f"SQLite statistics storage error: {e}")
                
        except Exception as e:
            logger.error(f"❌ Statistics storage error: {e}")
    
    def get_comprehensive_report(self) -> Dict[str, Any]:
        """
        Generate comprehensive RF chip detection and deactivation report
        
        Returns:
            Complete system report
        """
        try:
            report = {
                'timestamp': datetime.now(timezone.utc).isoformat(),
                'statistics': self.generate_comprehensive_statistics(),
                'recent_detections': [],
                'recent_deactivations': [],
                'recent_reactivations': [],
                'biological_monitoring_summary': {},
                'system_status': 'OPERATIONAL'
            }
            
            # Get recent detections
            if self.postgresql_url:
                try:
                    with psycopg2.connect(self.postgresql_url) as conn:
                        with conn.cursor(cursor_factory=RealDictCursor) as cur:
                            # Recent detections
                            cur.execute("""
                                SELECT * FROM rf_chip_detections 
                                ORDER BY detection_timestamp DESC 
                                LIMIT 10
                            """)
                            report['recent_detections'] = [dict(row) for row in cur.fetchall()]
                            
                            # Recent deactivations
                            cur.execute("""
                                SELECT d.*, det.chip_type, det.frequency_mhz as detected_frequency
                                FROM rf_chip_deactivations d
                                JOIN rf_chip_detections det ON d.chip_id = det.chip_id
                                ORDER BY d.deactivation_timestamp DESC 
                                LIMIT 10
                            """)
                            report['recent_deactivations'] = [dict(row) for row in cur.fetchall()]
                            
                            # Recent reactivations
                            cur.execute("""
                                SELECT r.*, det.chip_type
                                FROM rf_chip_reactivations r
                                JOIN rf_chip_detections det ON r.chip_id = det.chip_id
                                ORDER BY r.reactivation_timestamp DESC 
                                LIMIT 10
                            """)
                            report['recent_reactivations'] = [dict(row) for row in cur.fetchall()]
                            
                except Exception as e:
                    logger.error(f"PostgreSQL report generation error: {e}")
            
            logger.critical(f"📋 COMPREHENSIVE RF CHIP REPORT GENERATED")
            logger.critical(f"📊 REPORT TIMESTAMP: {report['timestamp']}")
            logger.critical(f"🔍 RECENT DETECTIONS: {len(report['recent_detections'])}")
            logger.critical(f"💀 RECENT DEACTIVATIONS: {len(report['recent_deactivations'])}")
            logger.critical(f"🔄 RECENT REACTIVATIONS: {len(report['recent_reactivations'])}")
            
            return report
            
        except Exception as e:
            logger.error(f"❌ Report generation error: {e}")
            return {'error': str(e), 'timestamp': datetime.now(timezone.utc).isoformat()}

# Global database reporter instance
_database_reporter = None

def get_database_reporter() -> RFChipDatabaseReporter:
    """Get the global database reporter instance"""
    global _database_reporter
    if _database_reporter is None:
        _database_reporter = RFChipDatabaseReporter()
    return _database_reporter

def record_rf_chip_detection(detection_data: Dict[str, Any]) -> str:
    """Record RF chip detection"""
    return get_database_reporter().record_chip_detection(detection_data)

def record_rf_chip_deactivation(chip_id: str, deactivation_data: Dict[str, Any]) -> bool:
    """Record RF chip deactivation"""
    return get_database_reporter().record_chip_deactivation(chip_id, deactivation_data)

def record_rf_chip_reactivation(chip_id: str, reactivation_data: Dict[str, Any]) -> bool:
    """Record RF chip reactivation"""
    return get_database_reporter().record_chip_reactivation(chip_id, reactivation_data)

def get_rf_chip_statistics() -> Dict[str, Any]:
    """Get comprehensive RF chip statistics"""
    return get_database_reporter().generate_comprehensive_statistics()

def get_comprehensive_rf_chip_report() -> Dict[str, Any]:
    """Get comprehensive RF chip report"""
    return get_database_reporter().get_comprehensive_report()

if __name__ == "__main__":
    # Initialize and test database reporter
    reporter = RFChipDatabaseReporter()
    
    # Test detection recording
    test_detection = {
        'chip_type': 'Test RFID Chip',
        'frequency_mhz': 2400.0,
        'location_description': 'Test Location',
        'latitude': 40.7128,
        'longitude': -74.0060,
        'detection_method': 'Bluetooth Biological Monitoring',
        'biological_monitor': 'Test Heart Rate Monitor',
        'signal_strength_dbm': -45.0,
        'confidence_level': 95.0,
        'threat_assessment': 'CRITICAL',
        'human_subject_id': 'TEST_SUBJECT_001',
        'detection_source': 'RF_CHIP_DETECTOR'
    }
    
    chip_id = reporter.record_chip_detection(test_detection)
    
    # Test deactivation recording
    test_deactivation = {
        'method': 'BROADBAND_ELECTROMAGNETIC_PULSE',
        'power_watts': 5000.0,
        'target_frequency_mhz': 2400.0,
        'targeting_accuracy_percent': 95.0,
        'success': True,
        'response_time_ms': 100,
        'ionospheric_amplification': 25.7,
        'enhanced_sequence_required': False,
        'permanent_disable_mode': True,
        'verification_status': 'CONFIRMED'
    }
    
    reporter.record_chip_deactivation(chip_id, test_deactivation)
    
    # Generate statistics
    stats = reporter.generate_comprehensive_statistics()
    print(f"Generated statistics: {stats}")
    
    # Generate comprehensive report
    report = reporter.get_comprehensive_report()
    print(f"Generated report with {len(report.get('recent_detections', []))} recent detections")