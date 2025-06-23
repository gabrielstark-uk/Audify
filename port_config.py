"""
Consolidated Port Configuration - 4 Port Architecture
WebSocket-enabled real-time communication platform
"""

# Core 4-port architecture
FRONTEND_PORT = 5000           # React frontend with WebSocket client
BACKEND_API_PORT = 5001        # Unified backend API with WebSocket server
REAL_TIME_WS_PORT = 5002       # Dedicated WebSocket server for real-time updates
GATEWAY_PORT = 5003            # External API gateway and load balancer

# Database ports
POSTGRESQL_PORT = 5432

# WebSocket endpoints for real-time communication
WEBSOCKET_ENDPOINTS = {
    'threat_detection': '/ws/threats',
    'location_updates': '/ws/location',
    'safety_protocols': '/ws/safety',
    'system_status': '/ws/status'
}

def get_port_map():
    """Get consolidated 4-port architecture mapping"""
    return {
        'frontend': FRONTEND_PORT,
        'backend_api': BACKEND_API_PORT,
        'websocket_server': REAL_TIME_WS_PORT,
        'gateway': GATEWAY_PORT,
        'postgresql': POSTGRESQL_PORT
    }

def check_port_conflicts():
    """Check for any port conflicts in configuration"""
    ports = get_port_map()
    port_values = list(ports.values())
    duplicates = set([x for x in port_values if port_values.count(x) > 1])
    
    if duplicates:
        print(f"WARNING: Port conflicts detected: {duplicates}")
        return False
    
    print("✅ No port conflicts detected")
    return True

if __name__ == "__main__":
    check_port_conflicts()
    print("Port Configuration:")
    for service, port in get_port_map().items():
        print(f"  {service}: {port}")