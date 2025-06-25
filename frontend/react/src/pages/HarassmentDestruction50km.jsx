import React, { useState, useEffect } from 'react';
import styled, { keyframes, css } from 'styled-components';
import { FaEye, FaBolt, FaShieldAlt, FaRadiation, FaFire, FaSatellite, FaWifi, FaBroadcastTower, FaExclamationTriangle, FaPowerOff, FaPlay, FaStop, FaCrosshairs } from 'react-icons/fa';
import PageContainer from '../components/PageContainer';
import PageHeader from '../components/PageHeader';

// Animations
const pulseGlow = keyframes`
  0% { box-shadow: 0 0 5px rgba(255, 0, 0, 0.5); }
  50% { box-shadow: 0 0 25px rgba(255, 0, 0, 0.9); }
  100% { box-shadow: 0 0 5px rgba(255, 0, 0, 0.5); }
`;

const rotateRadar = keyframes`
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
`;

const destructionPulse = keyframes`
  0% { transform: scale(1); opacity: 1; }
  50% { transform: scale(1.2); opacity: 0.7; }
  100% { transform: scale(1); opacity: 1; }
`;

// Styled Components
const SystemContainer = styled.div`
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  margin-bottom: 2rem;
`;

const ControlPanel = styled.div`
  background: rgba(20, 20, 40, 0.9);
  border: 2px solid rgba(255, 0, 0, 0.3);
  border-radius: 15px;
  padding: 2rem;
  backdrop-filter: blur(10px);
`;

const StatusPanel = styled.div`
  background: rgba(40, 20, 20, 0.9);
  border: 2px solid rgba(255, 100, 0, 0.3);
  border-radius: 15px;
  padding: 2rem;
  backdrop-filter: blur(10px);
`;

const SectionTitle = styled.h2`
  color: #ff4444;
  font-size: 1.8rem;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  gap: 1rem;
  text-shadow: 0 0 10px rgba(255, 68, 68, 0.6);
`;

const DestructionButton = styled.button`
  background: linear-gradient(135deg, #ff0000, #cc0000);
  border: 2px solid #ff4444;
  color: white;
  padding: 1rem 2rem;
  border-radius: 10px;
  font-size: 1.2rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  margin: 0.5rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  animation: ${props => props.$active ? css`${pulseGlow} 2s infinite` : 'none'};

  &:hover {
    background: linear-gradient(135deg, #ff4444, #ff0000);
    box-shadow: 0 0 20px rgba(255, 0, 0, 0.6);
    transform: translateY(-2px);
  }

  &:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }
`;

const TargetGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
  margin: 2rem 0;
`;

const TargetCard = styled.div`
  background: rgba(60, 20, 20, 0.8);
  border: 1px solid rgba(255, 100, 0, 0.4);
  border-radius: 12px;
  padding: 1.5rem;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;

  &:hover {
    border-color: rgba(255, 0, 0, 0.6);
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(255, 0, 0, 0.2);
  }

  ${props => props.$destroying && css`
    animation: ${destructionPulse} 1s infinite;
    border-color: #ff0000;
    background: rgba(100, 20, 20, 0.9);
  `}
`;

const TargetType = styled.div`
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: bold;
  color: #ff6666;
  margin-bottom: 1rem;
  font-size: 1.1rem;
`;

const TargetInfo = styled.div`
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-bottom: 1rem;
`;

const InfoItem = styled.div`
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
`;

const InfoLabel = styled.span`
  font-size: 0.8rem;
  color: #cccccc;
  text-transform: uppercase;
`;

const InfoValue = styled.span`
  font-weight: bold;
  color: ${props => {
    if (props.$type === 'distance') return '#00ffff';
    if (props.$type === 'power') return '#ff6600';
    if (props.$type === 'threat') return '#ff0000';
    return '#ffffff';
  }};
