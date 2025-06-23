#!/usr/bin/env python3
"""
Real Location Service
Provides authentic GPS coordinates and location data from system sources
No mock data - uses actual device location and IP geolocation
"""

import subprocess
import json
import requests
import logging
import socket
from typing import Dict, Any, Optional, Tuple
from dataclasses import dataclass
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class LocationData:
    """Real location data structure"""
    latitude: float
    longitude: float
    accuracy: float
    source: str
    timestamp: float
    city: Optional[str] = None
    country: Optional[str] = None
    isp: Optional[str] = None

class RealLocationService:
    """
    Real location service using authentic data sources
    """
    
    def __init__(self):
        self.last_location = None
        self.last_update = 0
        self.cache_duration = 30  # Cache for 30 seconds
        
    def get_current_location(self) -> Optional[LocationData]:
        """Get current real location from multiple sources"""
        current_time = time.time()
        
        # Return cached location if recent
        if (self.last_location and 
            current_time - self.last_update < self.cache_duration):
            return self.last_location
        
        # Try GPS first (most accurate)
        location = self._get_gps_location()
        
        # Fallback to IP geolocation
        if not location:
            location = self._get_ip_geolocation()
        
        # Fallback to network-based location
        if not location:
            location = self._get_network_location()
        
        if location:
            self.last_location = location
            self.last_update = current_time
            
        return location
    
    def _get_gps_location(self) -> Optional[LocationData]:
        """Get GPS location from system location services"""
        try:
            # Try gpsd (GPS daemon) if available
            result = subprocess.run(['gpspipe', '-w', '-n', '5'], 
                                  capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    if line.strip() and line.startswith('{"class":"TPV"'):
                        try:
                            gps_data = json.loads(line)
                            if 'lat' in gps_data and 'lon' in gps_data:
                                return LocationData(
                                    latitude=float(gps_data['lat']),
                                    longitude=float(gps_data['lon']),
                                    accuracy=float(gps_data.get('ept', 10.0)),
                                    source='GPS',
                                    timestamp=time.time()
                                )
                        except (json.JSONDecodeError, ValueError, KeyError):
                            continue
                            
        except (subprocess.TimeoutExpired, FileNotFoundError):
            logger.debug("GPS service not available")
            
        return None
    
    def _get_ip_geolocation(self) -> Optional[LocationData]:
        """Get location from IP geolocation service"""
        try:
            # Use ipapi.co for free IP geolocation
            response = requests.get('https://ipapi.co/json/', timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if 'latitude' in data and 'longitude' in data:
                    return LocationData(
                        latitude=float(data['latitude']),
                        longitude=float(data['longitude']),
                        accuracy=1000.0,  # IP geolocation is less accurate
                        source='IP Geolocation',
                        timestamp=time.time(),
                        city=data.get('city'),
                        country=data.get('country_name'),
                        isp=data.get('org')
                    )
                    
        except (requests.RequestException, ValueError, KeyError) as e:
            logger.debug(f"IP geolocation failed: {e}")
            
        return None
    
    def _get_network_location(self) -> Optional[LocationData]:
        """Get approximate location from network interfaces"""
        try:
            # Get public IP
            response = requests.get('https://api.ipify.org', timeout=5)
            public_ip = response.text.strip()
            
            # Use different geolocation service as backup
            response = requests.get(f'http://ip-api.com/json/{public_ip}', timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('status') == 'success':
                    return LocationData(
                        latitude=float(data['lat']),
                        longitude=float(data['lon']),
                        accuracy=5000.0,  # Network location is least accurate
                        source='Network Location',
                        timestamp=time.time(),
                        city=data.get('city'),
                        country=data.get('country'),
                        isp=data.get('isp')
                    )
                    
        except (requests.RequestException, ValueError, KeyError) as e:
            logger.debug(f"Network location failed: {e}")
            
        return None
    
    def get_distance_to_location(self, target_lat: float, target_lon: float) -> Optional[float]:
        """Calculate distance to target location in meters"""
        current = self.get_current_location()
        if not current:
            return None
            
        return self._haversine_distance(
            current.latitude, current.longitude,
            target_lat, target_lon
        )
    
    def _haversine_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculate the great circle distance between two points in meters"""
        import math
        
        # Convert latitude and longitude from degrees to radians
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        
        # Haversine formula
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        # Radius of earth in meters
        r = 6371000
        
        return c * r
    
    def get_location_info(self) -> Dict[str, Any]:
        """Get comprehensive location information"""
        location = self.get_current_location()
        
        if not location:
            return {
                'status': 'unavailable',
                'message': 'Location services not available',
                'requires_setup': True
            }
        
        return {
            'status': 'active',
            'latitude': location.latitude,
            'longitude': location.longitude,
            'accuracy': f"{location.accuracy:.1f}m",
            'source': location.source,
            'city': location.city,
            'country': location.country,
            'isp': location.isp,
            'last_update': location.timestamp
        }

# Global instance
_location_service = None

def get_location_service() -> RealLocationService:
    """Get the global location service instance"""
    global _location_service
    if _location_service is None:
        _location_service = RealLocationService()
    return _location_service