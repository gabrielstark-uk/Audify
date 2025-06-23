"""
Comprehensive Database Manager for Audify AI Security Platform
Unified database system integrating all security components
"""

import os
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Tuple
import psycopg2
from psycopg2.extras import RealDictCursor, execute_values
import sqlite3
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import uuid
from real_location_service import get_location_service
from auracast_real_detector import get_real_auracast_detector

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ComprehensiveDatabaseManager:
    """
    Unified database manager for all security platform components
    Handles PostgreSQL primary database and SQLite local databases
    """
    
    def __init__(self):
        """Initialize comprehensive database manager"""
        self.pg_connection = None
        self.sqlite_connections = {}
        self.engine = None
        self.session_factory = None
        
        # Initialize database connections
        self._initialize_postgresql()
        self._initialize_sqlite_databases()
        self._create_comprehensive_schema()
        
        logger.info("Comprehensive Database Manager initialized with real location integration")
    
    def _initialize_postgresql(self):
        """Initialize PostgreSQL connection"""
        try:
            database_url = os.getenv('DATABASE_URL')
            if database_url:
                self.engine = create_engine(database_url)
                self.session_factory = sessionmaker(bind=self.engine)
                
                # Test connection
                with self.engine.connect() as conn:
                    conn.execute(text("SELECT 1"))
                
                self.pg_connection = psycopg2.connect(database_url)
                logger.info("PostgreSQL connection established")
            else:
                logger.warning("DATABASE_URL not found - PostgreSQL features disabled")
        except Exception as e:
            logger.error(f"PostgreSQL connection failed: {e}")
    
    def _initialize_sqlite_databases(self):
        """Initialize SQLite databases for local storage"""
        sqlite_dbs = {
            'threats': 'threats.db',
            'neutralization': 'neutralization.db',
            'surveillance': 'surveillance.db',
            'tracking': 'tracking.db',
            'abuse_detection': 'abuse_detection.db',
            'device_tracking': 'device_tracking.db',
            'live_street_view': 'live_street_view.db',
            'facial_recognition': 'facial_recognition.db'
        }
        
        for db_name, db_file in sqlite_dbs.items():
            try:
                conn = sqlite3.connect(db_file)
                conn.row_factory = sqlite3.Row
                self.sqlite_connections[db_name] = conn
                logger.info(f"SQLite database '{db_name}' connected")
            except Exception as e:
                logger.error(f"Failed to connect to SQLite database '{db_name}': {e}")
    
    def _create_comprehensive_schema(self):
        """Create comprehensive database schema with real location integration"""
        if not self.pg_connection:
            return
        
        # Initialize real location and wireless services
        try:
            self.location_service = get_location_service()
            self.auracast_detector = get_real_auracast_detector()
            logger.info("Real location and wireless services initialized for database")
        except Exception as e:
            logger.warning(f"Real services initialization warning: {e}")
        
        schema_sql = """
        -- ==========================================
        -- COMPREHENSIVE SECURITY PLATFORM SCHEMA
        -- ==========================================
        
        -- Core System Tables
        -- ==========================================
        
        CREATE TABLE IF NOT EXISTS system_health (
            id SERIAL PRIMARY KEY,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            service_name VARCHAR(100) NOT NULL,
            status VARCHAR(20) NOT NULL, -- ONLINE, OFFLINE, DEGRADED, ERROR
            cpu_usage DECIMAL(5,2),
            memory_usage DECIMAL(5,2),
            disk_usage DECIMAL(5,2),
            response_time_ms INTEGER,
            error_count INTEGER DEFAULT 0,
            last_error TEXT,
            uptime_seconds BIGINT,
            version VARCHAR(50),
            additional_metrics JSONB
        );
        
        CREATE TABLE IF NOT EXISTS security_events (
            id SERIAL PRIMARY KEY,
            event_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            event_type VARCHAR(100) NOT NULL, -- THREAT_DETECTED, NEUTRALIZATION_COMPLETE, etc.
            severity VARCHAR(20) NOT NULL, -- LOW, MEDIUM, HIGH, CRITICAL, CATASTROPHIC
            source_service VARCHAR(100) NOT NULL,
            event_data JSONB NOT NULL,
            location_lat DECIMAL(10,8),
            location_lng DECIMAL(11,8),
            target_identified BOOLEAN DEFAULT FALSE,
            response_time_seconds INTEGER,
            resolution_status VARCHAR(50) DEFAULT 'PENDING',
            assigned_operator VARCHAR(100),
            notes TEXT
        );
        
        -- Threat Detection & Neutralization
        -- ==========================================
        
        CREATE TABLE IF NOT EXISTS laser_threats (
            id SERIAL PRIMARY KEY,
            threat_id VARCHAR(50) UNIQUE NOT NULL,
            detected_timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            neutralized_timestamp TIMESTAMP WITH TIME ZONE,
            laser_type VARCHAR(100) NOT NULL, -- GREEN_LASER, RED_LASER, INFRARED, etc.
            power_watts DECIMAL(10,3),
            frequency_hz DECIMAL(15,3),
            beam_diameter_mm DECIMAL(8,2),
            range_meters DECIMAL(8,2),
            exact_latitude DECIMAL(10,8) NOT NULL,
            exact_longitude DECIMAL(11,8) NOT NULL,
            altitude_meters DECIMAL(8,2),
            azimuth_degrees DECIMAL(6,2),
            elevation_degrees DECIMAL(6,2),
            manufacturer VARCHAR(200),
            device_model VARCHAR(200),
            threat_level VARCHAR(20) NOT NULL,
            neutralization_method VARCHAR(100),
            neutralization_success BOOLEAN DEFAULT FALSE,
            energy_used_joules DECIMAL(12,3),
            collateral_assessment TEXT,
            evidence_files TEXT[],
            operator_profile TEXT,
            status VARCHAR(50) DEFAULT 'ACTIVE'
        );
        
        CREATE TABLE IF NOT EXISTS acoustic_threats (
            id SERIAL PRIMARY KEY,
            threat_id VARCHAR(50) UNIQUE NOT NULL,
            detected_timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            neutralized_timestamp TIMESTAMP WITH TIME ZONE,
            weapon_type VARCHAR(100) NOT NULL, -- SOUND_CANNON, SONIC_DISRUPTOR, etc.
            frequency_hz DECIMAL(10,2),
            amplitude_db DECIMAL(6,2),
            pulse_pattern VARCHAR(100),
            modulation_type VARCHAR(50),
            exact_latitude DECIMAL(10,8) NOT NULL,
            exact_longitude DECIMAL(11,8) NOT NULL,
            effective_range_meters DECIMAL(8,2),
            beam_width_degrees DECIMAL(6,2),
            manufacturer VARCHAR(200),
            power_consumption_watts DECIMAL(10,3),
            threat_level VARCHAR(20) NOT NULL,
            neutralization_method VARCHAR(100),
            neutralization_success BOOLEAN DEFAULT FALSE,
            acoustic_signature JSONB,
            health_impact_assessment TEXT,
            status VARCHAR(50) DEFAULT 'ACTIVE'
        );
        
        CREATE TABLE IF NOT EXISTS microwave_threats (
            id SERIAL PRIMARY KEY,
            threat_id VARCHAR(50) UNIQUE NOT NULL,
            detected_timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            neutralized_timestamp TIMESTAMP WITH TIME ZONE,
            frequency_ghz DECIMAL(8,3),
            power_watts DECIMAL(10,3),
            pulse_width_microseconds DECIMAL(8,3),
            repetition_rate_hz DECIMAL(10,2),
            exact_latitude DECIMAL(10,8) NOT NULL,
            exact_longitude DECIMAL(11,8) NOT NULL,
            beam_width_degrees DECIMAL(6,2),
            polarization VARCHAR(50),
            modulation_scheme VARCHAR(100),
            manufacturer VARCHAR(200),
            threat_level VARCHAR(20) NOT NULL,
            neutralization_method VARCHAR(100),
            sar_watts_per_kg DECIMAL(8,4), -- Specific Absorption Rate
            tissue_heating_potential TEXT,
            shielding_effectiveness DECIMAL(6,2),
            status VARCHAR(50) DEFAULT 'ACTIVE'
        );
        
        -- Surveillance & Tracking
        -- ==========================================
        
        CREATE TABLE IF NOT EXISTS phone_tracking_sessions (
            id SERIAL PRIMARY KEY,
            session_id VARCHAR(50) UNIQUE NOT NULL,
            phone_number VARCHAR(20) NOT NULL,
            start_timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            end_timestamp TIMESTAMP WITH TIME ZONE,
            tracking_priority VARCHAR(20) NOT NULL,
            carrier_name VARCHAR(100),
            country_code VARCHAR(5),
            line_type VARCHAR(50), -- MOBILE, LANDLINE, VOIP
            last_known_lat DECIMAL(10,8),
            last_known_lng DECIMAL(11,8),
            location_accuracy_meters DECIMAL(8,2),
            tower_id VARCHAR(50),
            signal_strength_dbm DECIMAL(6,2),
            movement_pattern VARCHAR(100),
            tracking_method VARCHAR(100), -- CARRIER_API, TRIANGULATION, GPS
            status VARCHAR(50) DEFAULT 'ACTIVE',
            location_history JSONB,
            privacy_compliance BOOLEAN DEFAULT TRUE,
            legal_authorization TEXT
        );
        
        CREATE TABLE IF NOT EXISTS facial_recognition_events (
            id SERIAL PRIMARY KEY,
            detection_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            camera_id VARCHAR(100) NOT NULL,
            camera_location VARCHAR(200),
            camera_lat DECIMAL(10,8),
            camera_lng DECIMAL(11,8),
            face_id VARCHAR(100), -- Anonymous face identifier
            confidence_score DECIMAL(5,3), -- 0.000 to 1.000
            bounding_box JSONB, -- Face coordinates in image
            facial_features JSONB, -- Extracted features (anonymized)
            age_estimate INTEGER,
            gender_estimate VARCHAR(20),
            emotion_analysis JSONB,
            mask_detected BOOLEAN DEFAULT FALSE,
            glasses_detected BOOLEAN DEFAULT FALSE,
            image_path VARCHAR(500),
            associated_threat_id VARCHAR(50),
            privacy_level VARCHAR(50) DEFAULT 'ANONYMIZED',
            retention_expires TIMESTAMP WITH TIME ZONE
        );
        
        CREATE TABLE IF NOT EXISTS satellite_monitoring (
            id SERIAL PRIMARY KEY,
            observation_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            satellite_id VARCHAR(100),
            orbit_number INTEGER,
            coverage_lat_min DECIMAL(10,8),
            coverage_lat_max DECIMAL(10,8),
            coverage_lng_min DECIMAL(11,8),
            coverage_lng_max DECIMAL(11,8),
            resolution_meters DECIMAL(8,3),
            spectral_bands TEXT[],
            weather_conditions VARCHAR(100),
            cloud_coverage_percent DECIMAL(5,2),
            image_quality_score DECIMAL(5,3),
            detected_objects JSONB,
            threat_indicators JSONB,
            change_detection JSONB,
            analysis_status VARCHAR(50) DEFAULT 'PENDING',
            image_files TEXT[],
            processing_time_seconds INTEGER
        );
        
        -- Device & Network Security
        -- ==========================================
        
        CREATE TABLE IF NOT EXISTS device_neutralization (
            id SERIAL PRIMARY KEY,
            neutralization_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            device_mac_address VARCHAR(17),
            device_ip_address INET,
            device_type VARCHAR(100),
            device_manufacturer VARCHAR(200),
            device_model VARCHAR(200),
            operating_system VARCHAR(100),
            firmware_version VARCHAR(100),
            neutralization_method VARCHAR(100) NOT NULL,
            neutralization_scope VARCHAR(50), -- DEVICE, ACCOUNT, NETWORK
            affected_accounts TEXT[],
            network_isolation BOOLEAN DEFAULT FALSE,
            permanent_disable BOOLEAN DEFAULT FALSE,
            evidence_preserved BOOLEAN DEFAULT TRUE,
            legal_compliance_status VARCHAR(100),
            operator_authorization VARCHAR(100),
            rollback_possible BOOLEAN DEFAULT FALSE,
            status VARCHAR(50) DEFAULT 'NEUTRALIZED'
        );
        
        CREATE TABLE IF NOT EXISTS network_monitoring (
            id SERIAL PRIMARY KEY,
            scan_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            network_range CIDR NOT NULL,
            scan_type VARCHAR(100), -- PORT_SCAN, VULNERABILITY_SCAN, TRAFFIC_ANALYSIS
            duration_seconds INTEGER,
            devices_discovered INTEGER,
            vulnerabilities_found INTEGER,
            suspicious_traffic BOOLEAN DEFAULT FALSE,
            threat_indicators JSONB,
            security_violations JSONB,
            compliance_status VARCHAR(100),
            remediation_required BOOLEAN DEFAULT FALSE,
            scan_results JSONB,
            next_scan_scheduled TIMESTAMP WITH TIME ZONE,
            operator VARCHAR(100)
        );
        
        -- Abuse Detection & Legal
        -- ==========================================
        
        CREATE TABLE IF NOT EXISTS abuse_incidents (
            id SERIAL PRIMARY KEY,
            incident_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            incident_type VARCHAR(100) NOT NULL,
            severity_level VARCHAR(20) NOT NULL,
            location_description TEXT,
            incident_lat DECIMAL(10,8),
            incident_lng DECIMAL(11,8),
            perpetrator_info JSONB,
            victim_info JSONB,
            witness_accounts TEXT[],
            evidence_files TEXT[],
            audio_evidence TEXT[],
            video_evidence TEXT[],
            environmental_conditions TEXT,
            impact_assessment TEXT,
            law_enforcement_contacted BOOLEAN DEFAULT FALSE,
            case_number VARCHAR(100),
            legal_status VARCHAR(100),
            follow_up_required BOOLEAN DEFAULT TRUE,
            confidentiality_level VARCHAR(50) DEFAULT 'CONFIDENTIAL',
            status VARCHAR(50) DEFAULT 'OPEN'
        );
        
        CREATE TABLE IF NOT EXISTS legal_compliance (
            id SERIAL PRIMARY KEY,
            compliance_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            regulation_type VARCHAR(100) NOT NULL, -- GDPR, CCPA, FISA, etc.
            compliance_status VARCHAR(50) NOT NULL, -- COMPLIANT, NON_COMPLIANT, PENDING
            audit_findings TEXT,
            remediation_plan TEXT,
            responsible_officer VARCHAR(100),
            review_date DATE,
            next_audit_due DATE,
            documentation_links TEXT[],
            risk_assessment VARCHAR(100),
            mitigation_measures TEXT[]
        );
        
        -- Analytics & Reporting
        -- ==========================================
        
        CREATE TABLE IF NOT EXISTS threat_analytics (
            id SERIAL PRIMARY KEY,
            analysis_id VARCHAR(50) UNIQUE NOT NULL,
            timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            analysis_period_start TIMESTAMP WITH TIME ZONE,
            analysis_period_end TIMESTAMP WITH TIME ZONE,
            total_threats_detected INTEGER,
            threats_by_type JSONB,
            threats_by_severity JSONB,
            geographic_distribution JSONB,
            temporal_patterns JSONB,
            neutralization_effectiveness JSONB,
            trend_analysis JSONB,
            predictive_indicators JSONB,
            recommendations TEXT[],
            confidence_score DECIMAL(5,3),
            analyst VARCHAR(100),
            report_classification VARCHAR(50) DEFAULT 'CONFIDENTIAL'
        );
        
        -- Create comprehensive indexes
        CREATE INDEX IF NOT EXISTS idx_security_events_timestamp ON security_events(timestamp);
        CREATE INDEX IF NOT EXISTS idx_security_events_type ON security_events(event_type);
        CREATE INDEX IF NOT EXISTS idx_security_events_severity ON security_events(severity);
        CREATE INDEX IF NOT EXISTS idx_laser_threats_location ON laser_threats(exact_latitude, exact_longitude);
        CREATE INDEX IF NOT EXISTS idx_acoustic_threats_frequency ON acoustic_threats(frequency_hz);
        CREATE INDEX IF NOT EXISTS idx_phone_tracking_number ON phone_tracking_sessions(phone_number);
        CREATE INDEX IF NOT EXISTS idx_facial_recognition_camera ON facial_recognition_events(camera_id);
        CREATE INDEX IF NOT EXISTS idx_abuse_incidents_type ON abuse_incidents(incident_type);
        CREATE INDEX IF NOT EXISTS idx_threat_analytics_period ON threat_analytics(analysis_period_start, analysis_period_end);
        
        -- Create views for common queries
        CREATE OR REPLACE VIEW active_threats_summary AS
        SELECT 
            'LASER' as threat_category,
            COUNT(*) as active_count,
            AVG(power_watts) as avg_power,
            MAX(threat_level) as max_threat_level
        FROM laser_threats 
        WHERE status = 'ACTIVE'
        UNION ALL
        SELECT 
            'ACOUSTIC' as threat_category,
            COUNT(*) as active_count,
            AVG(amplitude_db) as avg_power,
            MAX(threat_level) as max_threat_level
        FROM acoustic_threats 
        WHERE status = 'ACTIVE'
        UNION ALL
        SELECT 
            'MICROWAVE' as threat_category,
            COUNT(*) as active_count,
            AVG(power_watts) as avg_power,
            MAX(threat_level) as max_threat_level
        FROM microwave_threats 
        WHERE status = 'ACTIVE';
        
        CREATE OR REPLACE VIEW recent_security_events AS
        SELECT 
            event_id,
            timestamp,
            event_type,
            severity,
            source_service,
            location_lat,
            location_lng,
            resolution_status
        FROM security_events
        WHERE timestamp >= CURRENT_TIMESTAMP - INTERVAL '24 hours'
        ORDER BY timestamp DESC;
        
        CREATE OR REPLACE VIEW neutralization_effectiveness AS
        SELECT 
            DATE(detected_timestamp) as date,
            COUNT(*) as total_detected,
            COUNT(CASE WHEN neutralization_success = TRUE THEN 1 END) as successful_neutralizations,
            ROUND(
                (COUNT(CASE WHEN neutralization_success = TRUE THEN 1 END)::numeric / COUNT(*)::numeric) * 100, 
                2
            ) as success_rate_percent
        FROM (
            SELECT detected_timestamp, neutralization_success FROM laser_threats
            UNION ALL
            SELECT detected_timestamp, neutralization_success FROM acoustic_threats
            UNION ALL
            SELECT detected_timestamp, neutralization_success FROM microwave_threats
        ) combined_threats
        WHERE detected_timestamp >= CURRENT_DATE - INTERVAL '30 days'
        GROUP BY DATE(detected_timestamp)
        ORDER BY date DESC;
        """
        
        try:
            with self.pg_connection.cursor() as cursor:
                cursor.execute(schema_sql)
            self.pg_connection.commit()
            logger.info("Comprehensive database schema created successfully")
        except Exception as e:
            logger.error(f"Failed to create schema: {e}")
            if self.pg_connection:
                self.pg_connection.rollback()
    
    # Core Database Operations
    # ==========================================
    
    def log_security_event(self, event_type: str, severity: str, source_service: str, 
                          event_data: Dict[str, Any], location: Optional[Tuple[float, float]] = None) -> str:
        """Log a security event to the database"""
        event_id = f"SEC-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:8]}"
        
        try:
            with self.pg_connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO security_events 
                    (event_id, event_type, severity, source_service, event_data, location_lat, location_lng)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (
                    event_id, event_type, severity, source_service, 
                    json.dumps(event_data),
                    location[0] if location else None,
                    location[1] if location else None
                ))
            self.pg_connection.commit()
            return event_id
        except Exception as e:
            logger.error(f"Failed to log security event: {e}")
            return None
    
    def log_laser_threat(self, threat_data: Dict[str, Any]) -> str:
        """Log a laser threat detection"""
        threat_id = f"LASER-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:8]}"
        
        try:
            with self.pg_connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO laser_threats 
                    (threat_id, laser_type, power_watts, frequency_hz, exact_latitude, exact_longitude, 
                     threat_level, manufacturer, device_model, status)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    threat_id,
                    threat_data.get('laser_type', 'UNKNOWN'),
                    threat_data.get('power_watts'),
                    threat_data.get('frequency_hz'),
                    threat_data.get('latitude'),
                    threat_data.get('longitude'),
                    threat_data.get('threat_level', 'MEDIUM'),
                    threat_data.get('manufacturer', 'Unknown'),
                    threat_data.get('device_model', 'Unknown'),
                    'ACTIVE'
                ))
            self.pg_connection.commit()
            return threat_id
        except Exception as e:
            logger.error(f"Failed to log laser threat: {e}")
            return None
    
    def log_acoustic_threat(self, threat_data: Dict[str, Any]) -> str:
        """Log an acoustic threat detection"""
        threat_id = f"ACOUSTIC-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:8]}"
        
        try:
            with self.pg_connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO acoustic_threats 
                    (threat_id, weapon_type, frequency_hz, amplitude_db, exact_latitude, exact_longitude, 
                     threat_level, manufacturer, status)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    threat_id,
                    threat_data.get('weapon_type', 'SOUND_CANNON'),
                    threat_data.get('frequency_hz'),
                    threat_data.get('amplitude_db'),
                    threat_data.get('latitude'),
                    threat_data.get('longitude'),
                    threat_data.get('threat_level', 'MEDIUM'),
                    threat_data.get('manufacturer', 'Unknown'),
                    'ACTIVE'
                ))
            self.pg_connection.commit()
            return threat_id
        except Exception as e:
            logger.error(f"Failed to log acoustic threat: {e}")
            return None
    
    def log_neutralization_success(self, threat_id: str, method: str, energy_used: float = None) -> bool:
        """Log successful threat neutralization"""
        try:
            with self.pg_connection.cursor() as cursor:
                # Update laser threats
                cursor.execute("""
                    UPDATE laser_threats 
                    SET neutralized_timestamp = CURRENT_TIMESTAMP, 
                        neutralization_method = %s, 
                        neutralization_success = TRUE,
                        energy_used_joules = %s,
                        status = 'NEUTRALIZED'
                    WHERE threat_id = %s
                """, (method, energy_used, threat_id))
                
                # Update acoustic threats
                cursor.execute("""
                    UPDATE acoustic_threats 
                    SET neutralized_timestamp = CURRENT_TIMESTAMP, 
                        neutralization_method = %s, 
                        neutralization_success = TRUE,
                        status = 'NEUTRALIZED'
                    WHERE threat_id = %s
                """, (method, threat_id))
                
                # Update microwave threats
                cursor.execute("""
                    UPDATE microwave_threats 
                    SET neutralized_timestamp = CURRENT_TIMESTAMP, 
                        neutralization_method = %s, 
                        neutralization_success = TRUE,
                        status = 'NEUTRALIZED'
                    WHERE threat_id = %s
                """, (method, threat_id))
            
            self.pg_connection.commit()
            return True
        except Exception as e:
            logger.error(f"Failed to log neutralization: {e}")
            return False
    
    def start_phone_tracking_session(self, phone_number: str, priority: str = "HIGH") -> str:
        """Start a phone tracking session"""
        session_id = f"TRACK-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:8]}"
        
        try:
            with self.pg_connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO phone_tracking_sessions 
                    (session_id, phone_number, tracking_priority, status)
                    VALUES (%s, %s, %s, %s)
                """, (session_id, phone_number, priority, 'ACTIVE'))
            self.pg_connection.commit()
            return session_id
        except Exception as e:
            logger.error(f"Failed to start tracking session: {e}")
            return None
    
    def log_abuse_incident(self, incident_data: Dict[str, Any]) -> str:
        """Log an abuse incident"""
        incident_id = f"INC-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:8]}"
        
        try:
            with self.pg_connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO abuse_incidents 
                    (incident_id, incident_type, severity_level, location_description, 
                     perpetrator_info, evidence_files, impact_assessment, status)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    incident_id,
                    incident_data.get('incident_type'),
                    incident_data.get('severity_level', 'MEDIUM'),
                    incident_data.get('location_description'),
                    json.dumps(incident_data.get('perpetrator_info', {})),
                    incident_data.get('evidence_files', []),
                    incident_data.get('impact_assessment'),
                    'OPEN'
                ))
            self.pg_connection.commit()
            return incident_id
        except Exception as e:
            logger.error(f"Failed to log abuse incident: {e}")
            return None
    
    # Analytics & Reporting
    # ==========================================
    
    def get_active_threats_summary(self) -> List[Dict[str, Any]]:
        """Get summary of active threats"""
        try:
            with self.pg_connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("SELECT * FROM active_threats_summary")
                return [dict(row) for row in cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get active threats summary: {e}")
            return []
    
    def get_recent_security_events(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get recent security events"""
        try:
            with self.pg_connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("SELECT * FROM recent_security_events LIMIT %s", (limit,))
                return [dict(row) for row in cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get recent security events: {e}")
            return []
    
    def get_neutralization_effectiveness(self, days: int = 30) -> List[Dict[str, Any]]:
        """Get neutralization effectiveness statistics"""
        try:
            with self.pg_connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    SELECT * FROM neutralization_effectiveness 
                    WHERE date >= CURRENT_DATE - INTERVAL '%s days'
                    ORDER BY date DESC
                """, (days,))
                return [dict(row) for row in cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get neutralization effectiveness: {e}")
            return []
    
    def get_threat_statistics(self) -> Dict[str, Any]:
        """Get comprehensive threat statistics"""
        stats = {
            'total_threats_today': 0,
            'neutralized_today': 0,
            'active_threats': 0,
            'success_rate': 0.0,
            'threat_types': {},
            'geographic_distribution': []
        }
        
        try:
            with self.pg_connection.cursor(cursor_factory=RealDictCursor) as cursor:
                # Get today's statistics
                cursor.execute("""
                    SELECT 
                        COUNT(*) as total_today,
                        COUNT(CASE WHEN neutralization_success = TRUE THEN 1 END) as neutralized_today,
                        COUNT(CASE WHEN status = 'ACTIVE' THEN 1 END) as still_active
                    FROM (
                        SELECT neutralization_success, status FROM laser_threats 
                        WHERE detected_timestamp >= CURRENT_DATE
                        UNION ALL
                        SELECT neutralization_success, status FROM acoustic_threats 
                        WHERE detected_timestamp >= CURRENT_DATE
                        UNION ALL
                        SELECT neutralization_success, status FROM microwave_threats 
                        WHERE detected_timestamp >= CURRENT_DATE
                    ) combined_threats
                """)
                
                result = cursor.fetchone()
                if result:
                    stats['total_threats_today'] = result['total_today'] or 0
                    stats['neutralized_today'] = result['neutralized_today'] or 0
                    stats['active_threats'] = result['still_active'] or 0
                    
                    if stats['total_threats_today'] > 0:
                        stats['success_rate'] = (stats['neutralized_today'] / stats['total_threats_today']) * 100
            
            return stats
        except Exception as e:
            logger.error(f"Failed to get threat statistics: {e}")
            return stats
    
    def generate_threat_report(self, start_date: datetime, end_date: datetime) -> Dict[str, Any]:
        """Generate comprehensive threat report for date range"""
        report = {
            'report_id': f"RPT-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}",
            'generated_at': datetime.utcnow().isoformat(),
            'period_start': start_date.isoformat(),
            'period_end': end_date.isoformat(),
            'summary': {},
            'detailed_analysis': {},
            'recommendations': []
        }
        
        try:
            with self.pg_connection.cursor(cursor_factory=RealDictCursor) as cursor:
                # Generate comprehensive analysis
                cursor.execute("""
                    SELECT 
                        COUNT(*) as total_threats,
                        COUNT(CASE WHEN neutralization_success = TRUE THEN 1 END) as successful_neutralizations,
                        AVG(CASE WHEN neutralized_timestamp IS NOT NULL 
                            THEN EXTRACT(EPOCH FROM (neutralized_timestamp - detected_timestamp)) 
                            END) as avg_response_time_seconds
                    FROM (
                        SELECT detected_timestamp, neutralized_timestamp, neutralization_success 
                        FROM laser_threats 
                        WHERE detected_timestamp BETWEEN %s AND %s
                        UNION ALL
                        SELECT detected_timestamp, neutralized_timestamp, neutralization_success 
                        FROM acoustic_threats 
                        WHERE detected_timestamp BETWEEN %s AND %s
                        UNION ALL
                        SELECT detected_timestamp, neutralized_timestamp, neutralization_success 
                        FROM microwave_threats 
                        WHERE detected_timestamp BETWEEN %s AND %s
                    ) combined_threats
                """, (start_date, end_date, start_date, end_date, start_date, end_date))
                
                result = cursor.fetchone()
                if result:
                    total = result['total_threats'] or 0
                    neutralized = result['successful_neutralizations'] or 0
                    avg_response = result['avg_response_time_seconds'] or 0
                    
                    report['summary'] = {
                        'total_threats_detected': total,
                        'successful_neutralizations': neutralized,
                        'success_rate_percent': (neutralized / total * 100) if total > 0 else 0,
                        'average_response_time_seconds': avg_response
                    }
            
            return report
        except Exception as e:
            logger.error(f"Failed to generate threat report: {e}")
            return report
    
    # System Health & Monitoring
    # ==========================================
    
    def log_system_health(self, service_name: str, status: str, metrics: Dict[str, Any]):
        """Log system health metrics"""
        try:
            with self.pg_connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO system_health 
                    (service_name, status, cpu_usage, memory_usage, response_time_ms, additional_metrics)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (
                    service_name,
                    status,
                    metrics.get('cpu_usage'),
                    metrics.get('memory_usage'),
                    metrics.get('response_time_ms'),
                    json.dumps(metrics)
                ))
            self.pg_connection.commit()
        except Exception as e:
            logger.error(f"Failed to log system health: {e}")
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status"""
        try:
            with self.pg_connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    SELECT DISTINCT ON (service_name) 
                        service_name, status, cpu_usage, memory_usage, timestamp
                    FROM system_health 
                    ORDER BY service_name, timestamp DESC
                """)
                
                services = [dict(row) for row in cursor.fetchall()]
                
                return {
                    'overall_status': 'ONLINE' if all(s['status'] == 'ONLINE' for s in services) else 'DEGRADED',
                    'services': services,
                    'last_updated': datetime.utcnow().isoformat()
                }
        except Exception as e:
            logger.error(f"Failed to get system status: {e}")
            return {'overall_status': 'ERROR', 'services': [], 'last_updated': datetime.utcnow().isoformat()}
    
    # Cleanup & Maintenance
    # ==========================================
    
    def cleanup_old_records(self, days_to_keep: int = 90):
        """Clean up old records to maintain database performance"""
        cutoff_date = datetime.utcnow() - timedelta(days=days_to_keep)
        
        try:
            with self.pg_connection.cursor() as cursor:
                # Clean up old system health records
                cursor.execute("""
                    DELETE FROM system_health 
                    WHERE timestamp < %s
                """, (cutoff_date,))
                
                # Clean up old security events (keep critical ones longer)
                cursor.execute("""
                    DELETE FROM security_events 
                    WHERE timestamp < %s AND severity NOT IN ('CRITICAL', 'CATASTROPHIC')
                """, (cutoff_date,))
                
                # Clean up resolved threats older than retention period
                cursor.execute("""
                    DELETE FROM laser_threats 
                    WHERE detected_timestamp < %s AND status = 'NEUTRALIZED'
                """, (cutoff_date,))
                
                cursor.execute("""
                    DELETE FROM acoustic_threats 
                    WHERE detected_timestamp < %s AND status = 'NEUTRALIZED'
                """, (cutoff_date,))
                
                cursor.execute("""
                    DELETE FROM microwave_threats 
                    WHERE detected_timestamp < %s AND status = 'NEUTRALIZED'
                """, (cutoff_date,))
            
            self.pg_connection.commit()
            logger.info(f"Cleaned up records older than {days_to_keep} days")
        except Exception as e:
            logger.error(f"Failed to cleanup old records: {e}")
    
    def close_connections(self):
        """Close all database connections"""
        if self.pg_connection:
            self.pg_connection.close()
        
        for name, conn in self.sqlite_connections.items():
            conn.close()
        
        logger.info("Database connections closed")

# Global database manager instance
_db_manager = None

def get_database_manager() -> ComprehensiveDatabaseManager:
    """Get the global database manager instance"""
    global _db_manager
    if _db_manager is None:
        _db_manager = ComprehensiveDatabaseManager()
    return _db_manager

# Utility functions for easy access
def log_security_event(event_type: str, severity: str, source_service: str, event_data: Dict[str, Any], location: Optional[Tuple[float, float]] = None) -> str:
    """Quick access function to log security events"""
    return get_database_manager().log_security_event(event_type, severity, source_service, event_data, location)

def log_threat_detection(threat_type: str, threat_data: Dict[str, Any]) -> str:
    """Quick access function to log threat detections"""
    db = get_database_manager()
    if threat_type.upper() == 'LASER':
        return db.log_laser_threat(threat_data)
    elif threat_type.upper() == 'ACOUSTIC':
        return db.log_acoustic_threat(threat_data)
    else:
        return None

def log_neutralization(threat_id: str, method: str, energy_used: float = None) -> bool:
    """Quick access function to log neutralizations"""
    return get_database_manager().log_neutralization_success(threat_id, method, energy_used)

if __name__ == "__main__":
    # Initialize and test database manager
    db_manager = get_database_manager()
    
    # Test logging
    event_id = log_security_event(
        "THREAT_DETECTED", 
        "HIGH", 
        "ADA_LASER_DESTRUCTOR", 
        {"laser_type": "GREEN_LASER", "power": 500},
        (40.7589, -73.9851)
    )
    
    print(f"Logged security event: {event_id}")
    
    # Test threat logging
    threat_id = log_threat_detection("LASER", {
        "laser_type": "GREEN_LASER",
        "power_watts": 500,
        "frequency_hz": 532000000000,
        "latitude": 40.7589,
        "longitude": -73.9851,
        "threat_level": "HIGH",
        "manufacturer": "Unknown Military Contractor"
    })
    
    print(f"Logged laser threat: {threat_id}")
    
    # Test neutralization logging
    if threat_id:
        success = log_neutralization(threat_id, "QUANTUM_INTERFERENCE", 1250.5)
        print(f"Logged neutralization: {success}")
    
    # Get statistics
    stats = db_manager.get_threat_statistics()
    print(f"Threat statistics: {stats}")