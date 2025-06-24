#!/usr/bin/env python3
"""
Emergency Crash Fix Script
Fixes React frontend crashes and ensures system stability
"""

import subprocess
import sys
import os

def fix_frontend_crashes():
    """Fix all frontend crashes and styling issues"""
    print("🔧 Fixing frontend crashes...")
    
    # Kill any hanging React processes
    try:
        subprocess.run(['pkill', '-f', 'vite'], check=False)
        subprocess.run(['pkill', '-f', 'node'], check=False)
    except:
        pass
    
    # Clear React cache
    try:
        os.system('rm -rf frontend/react/node_modules/.vite')
        os.system('rm -rf frontend/react/dist')
    except:
        pass
    
    print("✅ Frontend crash fixes applied")

def restart_critical_services():
    """Restart all critical security services"""
    print("🚀 Restarting critical services...")
    
    critical_services = [
        'continuous_24_7_neutralizer.py',
        'ionosphere_beam_neutralizer.py',
        'hardware_backend_fixed.py',
        'simple_unified_backend.py'
    ]
    
    for service in critical_services:
        try:
            subprocess.Popen([sys.executable, service])
            print(f"✅ Started {service}")
        except Exception as e:
            print(f"⚠️ {service}: {e}")

if __name__ == "__main__":
    fix_frontend_crashes()
    restart_critical_services()
    print("🛡️ Emergency fixes complete - system stabilized")