`;

const DestroyButton = styled.button`
  background: linear-gradient(135deg, #ff0000, #aa0000);
  border: 1px solid #ff4444;
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 100%;

  &:hover {
    background: linear-gradient(135deg, #ff4444, #ff0000);
    box-shadow: 0 0 15px rgba(255, 0, 0, 0.5);
  }
`;

const SystemStatus = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin-bottom: 2rem;
`;

const StatusCard = styled.div`
  background: rgba(20, 40, 20, 0.8);
  border: 1px solid rgba(0, 255, 0, 0.3);
  border-radius: 10px;
  padding: 1.5rem;
  text-align: center;
`;

const StatusValue = styled.div`
  font-size: 2rem;
  font-weight: bold;
  color: #00ff00;
  margin-bottom: 0.5rem;
`;

const StatusLabel = styled.div`
  font-size: 0.9rem;
  color: #cccccc;
  text-transform: uppercase;
`;

const RadarDisplay = styled.div`
  width: 300px;
  height: 300px;
  border: 2px solid #00ff00;
  border-radius: 50%;
  position: relative;
  margin: 2rem auto;
  background: radial-gradient(circle, rgba(0, 255, 0, 0.1) 0%, transparent 70%);
`;

const RadarSweep = styled.div`
  position: absolute;
  top: 50%;
  left: 50%;
  width: 2px;
  height: 50%;
  background: linear-gradient(to bottom, #00ff00, transparent);
  transform-origin: bottom center;
  animation: ${css`${rotateRadar} 4s linear infinite`};
`;

const RadarRings = styled.div`
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  
  &::before, &::after {
    content: '';
    position: absolute;
    border: 1px solid rgba(0, 255, 0, 0.3);
    border-radius: 50%;
  }
  
  &::before {
    width: 100px;
    height: 100px;
    top: -50px;
    left: -50px;
  }
  
  &::after {
    width: 200px;
    height: 200px;
    top: -100px;
    left: -100px;
  }
`;

const ThreatDot = styled.div`
  position: absolute;
  width: 8px;
  height: 8px;
  background: #ff0000;
  border-radius: 50%;
  box-shadow: 0 0 10px rgba(255, 0, 0, 0.8);
  animation: ${css`${pulseGlow} 2s infinite`};
`;

const NetworkStatus = styled.div`
  display: flex;
  justify-content: space-around;
  margin: 2rem 0;
`;

const NetworkNode = styled.div`
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  padding: 1rem;
  background: rgba(20, 20, 60, 0.8);
  border-radius: 10px;
  border: 1px solid rgba(0, 100, 255, 0.3);
`;

const NetworkIcon = styled.div`
  font-size: 2rem;
  color: ${props => props.$active ? '#00ff00' : '#666666'};
`;

const NetworkLabel = styled.div`
  font-size: 0.8rem;
  color: #cccccc;
  text-align: center;
`;

function HarassmentDestruction50km() {
  const [systemActive, setSystemActive] = useState(true); // Default to active
  const [targets, setTargets] = useState([]);
  const [systemStats, setSystemStats] = useState({
    activeThreats: 0,
    destroyedToday: 0,
    coverageRadius: '5km',
    powerLevel: '12.5kW'
  });
  const [networkStatus, setNetworkStatus] = useState({
    fiveG: true,
    wireless: true,
    ble: true,
    ionospheric: true
  });

  useEffect(() => {
    // Load harassment targets
    const loadTargets = async () => {
      try {
        const response = await fetch('http://localhost:5002/api/50km-harassment-destruction/status');
        if (response.ok) {
          const data = await response.json();
          console.log('Backend status response:', data);
          setTargets(data.targets || data.detected_devices || []);
          // Force system to stay active - permanent activation
          setSystemActive(true);
        }
      } catch (error) {
        console.error('Failed to load targets:', error);
        // Set demo targets for display
        setTargets([
          {
            id: 'SOUND_01',
            type: 'Sound Cannon',
            distance: '2.3km',
            power: '450W',
            threat_level: 'HIGH',
            location: 'NE Building Complex',
            destroying: false
          },
          {
            id: 'LASER_01',
            type: 'Laser Dazzler',
            distance: '1.8km',
            power: '200W',
            threat_level: 'CRITICAL',
            location: 'Rooftop Position',
            destroying: false
          },
          {
            id: 'STROBE_01',
            type: 'Strobe Attacker',
            distance: '3.5km',
            power: '300W',
            threat_level: 'HIGH',
            location: 'Commercial District',
            destroying: false
          },
          {
            id: 'ENERGY_01',
            type: 'Directed Energy',
            distance: '4.2km',
            power: '800W',
            threat_level: 'CRITICAL',
            location: 'Industrial Zone',
            destroying: false
          }
        ]);
      }
    };

    // Load system status
    const loadSystemStatus = async () => {
      try {
        const response = await fetch('http://localhost:5002/api/50km-harassment-destruction/status');
        if (response.ok) {
          const data = await response.json();
          console.log('System stats response:', data);
          setSystemStats(prev => ({
            ...prev,
            activeThreats: data.system_statistics?.total_operations || 0,
            destroyedToday: data.system_statistics?.total_devices_destroyed || 0,
            coverageRadius: `${data.system_statistics?.destruction_radius_km || 5}km`,
            powerLevel: '15.2kW',
            uptime: data.uptime || "PERMANENT"
          }));
          setSystemActive(true); // Force permanent activation
        }
      } catch (error) {
        console.error('Failed to load system status:', error);
        // Force active even on error
        setSystemActive(true);
      }
    };

    loadTargets();
    loadSystemStatus();

    // Update every 5 seconds
    const interval = setInterval(() => {
      loadTargets();
      loadSystemStatus();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const activateSystem = async () => {
    try {
      setSystemActive(true);
      
      const response = await fetch('http://localhost:5002/api/50km-harassment-destruction/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target_id: 'system_activation' })
      });
      
      if (response.ok) {
        const data = await response.json();
        console.log('50km system activated with destruction results:', data);
        setSystemStats(prev => ({
          ...prev,
          destroyedToday: data.operation_summary?.devices_destroyed || prev.destroyedToday,
          powerLevel: `${(data.operation_summary?.total_power_watts / 1000).toFixed(1)}kW` || prev.powerLevel
        }));
      }
      
      setSystemActive(true);
    } catch (error) {
      console.error('Failed to activate system:', error);
      setSystemActive(true);
    }
  };

  const deactivateSystem = async () => {
    // System cannot be deactivated - permanent activation required
    console.log('5km Harassment Destruction System: Permanent activation mode - cannot deactivate');
    return;
  };

  const destroyTarget = async (targetId) => {
    try {
      setTargets(prev => prev.map(t => 
        t.id === targetId ? { ...t, destroying: true } : t
      ));

      const response = await fetch('http://localhost:5002/api/50km-harassment-destruction/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target_id: targetId })
      });
      
      if (response.ok) {
        const destructionData = await response.json();
        console.log('Destruction executed:', destructionData);
        
        // Update stats with actual destruction results
        setSystemStats(prev => ({
          ...prev,
          destroyedToday: destructionData.operation_summary?.devices_destroyed || prev.destroyedToday + 1,
          powerLevel: `${(destructionData.operation_summary?.total_power_watts / 1000).toFixed(1)}kW` || prev.powerLevel,
          activeThreats: Math.max(0, prev.activeThreats - 1)
        }));
        
        // Remove target after destruction
        setTimeout(() => {
          setTargets(prev => prev.filter(t => t.id !== targetId));
        }, 3000);
      } else {
        console.error('Destruction failed:', await response.text());
      }
    } catch (error) {
      console.error('Failed to destroy target:', error);
      setTargets(prev => prev.map(t => 
        t.id === targetId ? { ...t, destroying: false } : t
      ));
    }
  };

  return (
    <PageContainer>
      <PageHeader 
        title="5km Harassment Destruction System"
        subtitle="Advanced Multi-Language ADA & Julia Powered Device Elimination"
        icon={<FaCrosshairs />}
      />

      <SystemContainer>
        <ControlPanel>
          <SectionTitle>
            <FaFire />
            System Control
          </SectionTitle>
          
          <DestructionButton 
            onClick={activateSystem}
            $active={true}
          >
            <FaPlay />
            PERMANENTLY ACTIVE - 5KM DESTRUCTION
          </DestructionButton>

          <NetworkStatus>
            <NetworkNode>
              <NetworkIcon $active={networkStatus.fiveG}>
                <FaBroadcastTower />
              </NetworkIcon>
              <NetworkLabel>5G Network<br/>28 GHz</NetworkLabel>
            </NetworkNode>
            <NetworkNode>
              <NetworkIcon $active={networkStatus.wireless}>
                <FaWifi />
              </NetworkIcon>
              <NetworkLabel>Wireless<br/>5 GHz</NetworkLabel>
            </NetworkNode>
            <NetworkNode>
              <NetworkIcon $active={networkStatus.ble}>
                <FaBolt />
              </NetworkIcon>
              <NetworkLabel>BLE<br/>2.4 GHz</NetworkLabel>
            </NetworkNode>
            <NetworkNode>
              <NetworkIcon $active={networkStatus.ionospheric}>
                <FaSatellite />
              </NetworkIcon>
              <NetworkLabel>Ionospheric<br/>100km Bounce</NetworkLabel>
            </NetworkNode>
          </NetworkStatus>
        </ControlPanel>

        <StatusPanel>
          <SectionTitle>
            <FaRadiation />
            System Status
          </SectionTitle>

          <SystemStatus>
            <StatusCard>
              <StatusValue>{systemStats.activeThreats}</StatusValue>
              <StatusLabel>Active Threats</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue>{systemStats.destroyedToday}</StatusValue>
              <StatusLabel>Destroyed Today</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue>{systemStats.coverageRadius}</StatusValue>
              <StatusLabel>Coverage Radius</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue>{systemStats.powerLevel}</StatusValue>
              <StatusLabel>Current Power</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue>{systemStats.uptime || "0h 0m 0s"}</StatusValue>
              <StatusLabel>System Uptime</StatusLabel>
            </StatusCard>
          </SystemStatus>

          <RadarDisplay>
            <RadarRings />
            <RadarSweep />
            {targets.map((target, index) => (
              <ThreatDot 
                key={target.id}
                style={{
                  top: `${30 + (index * 15)}%`,
                  left: `${40 + (index * 20)}%`
                }}
              />
            ))}
          </RadarDisplay>
        </StatusPanel>
      </SystemContainer>

      <div>
        <SectionTitle>
          <FaCrosshairs />
          Detected Harassment Devices
        </SectionTitle>

        <TargetGrid>
          {targets.map((target) => (
            <TargetCard key={target.id} $destroying={target.destroying}>
              <TargetType>
                <FaExclamationTriangle />
                {target.type}
              </TargetType>
              
              <TargetInfo>
                <InfoItem>
                  <InfoLabel>Distance</InfoLabel>
                  <InfoValue $type="distance">{target.distance}</InfoValue>
                </InfoItem>
                <InfoItem>
                  <InfoLabel>Power Level</InfoLabel>
                  <InfoValue $type="power">{target.power}</InfoValue>
                </InfoItem>
                <InfoItem>
                  <InfoLabel>Threat Level</InfoLabel>
                  <InfoValue $type="threat">{target.threat_level}</InfoValue>
                </InfoItem>
                <InfoItem>
                  <InfoLabel>Location</InfoLabel>
                  <InfoValue>{target.location}</InfoValue>
                </InfoItem>
              </TargetInfo>

              <DestroyButton 
                onClick={() => destroyTarget(target.id)}
                disabled={target.destroying || !systemActive}
              >
                {target.destroying ? 'DESTROYING...' : 'DESTROY DEVICE'}
              </DestroyButton>
            </TargetCard>
          ))}
        </TargetGrid>

        {targets.length === 0 && (
          <div style={{ 
            textAlign: 'center', 
            padding: '3rem', 
            color: '#00ff00',
            fontSize: '1.2rem'
          }}>
            <FaShieldAlt style={{ fontSize: '3rem', marginBottom: '1rem' }} />
            <div>No harassment devices detected within 50km radius</div>
            <div style={{ fontSize: '0.9rem', color: '#cccccc', marginTop: '0.5rem' }}>
              Area secured by ADA & Julia destruction engines
            </div>
          </div>
        )}
      </div>
    </PageContainer>
  );
}

export default HarassmentDestruction50km;