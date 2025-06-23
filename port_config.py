"""
Port Configuration Management
Centralized port allocation to prevent conflicts across all services
"""

# Main service ports
FRONTEND_PORT = 5000
HARDWARE_BACKEND_PORT = 5002
QUANTUM_BACKEND_PORT = 5003
EXTERNAL_GATEWAY_PORT = 5004
AI_ASSISTANT_PORT = 5005
ABUSE_DETECTION_PORT = 5006
LIVE_STREET_VIEW_PORT = 5007
SATELLITE_FACIAL_PORT = 5008
NEUTRALIZATION_24_7_PORT = 5009

# Animation and auxiliary service ports
JAVA_ANIMATION_PORT = 3001
JAVASCRIPT_ANIMATION_PORT = 3011
RUST_ANIMATION_PORT = 3012
R_ANIMATION_PORT = 3013

# Database ports
POSTGRESQL_PORT = 5432

# Fallback ports for hardware backend
HARDWARE_FALLBACK_PORTS = [5016, 5017, 5018]

def get_port_map():
    """Get complete port mapping for all services"""
    return {
        'frontend': FRONTEND_PORT,
        'hardware_backend': HARDWARE_BACKEND_PORT,
        'quantum_backend': QUANTUM_BACKEND_PORT,
        'external_gateway': EXTERNAL_GATEWAY_PORT,
        'ai_assistant': AI_ASSISTANT_PORT,
        'abuse_detection': ABUSE_DETECTION_PORT,
        'live_street_view': LIVE_STREET_VIEW_PORT,
        'satellite_facial': SATELLITE_FACIAL_PORT,
        'neutralization_24_7': NEUTRALIZATION_24_7_PORT,
        'java_animation': JAVA_ANIMATION_PORT,
        'javascript_animation': JAVASCRIPT_ANIMATION_PORT,
        'rust_animation': RUST_ANIMATION_PORT,
        'r_animation': R_ANIMATION_PORT,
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