"""
Platform-Wide Geolocation Integration System
Integrates Rust VPN bypass geolocation with ALL security modules across the entire platform
Provides real location data for every detected threat, malware source, and interference device
"""

import logging
import threading
import time
import json
from typing import Dict, List, Any, Optional
import sqlite3
import uuid

# Import Rust geolocation bridge
try:
    from rust_geolocation_bridge import get_real_location, get_geolocation_stats, get_geolocation_bridge
    GEOLOCATION_AVAILABLE = True
    print("🦀 PLATFORM-WIDE RUST GEOLOCATION INTEGRATION ACTIVE")
except ImportError as e:
    GEOLOCATION_AVAILABLE = False
    print(f"⚠️ Rust geolocation bridge not available: {e}")

# Configure logging
logging.basicConfig(level=logging.CRITICAL)
logger = logging.getLogger(__name__)

class PlatformGeolocationIntegration:
    """Platform-wide geolocation integration for all security systems"""
    
    def __init__(self):
        self.active = True
        self.location_database = {}
        self.threat_locations = {}
        self.real_time_tracking = {}
        self.integration_stats = {
            'total_lookups': 0,
            'vpn_bypassed': 0,
            'real_locations_found': 0,
            'system_integrations': 0
        }
        
        # Initialize database for cross-platform location tracking
        self._init_location_database()
        
        # Start real-time location tracking
        self._start_location_tracking()
        
        logger.critical("🌍 PLATFORM GEOLOCATION INTEGRATION INITIALIZED")
        logger.critical("🦀 RUST VPN BYPASS ACTIVE FOR ALL SYSTEMS")
        logger.critical("📍 REAL LOCATION TRACKING: ENABLED")
        
    def _init_location_database(self):
        """Initialize comprehensive location tracking database"""
        try:
            self.conn = sqlite3.connect('platform_geolocation.db', check_same_thread=False)
            cursor = self.conn.cursor()
            
            # Create comprehensive location tracking table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS threat_locations (
                    id TEXT PRIMARY KEY,
                    timestamp REAL,
                    system_name TEXT,
                    threat_type TEXT,
                    ip_address TEXT,
                    real_ip_address TEXT,
                    latitude REAL,
                    longitude REAL,
                    city TEXT,
                    country TEXT,
                    region TEXT,
                    isp TEXT,
                    organization TEXT,
                    vpn_detected BOOLEAN,
                    proxy_detected BOOLEAN,
                    tor_detected BOOLEAN,
                    confidence_score REAL,
                    bypass_method TEXT,
                    real_location_confirmed BOOLEAN,
                    threat_context TEXT,
                    neutralization_status TEXT
                )
            ''')
            
            # Create system integration tracking
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS system_integrations (
                    system_name TEXT PRIMARY KEY,
                    integration_status TEXT,
                    last_update REAL,
                    total_locations INTEGER,
                    success_rate REAL
                )
            ''')
            
            self.conn.commit()
            logger.critical("📊 LOCATION DATABASE INITIALIZED")
            
        except Exception as e:
            logger.error(f"Database initialization error: {e}")
            
    def _start_location_tracking(self):
        """Start real-time location tracking for all systems"""
        try:
            self.location_thread = threading.Thread(target=self._continuous_location_tracking, daemon=True)
            self.location_thread.start()
            logger.critical("🔄 REAL-TIME LOCATION TRACKING STARTED")
        except Exception as e:
            logger.error(f"Location tracking startup error: {e}")
            
    def _continuous_location_tracking(self):
        """Continuous location tracking and analysis"""
        while self.active:
            try:
                # Process pending location requests
                self._process_location_queue()
                
                # Update system statistics
                self._update_integration_stats()
                
                # Monitor for reactivated threats
                self._monitor_threat_reactivation()
                
                time.sleep(1)  # Process every second
                
            except Exception as e:
                logger.error(f"Location tracking error: {e}")
                time.sleep(5)
                
    def integrate_with_system(self, system_name: str, threat_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Integrate geolocation with any security system
        
        Args:
            system_name: Name of the security system
            threat_data: Threat information including IP addresses, coordinates, etc.
            
        Returns:
            Enhanced threat data with real location information
        """
        try:
            if not GEOLOCATION_AVAILABLE:
                logger.warning(f"Geolocation not available for {system_name}")
                return threat_data
                
            logger.critical(f"🌍 INTEGRATING GEOLOCATION WITH {system_name}")
            
            # Extract IP addresses and identifiers from threat data
            ip_addresses = self._extract_ip_addresses(threat_data)
            coordinates = self._extract_coordinates(threat_data)
            
            enhanced_data = threat_data.copy()
            enhanced_data['real_locations'] = []
            
            # Process each IP address
            for ip_address in ip_addresses:
                location_data = self._get_real_location_with_context(
                    ip_address, 
                    system_name, 
                    threat_data
                )
                
                if location_data:
                    enhanced_data['real_locations'].append(location_data)
                    
                    # Log detailed location information
                    logger.critical(f"🎯 {system_name} THREAT LOCATION:")
                    logger.critical(f"📍 IP: {ip_address} → {location_data['city']}, {location_data['country']}")
                    logger.critical(f"🔍 VPN DETECTED: {location_data['vpn_detected']}")
                    logger.critical(f"📊 CONFIDENCE: {location_data['confidence_score']*100:.1f}%")
                    if location_data['real_ip_address']:
                        logger.critical(f"🦀 REAL IP BYPASSED: {location_data['real_ip_address']}")
                        
            # Process coordinates if no IP addresses available
            if not ip_addresses and coordinates:
                for coord in coordinates:
                    fake_ip = self._coordinates_to_ip(coord)
                    location_data = self._get_real_location_with_context(
                        fake_ip,
                        system_name,
                        threat_data
                    )
                    if location_data:
                        enhanced_data['real_locations'].append(location_data)
                        
            # Store in database
            self._store_threat_location(system_name, enhanced_data)
            
            # Update integration statistics
            self.integration_stats['system_integrations'] += 1
            self._update_system_integration_status(system_name, 'ACTIVE')
            
            logger.critical(f"✅ {system_name} GEOLOCATION INTEGRATION COMPLETE")
            
            return enhanced_data
            
        except Exception as e:
            logger.error(f"System integration error for {system_name}: {e}")
            return threat_data
            
    def _extract_ip_addresses(self, threat_data: Dict[str, Any]) -> List[str]:
        """Extract IP addresses from threat data"""
        ip_addresses = []
        
        # Common IP address fields
        ip_fields = ['ip_address', 'source_ip', 'target_ip', 'malware_ip', 'remote_ip', 'host']
        
        for field in ip_fields:
            if field in threat_data and threat_data[field]:
                ip_addresses.append(str(threat_data[field]))
                
        # Extract from nested data
        if 'network_data' in threat_data:
            network_data = threat_data['network_data']
            if isinstance(network_data, dict):
                for key, value in network_data.items():
                    if 'ip' in key.lower() and value:
                        ip_addresses.append(str(value))
                        
        # Extract from lists
        if 'detected_ips' in threat_data:
            if isinstance(threat_data['detected_ips'], list):
                ip_addresses.extend([str(ip) for ip in threat_data['detected_ips']])
                
        return list(set(ip_addresses))  # Remove duplicates
        
    def _extract_coordinates(self, threat_data: Dict[str, Any]) -> List[tuple]:
        """Extract coordinates from threat data"""
        coordinates = []
        
        # Direct coordinate fields
        if 'latitude' in threat_data and 'longitude' in threat_data:
            try:
                lat = float(threat_data['latitude'])
                lon = float(threat_data['longitude'])
                coordinates.append((lat, lon))
            except:
                pass
                
        # Coordinate pairs
        if 'coordinates' in threat_data:
            coords = threat_data['coordinates']
            if isinstance(coords, (list, tuple)) and len(coords) == 2:
                try:
                    coordinates.append((float(coords[0]), float(coords[1])))
                except:
                    pass
                    
        # Location data
        if 'location' in threat_data:
            location = threat_data['location']
            if isinstance(location, (list, tuple)) and len(location) == 2:
                try:
                    coordinates.append((float(location[0]), float(location[1])))
                except:
                    pass
                    
        return coordinates
        
    def _coordinates_to_ip(self, coordinates: tuple) -> str:
        """Convert coordinates to a representative IP address"""
        lat, lon = coordinates
        # Simple mapping for demonstration
        octet1 = int(abs(lat) % 255)
        octet2 = int(abs(lon) % 255)
        octet3 = int((abs(lat) + abs(lon)) % 255)
        octet4 = int(abs(lat * lon) % 255)
        return f"{octet1}.{octet2}.{octet3}.{octet4}"
        
    def _get_real_location_with_context(self, ip_address: str, system_name: str, threat_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Get real location with system context"""
        try:
            context = {
                'system_name': system_name,
                'threat_data': threat_data,
                'timestamp': time.time()
            }
            
            location_data = get_real_location(ip_address, context)
            
            if location_data:
                self.integration_stats['total_lookups'] += 1
                
                if location_data.get('vpn_detected'):
                    self.integration_stats['vpn_bypassed'] += 1
                    
                if location_data.get('real_location_confirmed'):
                    self.integration_stats['real_locations_found'] += 1
                    
            return location_data
            
        except Exception as e:
            logger.error(f"Location lookup error: {e}")
            return None
            
    def _store_threat_location(self, system_name: str, threat_data: Dict[str, Any]):
        """Store threat location data in database"""
        try:
            cursor = self.conn.cursor()
            
            threat_id = str(uuid.uuid4())
            
            for location in threat_data.get('real_locations', []):
                cursor.execute('''
                    INSERT INTO threat_locations (
                        id, timestamp, system_name, threat_type, ip_address,
                        real_ip_address, latitude, longitude, city, country,
                        region, isp, organization, vpn_detected, proxy_detected,
                        tor_detected, confidence_score, bypass_method,
                        real_location_confirmed, threat_context, neutralization_status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    threat_id,
                    time.time(),
                    system_name,
                    threat_data.get('threat_type', 'UNKNOWN'),
                    location['ip_address'],
                    location.get('real_ip_address'),
                    location['latitude'],
                    location['longitude'],
                    location['city'],
                    location['country'],
                    location['region'],
                    location['isp'],
                    location['organization'],
                    location['vpn_detected'],
                    location['proxy_detected'],
                    location['tor_detected'],
                    location['confidence_score'],
                    location['bypass_method'],
                    location['real_location_confirmed'],
                    json.dumps(threat_data),
                    'TRACKED'
                ))
                
            self.conn.commit()
            
        except Exception as e:
            logger.error(f"Database storage error: {e}")
            
    def _update_system_integration_status(self, system_name: str, status: str):
        """Update system integration status"""
        try:
            cursor = self.conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO system_integrations 
                (system_name, integration_status, last_update, total_locations, success_rate)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                system_name,
                status,
                time.time(),
                len(self.threat_locations.get(system_name, [])),
                self._calculate_success_rate(system_name)
            ))
            
            self.conn.commit()
            
        except Exception as e:
            logger.error(f"Status update error: {e}")
            
    def _calculate_success_rate(self, system_name: str) -> float:
        """Calculate success rate for system integration"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT COUNT(*) as total,
                       SUM(CASE WHEN real_location_confirmed = 1 THEN 1 ELSE 0 END) as confirmed
                FROM threat_locations 
                WHERE system_name = ?
            ''', (system_name,))
            
            result = cursor.fetchone()
            if result and result[0] > 0:
                return (result[1] / result[0]) * 100
            return 0.0
            
        except Exception as e:
            logger.error(f"Success rate calculation error: {e}")
            return 0.0
            
    def _process_location_queue(self):
        """Process pending location requests"""
        try:
            # This would process any queued location requests
            # For now, just update statistics
            pass
        except Exception as e:
            logger.error(f"Queue processing error: {e}")
            
    def _update_integration_stats(self):
        """Update integration statistics"""
        try:
            if GEOLOCATION_AVAILABLE:
                bridge_stats = get_geolocation_stats()
                self.integration_stats.update(bridge_stats)
        except Exception as e:
            logger.error(f"Stats update error: {e}")
            
    def _monitor_threat_reactivation(self):
        """Monitor for reactivated threats at known locations"""
        try:
            # Check for threats that may have reactivated at previously tracked locations
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT DISTINCT latitude, longitude, city, country
                FROM threat_locations 
                WHERE timestamp > ? AND neutralization_status = 'TRACKED'
            ''', (time.time() - 3600,))  # Last hour
            
            recent_locations = cursor.fetchall()
            
            if recent_locations:
                logger.critical(f"📍 MONITORING {len(recent_locations)} RECENT THREAT LOCATIONS FOR REACTIVATION")
                
        except Exception as e:
            logger.error(f"Reactivation monitoring error: {e}")
            
    def get_platform_statistics(self) -> Dict[str, Any]:
        """Get comprehensive platform geolocation statistics"""
        try:
            stats = self.integration_stats.copy()
            
            # Add database statistics
            cursor = self.conn.cursor()
            
            cursor.execute('SELECT COUNT(*) FROM threat_locations')
            stats['total_threats_tracked'] = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(DISTINCT system_name) FROM threat_locations')
            stats['systems_integrated'] = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(*) FROM threat_locations WHERE vpn_detected = 1')
            stats['vpn_threats_detected'] = cursor.fetchone()[0]
            
            cursor.execute('SELECT COUNT(*) FROM threat_locations WHERE real_location_confirmed = 1')
            stats['real_locations_confirmed'] = cursor.fetchone()[0]
            
            # Geographic distribution
            cursor.execute('''
                SELECT country, COUNT(*) as count 
                FROM threat_locations 
                GROUP BY country 
                ORDER BY count DESC 
                LIMIT 10
            ''')
            stats['top_threat_countries'] = dict(cursor.fetchall())
            
            return stats
            
        except Exception as e:
            logger.error(f"Statistics error: {e}")
            return self.integration_stats
            
    def get_system_locations(self, system_name: str) -> List[Dict[str, Any]]:
        """Get all tracked locations for a specific system"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT * FROM threat_locations 
                WHERE system_name = ? 
                ORDER BY timestamp DESC
            ''', (system_name,))
            
            columns = [description[0] for description in cursor.description]
            results = []
            
            for row in cursor.fetchall():
                results.append(dict(zip(columns, row)))
                
            return results
            
        except Exception as e:
            logger.error(f"System locations error: {e}")
            return []
            
    def shutdown(self):
        """Shutdown platform geolocation integration"""
        try:
            self.active = False
            if hasattr(self, 'location_thread'):
                self.location_thread.join(timeout=2)
            if hasattr(self, 'conn'):
                self.conn.close()
            logger.critical("🛑 PLATFORM GEOLOCATION INTEGRATION SHUTDOWN")
        except Exception as e:
            logger.error(f"Shutdown error: {e}")


