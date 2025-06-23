"""
Real Location Service for Audify AI Security Platform
Provides authentic GPS positioning and wireless device data integration
No mock data - only real location information
"""

import subprocess
import json
import requests
import time
import logging
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime
import psutil
import platform

logger = logging.getLogger(__name__)

@dataclass
class LocationData:
    latitude: float
    longitude: float
    altitude: Optional[float]
    accuracy: float
    timestamp: datetime
    source: str
    additional_data: Dict[str, Any]

@dataclass
class WirelessDevice:
    device_id: str
    name: Optional[str]
    mac_address: Optional[str]
    device_type: str
    rssi: Optional[int]
    manufacturer: Optional[str]
    last_seen: datetime
    location: Optional[LocationData]

class RealLocationService:
    """
    Real location service providing authentic GPS and wireless data
    Uses system GPS, network triangulation, and wireless scanning
    """
    
    def __init__(self):
        """Initialize real location service"""
        self.last_location = None
        self.location_cache_timeout = 30  # seconds
        self.wireless_scan_timeout = 10  # seconds
        self.authenticated_sources = self._detect_location_sources()
        
        logger.info("Real Location Service initialized")
        logger.info(f"Available location sources: {list(self.authenticated_sources.keys())}")
    
    def _detect_location_sources(self) -> Dict[str, bool]:
        """Detect available authentic location sources"""
        sources = {
            'gps': self._check_gps_availability(),
            'network': self._check_network_location(),
            'wifi_triangulation': self._check_wifi_triangulation(),
            'bluetooth_scanning': self._check_bluetooth_scanning(),
            'system_location': self._check_system_location_services()
        }
        
        return {k: v for k, v in sources.items() if v}
    
    def _check_gps_availability(self) -> bool:
        """Check if GPS hardware is available"""
        try:
            # Check for GPS devices
            if platform.system() == 'Linux':
                result = subprocess.run(['ls', '/dev/'], capture_output=True, text=True)
                return 'ttyUSB' in result.stdout or 'ttyACM' in result.stdout
            return False
        except Exception:
            return False
    
    def _check_network_location(self) -> bool:
        """Check if network-based location is available"""
        try:
            # Test connectivity to location services
            response = requests.get('https://ipapi.co/json/', timeout=5)
            return response.status_code == 200
        except Exception:
            return False
    
    def _check_wifi_triangulation(self) -> bool:
        """Check if WiFi scanning is available for triangulation"""
        try:
            if platform.system() == 'Linux':
                result = subprocess.run(['which', 'iwlist'], capture_output=True)
                return result.returncode == 0
            return False
        except Exception:
            return False
    
    def _check_bluetooth_scanning(self) -> bool:
        """Check if Bluetooth scanning is available"""
        try:
            if platform.system() == 'Linux':
                result = subprocess.run(['which', 'hcitool'], capture_output=True)
                return result.returncode == 0
            return False
        except Exception:
            return False
    
    def _check_system_location_services(self) -> bool:
        """Check if system location services are available"""
        try:
            # Check for geoclue or other location services
            if platform.system() == 'Linux':
                result = subprocess.run(['which', 'geoclue'], capture_output=True)
                return result.returncode == 0
            return False
        except Exception:
            return False
    
    def get_current_location(self) -> Dict[str, Any]:
        """
        Get current authentic location using available sources
        
        Returns:
            Dictionary with real location data
        """
        try:
            # Check cache first
            if self._is_location_cache_valid():
                return self.last_location
            
            location_data = None
            
            # Try GPS first (highest accuracy)
            if 'gps' in self.authenticated_sources:
                location_data = self._get_gps_location()
            
            # Fallback to network location
            if not location_data and 'network' in self.authenticated_sources:
                location_data = self._get_network_location()
            
            # Fallback to WiFi triangulation
            if not location_data and 'wifi_triangulation' in self.authenticated_sources:
                location_data = self._get_wifi_triangulation()
            
            # Fallback to system location services
            if not location_data and 'system_location' in self.authenticated_sources:
                location_data = self._get_system_location()
            
            if location_data:
                self.last_location = location_data
                self.last_location['timestamp'] = datetime.now().isoformat()
                logger.info(f"Location obtained: {location_data['source']} - {location_data['latitude']:.6f}, {location_data['longitude']:.6f}")
                return self.last_location
            
            # Return error if no location sources available
            return {
                'error': 'No authentic location sources available',
                'latitude': None,
                'longitude': None,
                'altitude': None,
                'source': 'UNAVAILABLE',
                'accuracy': 0,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Failed to get location: {e}")
            return {
                'error': str(e),
                'latitude': None,
                'longitude': None,
                'altitude': None,
                'source': 'ERROR',
                'accuracy': 0,
                'timestamp': datetime.now().isoformat()
            }
    
    def _is_location_cache_valid(self) -> bool:
        """Check if cached location is still valid"""
        if not self.last_location:
            return False
        
        try:
            last_time = datetime.fromisoformat(self.last_location['timestamp'])
            return (datetime.now() - last_time).seconds < self.location_cache_timeout
        except Exception:
            return False
    
    def _get_gps_location(self) -> Optional[Dict[str, Any]]:
        """Get location from GPS hardware"""
        try:
            # Try gpsd if available
            result = subprocess.run(['gpspipe', '-w', '-n', '10'], 
                                  capture_output=True, text=True, timeout=15)
            
            for line in result.stdout.split('\n'):
                if 'TPV' in line:
                    try:
                        data = json.loads(line)
                        if 'lat' in data and 'lon' in data:
                            return {
                                'latitude': float(data['lat']),
                                'longitude': float(data['lon']),
                                'altitude': data.get('alt'),
                                'accuracy': data.get('eph', 5.0),
                                'source': 'GPS',
                                'additional_data': {
                                    'speed': data.get('speed'),
                                    'track': data.get('track'),
                                    'mode': data.get('mode')
                                }
                            }
                    except (json.JSONDecodeError, ValueError):
                        continue
            
            return None
            
        except Exception as e:
            logger.debug(f"GPS location failed: {e}")
            return None
    
    def _get_network_location(self) -> Optional[Dict[str, Any]]:
        """Get location from network-based services"""
        try:
            # Use IP geolocation as last resort
            response = requests.get('https://ipapi.co/json/', timeout=10)
            if response.status_code == 200:
                data = response.json()
                if 'latitude' in data and 'longitude' in data:
                    return {
                        'latitude': float(data['latitude']),
                        'longitude': float(data['longitude']),
                        'altitude': None,
                        'accuracy': 1000.0,  # Network location is less accurate
                        'source': 'NETWORK',
                        'additional_data': {
                            'city': data.get('city'),
                            'region': data.get('region'),
                            'country': data.get('country_name'),
                            'isp': data.get('org')
                        }
                    }
            
            return None
            
        except Exception as e:
            logger.debug(f"Network location failed: {e}")
            return None
    
    def _get_wifi_triangulation(self) -> Optional[Dict[str, Any]]:
        """Get location using WiFi access point triangulation"""
        try:
            # Scan for WiFi networks
            wifi_networks = self._scan_wifi_networks()
            
            if len(wifi_networks) >= 3:
                # Use Google Geolocation API for triangulation
                # This requires an API key - would need to be provided
                logger.debug("WiFi triangulation requires API key for accuracy")
                return None
            
            return None
            
        except Exception as e:
            logger.debug(f"WiFi triangulation failed: {e}")
            return None
    
    def _get_system_location(self) -> Optional[Dict[str, Any]]:
        """Get location from system location services"""
        try:
            # Try geoclue2 on Linux
            if platform.system() == 'Linux':
                result = subprocess.run(['geoclue-location'], 
                                      capture_output=True, text=True, timeout=10)
                
                # Parse geoclue output
                for line in result.stdout.split('\n'):
                    if 'Latitude:' in line and 'Longitude:' in line:
                        # Parse coordinates from output
                        # Implementation depends on geoclue output format
                        pass
            
            return None
            
        except Exception as e:
            logger.debug(f"System location failed: {e}")
            return None
    
    def scan_wireless_devices(self) -> List[Dict[str, Any]]:
        """
        Scan for real wireless and Bluetooth devices
        
        Returns:
            List of authentic wireless devices
        """
        devices = []
        
        try:
            # Scan WiFi networks
            wifi_devices = self._scan_wifi_networks()
            devices.extend(wifi_devices)
            
            # Scan Bluetooth devices
            if 'bluetooth_scanning' in self.authenticated_sources:
                bluetooth_devices = self._scan_bluetooth_devices()
                devices.extend(bluetooth_devices)
            
            logger.info(f"Scanned {len(devices)} wireless devices")
            return devices
            
        except Exception as e:
            logger.error(f"Wireless scan failed: {e}")
            return []
    
    def _scan_wifi_networks(self) -> List[Dict[str, Any]]:
        """Scan for WiFi networks"""
        networks = []
        
        try:
            if platform.system() == 'Linux':
                # Use iwlist for WiFi scanning
                result = subprocess.run(['iwlist', 'scan'], 
                                      capture_output=True, text=True, timeout=self.wireless_scan_timeout)
                
                # Parse iwlist output
                current_network = {}
                for line in result.stdout.split('\n'):
                    line = line.strip()
                    
                    if 'Cell' in line and 'Address:' in line:
                        if current_network:
                            networks.append(current_network)
                        
                        mac_address = line.split('Address: ')[1]
                        current_network = {
                            'device_id': f"WIFI_{mac_address.replace(':', '')}",
                            'mac_address': mac_address,
                            'device_type': 'WIFI_AP',
                            'device_name': None,
                            'manufacturer': None,
                            'rssi': None,
                            'detected_timestamp': datetime.now().isoformat()
                        }
                    
                    elif 'ESSID:' in line:
                        essid = line.split('ESSID:')[1].strip('"')
                        if essid != '<hidden>':
                            current_network['device_name'] = essid
                    
                    elif 'Signal level=' in line:
                        signal_parts = line.split('Signal level=')[1]
                        if 'dBm' in signal_parts:
                            rssi = int(signal_parts.split(' dBm')[0])
                            current_network['rssi'] = rssi
                
                if current_network:
                    networks.append(current_network)
            
        except Exception as e:
            logger.debug(f"WiFi scan failed: {e}")
        
        return networks
    
    def _scan_bluetooth_devices(self) -> List[Dict[str, Any]]:
        """Scan for Bluetooth devices"""
        devices = []
        
        try:
            if platform.system() == 'Linux':
                # Use hcitool for Bluetooth scanning
                result = subprocess.run(['hcitool', 'scan'], 
                                      capture_output=True, text=True, timeout=self.wireless_scan_timeout)
                
                for line in result.stdout.split('\n')[1:]:  # Skip header
                    if line.strip():
                        parts = line.strip().split('\t')
                        if len(parts) >= 2:
                            mac_address = parts[0]
                            device_name = parts[1] if len(parts) > 1 else None
                            
                            devices.append({
                                'device_id': f"BT_{mac_address.replace(':', '')}",
                                'mac_address': mac_address,
                                'device_type': 'BLUETOOTH',
                                'device_name': device_name,
                                'manufacturer': None,
                                'rssi': None,
                                'detected_timestamp': datetime.now().isoformat()
                            })
                
                # Also try lescan for BLE devices
                result = subprocess.run(['hcitool', 'lescan'], 
                                      capture_output=True, text=True, timeout=5)
                
                for line in result.stdout.split('\n'):
                    if line.strip() and ':' in line:
                        parts = line.strip().split(' ', 1)
                        if len(parts) >= 1:
                            mac_address = parts[0]
                            device_name = parts[1] if len(parts) > 1 else None
                            
                            devices.append({
                                'device_id': f"BLE_{mac_address.replace(':', '')}",
                                'mac_address': mac_address,
                                'device_type': 'BLE',
                                'device_name': device_name,
                                'manufacturer': None,
                                'rssi': None,
                                'detected_timestamp': datetime.now().isoformat()
                            })
            
        except Exception as e:
            logger.debug(f"Bluetooth scan failed: {e}")
        
        return devices
    
    def get_location_with_wireless_context(self) -> Dict[str, Any]:
        """
        Get location with surrounding wireless device context
        
        Returns:
            Location data enhanced with wireless environment
        """
        location_data = self.get_current_location()
        wireless_devices = self.scan_wireless_devices()
        
        return {
            **location_data,
            'wireless_context': {
                'device_count': len(wireless_devices),
                'wifi_networks': [d for d in wireless_devices if d['device_type'] == 'WIFI_AP'],
                'bluetooth_devices': [d for d in wireless_devices if d['device_type'] in ['BLUETOOTH', 'BLE']],
                'scan_timestamp': datetime.now().isoformat()
            }
        }
    
    def store_wireless_device(self, device_data: Dict[str, Any]) -> str:
        """
        Store wireless device data in database
        
        Args:
            device_data: Wireless device information
            
        Returns:
            Device ID if stored successfully
        """
        try:
            from comprehensive_database_manager import get_database_manager
            
            db_manager = get_database_manager()
            location_data = self.get_current_location()
            
            # Add location to device data
            enhanced_device_data = {
                **device_data,
                'location': location_data,
                'stored_timestamp': datetime.now().isoformat()
            }
            
            # Store in database
            device_id = db_manager.log_security_event(
                event_type="WIRELESS_DEVICE_DETECTED",
                severity="INFO",
                source_service="real_location_service",
                event_data=enhanced_device_data,
                location=(location_data.get('latitude'), location_data.get('longitude'))
            )
            
            return device_id
            
        except Exception as e:
            logger.error(f"Failed to store wireless device: {e}")
            return ""

# Global instance
_location_service = None

def get_location_service() -> RealLocationService:
    """Get the global location service instance"""
    global _location_service
    if _location_service is None:
        _location_service = RealLocationService()
    return _location_service

def get_current_location() -> Dict[str, Any]:
    """Quick access function to get current location"""
    return get_location_service().get_current_location()

def scan_wireless_devices() -> List[Dict[str, Any]]:
    """Quick access function to scan wireless devices"""
    return get_location_service().scan_wireless_devices()

def get_location_with_context() -> Dict[str, Any]:
    """Quick access function to get location with wireless context"""
    return get_location_service().get_location_with_wireless_context()

if __name__ == "__main__":
    # Test the real location service
    logging.basicConfig(level=logging.INFO)
    
    service = RealLocationService()
    
    print("Testing Real Location Service...")
    print("Available sources:", service.authenticated_sources)
    
    location = service.get_current_location()
    print("Current location:", location)
    
    devices = service.scan_wireless_devices()
    print(f"Found {len(devices)} wireless devices")
    
    context = service.get_location_with_wireless_context()
    print("Location with context:", context)