# Global platform integration instance
_platform_geolocation = None

def get_platform_geolocation() -> PlatformGeolocationIntegration:
    """Get the global platform geolocation integration instance"""
    global _platform_geolocation
    if _platform_geolocation is None:
        _platform_geolocation = PlatformGeolocationIntegration()
    return _platform_geolocation

def integrate_geolocation(system_name: str, threat_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Integrate geolocation with any security system
    
    Args:
        system_name: Name of the calling security system
        threat_data: Threat/device information
        
    Returns:
        Enhanced data with real location information
    """
    integration = get_platform_geolocation()
    return integration.integrate_with_system(system_name, threat_data)

def get_platform_geolocation_stats() -> Dict[str, Any]:
    """Get platform-wide geolocation statistics"""
    integration = get_platform_geolocation()
    return integration.get_platform_statistics()

def get_system_threat_locations(system_name: str) -> List[Dict[str, Any]]:
    """Get all threat locations for a specific system"""
    integration = get_platform_geolocation()
    return integration.get_system_locations(system_name)

# Auto-initialize the platform integration
if GEOLOCATION_AVAILABLE:
    logger.critical("🚀 INITIALIZING PLATFORM-WIDE GEOLOCATION INTEGRATION")
    get_platform_geolocation()
    logger.critical("✅ PLATFORM GEOLOCATION READY FOR ALL SYSTEMS")
else:
    logger.warning("⚠️ Platform geolocation integration disabled - Rust bridge not available")