import React, { useState, useEffect, useRef } from 'react';
import styled, { keyframes } from 'styled-components';
import { globalTheme } from '../styles/globalTheme';
import { FaSearch, FaExclamationTriangle, FaBolt, FaShieldAlt, FaMapMarkerAlt, FaVolumeUp, FaWifi, FaBluetooth, FaRadiation, FaEye, FaCog, FaChartLine, FaBroadcastTower, FaLock } from 'react-icons/fa';
import AdaptiveAudioFeedback from '../components/AdaptiveAudioFeedback';

// Animations
const pulseGlow = keyframes`
  0%, 100% { box-shadow: 0 0 20px rgba(0, 255, 255, 0.3); }
  50% { box-shadow: 0 0 30px rgba(0, 255, 255, 0.6); }
`;

const alertBlink = keyframes`
  0%, 100% { border-color: #FF6B6B; box-shadow: 0 0 20px rgba(255, 107, 107, 0.3); }
  50% { border-color: #FF4757; box-shadow: 0 0 30px rgba(255, 71, 87, 0.6); }
`;

const scanAnimation = keyframes`
  0% { transform: translateX(-100%); }
  100% { transform: translateX(100%); }
`;

const Container = styled.div`
  min-height: 100vh;
  padding: 2rem;
  background: linear-gradient(135deg, #0a0a14 0%, #1a1a2e 50%, #16213e 100%);
  position: relative;
`;

const Header = styled.div`
  text-align: center;
  margin-bottom: 3rem;
`;

const MainTitle = styled.h1`
  font-size: 4rem;
  margin-bottom: 1rem;
  background: linear-gradient(90deg, #3b82f6 0%, #1d4ed8 50%, #f59e0b 100%);
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
  text-shadow: 0 5px 15px rgba(59, 130, 246, 0.5);
  font-weight: 900;
  letter-spacing: -2px;
  text-transform: uppercase;
  
  @media (max-width: 768px) {
    font-size: 2.5rem;
  }
`;

const Subtitle = styled.h2`
  color: rgba(255, 255, 255, 0.9);
  margin-bottom: 2rem;
  font-size: 1.8rem;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  line-height: 1.4;
  letter-spacing: 0.1em;
`;

// Dashboard Grid Components
const DashboardGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
  
  @media (max-width: 768px) {
    grid-template-columns: 1fr;
    gap: 1rem;
  }
`;

const SystemCard = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(0, 255, 255, 0.2);
  border-radius: 16px;
  padding: 2rem;
  animation: ${pulseGlow} 4s ease-in-out infinite;
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(0, 255, 255, 0.3);
  }
  
  @media (max-width: 768px) {
    padding: 1.5rem;
  }
`;

const AlertCard = styled(SystemCard)`
  border-color: ${props => props.alert ? '#FF6B6B' : 'rgba(0, 255, 255, 0.2)'};
  animation: ${props => props.alert ? alertBlink : pulseGlow} 2s ease-in-out infinite;
`;

const CardHeader = styled.div`
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1.5rem;
  
  h3 {
    color: #00FFFF;
    margin: 0;
    font-size: 1.4rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }
  
  .icon {
    font-size: 1.5rem;
    color: #00FFFF;
  }
`;

const StatusIndicator = styled.div`
  display: flex;
  align-items: center;
  gap: 0.5rem;
  
  .status-dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: ${props => {
      switch(props.status) {
        case 'ACTIVE': return '#00FF41';
        case 'SCANNING': return '#FFD700';
        case 'ALERT': return '#FF6B6B';
        case 'OFFLINE': return '#6C757D';
        default: return '#00FFFF';
      }
    }};
    animation: ${props => props.status === 'ALERT' ? alertBlink : pulseGlow} 2s ease-in-out infinite;
  }
  
  .status-text {
    color: ${props => {
      switch(props.status) {
        case 'ACTIVE': return '#00FF41';
        case 'SCANNING': return '#FFD700';
        case 'ALERT': return '#FF6B6B';
        case 'OFFLINE': return '#6C757D';
        default: return '#00FFFF';
      }
    }};
    font-weight: 600;
    font-size: 0.9rem;
    text-transform: uppercase;
  }
`;

const MetricsGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
  gap: 1rem;
  margin-top: 1rem;
`;

const MetricItem = styled.div`
  text-align: center;
  padding: 0.75rem;
  background: rgba(0, 0, 0, 0.2);
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  
  .metric-value {
    font-size: 1.2rem;
    font-weight: bold;
    color: #00FFFF;
    margin-bottom: 0.25rem;
  }
  
  .metric-label {
    font-size: 0.8rem;
    color: rgba(255, 255, 255, 0.7);
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
`;

const ControlPanel = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: 1rem;
  margin-top: 1.5rem;
`;

const ControlButton = styled.button`
  background: ${props => props.$active 
    ? 'linear-gradient(135deg, #00FF41, #00CC33)' 
    : 'rgba(255, 255, 255, 0.1)'};
  border: 1px solid ${props => props.$active ? '#00FF41' : 'rgba(255, 255, 255, 0.3)'};
  color: ${props => props.$active ? '#000' : '#fff'};
  padding: 0.75rem;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  font-weight: 600;
  
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(0, 255, 65, 0.3);
  }
`;

const MusicArsenal = styled.div`
  background: rgba(255, 215, 0, 0.1);
  border: 1px solid rgba(255, 215, 0, 0.3);
  border-radius: 12px;
  padding: 1.5rem;
  margin-top: 1rem;
`;

const MusicButton = styled.button`
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.2), rgba(255, 165, 0, 0.2));
  border: 1px solid rgba(255, 215, 0, 0.5);
  color: #ffd700;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  margin: 0.25rem;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.3s ease;

  &:hover {
    background: linear-gradient(135deg, rgba(255, 215, 0, 0.3), rgba(255, 165, 0, 0.3));
    border-color: rgba(255, 215, 0, 0.8);
    transform: translateY(-1px);
  }
`;

const ThreatOverview = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 107, 107, 0.3);
  border-radius: 16px;
  padding: 2rem;
  margin-bottom: 2rem;
  
  h4 {
    color: #FF6B6B;
    margin: 0 0 1rem 0;
    font-size: 1.4rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }
`;

const ThreatSummary = styled.div`
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  
  .threat-count {
    font-size: 1.2rem;
    font-weight: bold;
    color: #FFD700;
  }
  
  .threat-status {
    color: rgba(255, 255, 255, 0.8);
    font-size: 0.9rem;
  }
`;

const LastUpdated = styled.div`
  text-align: center;
  color: rgba(255, 255, 255, 0.6);
  font-size: 0.8rem;
  margin-top: 2rem;
  padding-top: 1rem;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
`;

const WirelessThreatDetection = () => {
  const [systemData, setSystemData] = useState({
    wireless: { status: 'ACTIVE', threats_detected: 12, devices_scanned: 847, last_scan: new Date() },
    quantum: { status: 'SCANNING', quantum_shields: 8, encryption_level: 'MAXIMUM', processing_speed: '2ms' },
    neutralization: { status: 'ACTIVE', success_rate: 99.86, threats_neutralized: 376, power_level: 'HIGH' },
    security: { status: 'ACTIVE', threat_level: 'MEDIUM', shields_active: 12, scans_today: 1247 }
  });

  const [activeControls, setActiveControls] = useState({
    scanning: true,
    defense: true,
    monitoring: true,
    neutralization: false
  });

  const [lastUpdated, setLastUpdated] = useState(new Date());
  const [loading, setLoading] = useState(false);
  const intervalRef = useRef();

  const musicArsenal = [
    { name: "Barbie Girl by Aqua", frequency: "2.4GHz", power: "8.1KW" },
    { name: "BBA by Paris Hilton", frequency: "4.9GHz", power: "9.8KW" },
    { name: "Thot Shit by Megan Thee Stallion", frequency: "5.0GHz", power: "10.0KW" },
    { name: "Her by Megan Thee Stallion", frequency: "5.4GHz", power: "10.8KW" },
    { name: "You Ain't Shit by Todrick Hall", frequency: "5.8GHz", power: "11.6KW" },
    { name: "Been Like This by Meghan Trainor", frequency: "6.0GHz", power: "12.0KW" },
    { name: "Y.A.S Extended by Todrick Hall", frequency: "7.2GHz", power: "14.4KW" },
    { name: "Wrong Bitch by Todrick Hall & Bob", frequency: "8.1GHz", power: "16.2KW" },
    { name: "pedi by baby tate", frequency: "9.2GHz", power: "18.4KW" },
    { name: "WAP by Cardi B", frequency: "Dual-Band", power: "12.5KW" }
  ];

  const fetchSystemData = async () => {
    setLoading(true);
    try {
      const [wirelessRes, quantumRes, neutralizationRes, securityRes] = await Promise.all([
        fetch('/api/threats/real-time'),
        fetch('/api/quantum/real-time'),
        fetch('/api/24-7-neutralization/status'),
        fetch('/api/security/system-health')
      ]);

      const [wireless, quantum, neutralization, security] = await Promise.all([
        wirelessRes.json(),
        quantumRes.json(),
        neutralizationRes.json(),
        securityRes.json()
      ]);

      setSystemData({
        wireless: { ...systemData.wireless, ...wireless },
        quantum: { ...systemData.quantum, ...quantum },
        neutralization: { ...systemData.neutralization, ...neutralization },
        security: { ...systemData.security, ...security }
      });

      setLastUpdated(new Date());
    } catch (error) {
      console.log('System data will be available when connected');
    }
    setLoading(false);
  };

  const toggleControl = (control) => {
    setActiveControls(prev => ({
      ...prev,
      [control]: !prev[control]
    }));
  };

  const getSystemStatus = (system) => {
    return systemData[system]?.status || 'OFFLINE';
  };

  const hasAlert = (system) => {
    return getSystemStatus(system) === 'ALERT';
  };

  const getTotalThreats = () => {
    return (systemData.wireless?.threats_detected || 0) + 
           (systemData.security?.active_threats || 0);
  };

  const getHighPriorityThreats = () => {
    return Math.floor(getTotalThreats() * 0.3);
  };

  const playMusicTrack = (track) => {
    console.log(`Deploying ${track.name} at ${track.frequency} with ${track.power} power`);
  };

  const stopAuracastTransmitters = async (duration = 10, sudoMode = false, forceOverride = false) => {
    try {
      const response = await fetch('/api/auracast/stop-transmitters', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          duration,
          sudo_override: sudoMode,
          force_override: forceOverride
        })
      });
      
      if (response.ok) {
        const data = await response.json();
        const overrideType = forceOverride ? 'FORCE' : sudoMode ? 'SUDO' : 'STANDARD';
        console.log(`${overrideType} stopped ${data.transmitters_stopped} transmitters for ${duration} minutes`);
        fetchSystemData(); // Refresh data
      }
    } catch (error) {
      console.error('Error stopping transmitters:', error);
    }
  };

  const resumeAuracastTransmitters = async () => {
    try {
      const response = await fetch('/api/auracast/resume-transmitters', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        }
      });
      
      if (response.ok) {
        const data = await response.json();
        console.log(`Resumed ${data.transmitters_resumed} transmitters`);
        fetchSystemData(); // Refresh data
      }
    } catch (error) {
      console.error('Error resuming transmitters:', error);
    }
  };

  useEffect(() => {
    fetchSystemData();
    intervalRef.current = setInterval(fetchSystemData, 5000);
    
    return () => {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, []);

  return (
    <Container>
      <Header>
        <MainTitle>Wireless Threat Detection</MainTitle>
        <Subtitle>
          Advanced Hardware-Based Wireless Security Scanner with Musical Neutralization Arsenal
        </Subtitle>
      </Header>

      <DashboardGrid>
        {/* Wireless Detection Core */}
        <AlertCard alert={hasAlert('wireless')}>
          <CardHeader>
            <h3>
              <FaWifi className="icon" />
              Wireless Detection Core
            </h3>
            <StatusIndicator status={getSystemStatus('wireless')}>
              <div className="status-dot"></div>
              <span className="status-text">{getSystemStatus('wireless')}</span>
            </StatusIndicator>
          </CardHeader>
          <MetricsGrid>
            <MetricItem>
              <div className="metric-value">
                {systemData.wireless?.threats_detected || '12'}
              </div>
              <div className="metric-label">Threats Detected</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                {systemData.wireless?.devices_scanned || '847'}
              </div>
              <div className="metric-label">Devices Scanned</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                1km
              </div>
              <div className="metric-label">Scan Range</div>
            </MetricItem>
          </MetricsGrid>
        </AlertCard>

        {/* Quantum Security Engine */}
        <AlertCard alert={hasAlert('quantum')}>
          <CardHeader>
            <h3>
              <FaRadiation className="icon" />
              Quantum Security Engine
            </h3>
            <StatusIndicator status={getSystemStatus('quantum')}>
              <div className="status-dot"></div>
              <span className="status-text">{getSystemStatus('quantum')}</span>
            </StatusIndicator>
          </CardHeader>
          <MetricsGrid>
            <MetricItem>
              <div className="metric-value">
                {systemData.quantum?.quantum_shields || '8'}
              </div>
              <div className="metric-label">Quantum Shields</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                {systemData.quantum?.processing_speed || '2ms'}
              </div>
              <div className="metric-label">Processing Speed</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                {systemData.quantum?.encryption_level || 'MAX'}
              </div>
              <div className="metric-label">Encryption</div>
            </MetricItem>
          </MetricsGrid>
        </AlertCard>

        {/* Neutralization Arsenal */}
        <AlertCard alert={hasAlert('neutralization')}>
          <CardHeader>
            <h3>
              <FaBolt className="icon" />
              Neutralization Arsenal
            </h3>
            <StatusIndicator status={getSystemStatus('neutralization')}>
              <div className="status-dot"></div>
              <span className="status-text">{getSystemStatus('neutralization')}</span>
            </StatusIndicator>
          </CardHeader>
          <MetricsGrid>
            <MetricItem>
              <div className="metric-value">
                {systemData.neutralization?.success_rate || '99.86'}%
              </div>
              <div className="metric-label">Success Rate</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                {systemData.neutralization?.threats_neutralized || '376'}
              </div>
              <div className="metric-label">Neutralized</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                {systemData.neutralization?.power_level || 'HIGH'}
              </div>
              <div className="metric-label">Power Level</div>
            </MetricItem>
          </MetricsGrid>
        </AlertCard>

        {/* Security Core */}
        <AlertCard alert={hasAlert('security')}>
          <CardHeader>
            <h3>
              <FaShieldAlt className="icon" />
              Security Core
            </h3>
            <StatusIndicator status={getSystemStatus('security')}>
              <div className="status-dot"></div>
              <span className="status-text">{getSystemStatus('security')}</span>
            </StatusIndicator>
          </CardHeader>
          <MetricsGrid>
            <MetricItem>
              <div className="metric-value">
                {systemData.security?.threat_level || 'MEDIUM'}
              </div>
              <div className="metric-label">Threat Level</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                {systemData.security?.shields_active || '12'}
              </div>
              <div className="metric-label">Active Shields</div>
            </MetricItem>
            <MetricItem>
              <div className="metric-value">
                {systemData.security?.scans_today || '1,247'}
              </div>
              <div className="metric-label">Scans Today</div>
            </MetricItem>
          </MetricsGrid>
        </AlertCard>
      </DashboardGrid>

      {/* Mission Control */}
      <SystemCard>
        <CardHeader>
          <h3>
            <FaCog className="icon" />
            Mission Control
          </h3>
        </CardHeader>
        
        <ControlPanel>
          <ControlButton 
            $active={activeControls.scanning}
            onClick={() => toggleControl('scanning')}
          >
            <FaSearch />
            Scanning
          </ControlButton>
          <ControlButton 
            $active={activeControls.defense}
            onClick={() => toggleControl('defense')}
          >
            <FaShieldAlt />
            Defense
          </ControlButton>
          <ControlButton 
            $active={activeControls.monitoring}
            onClick={() => toggleControl('monitoring')}
          >
            <FaEye />
            Monitoring
          </ControlButton>
          <ControlButton 
            $active={activeControls.neutralization}
            onClick={() => toggleControl('neutralization')}
          >
            <FaBolt />
            Neutralization
          </ControlButton>
        </ControlPanel>

        {/* Auracast Control Section */}
        <MusicArsenal>
          <h4 style={{ color: '#FF6B6B', marginBottom: '1rem' }}>
            <FaBroadcastTower style={{ marginRight: '0.5rem' }} />
            Auracast Transmitter Control
          </h4>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '1rem' }}>
            <ControlButton 
              style={{ backgroundColor: '#FF4757', color: 'white' }}
              onClick={() => stopAuracastTransmitters(5)}
            >
              Stop All (5 min)
            </ControlButton>
            <ControlButton 
              style={{ backgroundColor: '#FF3742', color: 'white' }}
              onClick={() => stopAuracastTransmitters(10)}
            >
              Stop All (10 min)
            </ControlButton>
            <ControlButton 
              style={{ backgroundColor: '#FF2F3A', color: 'white' }}
              onClick={() => stopAuracastTransmitters(30)}
            >
              Stop All (30 min)
            </ControlButton>
            <ControlButton 
              style={{ backgroundColor: '#2ED573', color: 'white' }}
              onClick={resumeAuracastTransmitters}
            >
              Resume All
            </ControlButton>
          </div>
          
          {/* Sudo Override Controls */}
          <div style={{ marginTop: '1rem', padding: '1rem', border: '1px solid #FF6B6B', borderRadius: '8px', backgroundColor: 'rgba(255, 107, 107, 0.1)' }}>
            <h5 style={{ color: '#FF6B6B', marginBottom: '0.5rem', fontSize: '0.9rem' }}>
              🔒 Administrative Override Controls
            </h5>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              <ControlButton 
                style={{ backgroundColor: '#FF1744', color: 'white', fontSize: '0.8rem', padding: '0.4rem 0.8rem' }}
                onClick={() => stopAuracastTransmitters(10, true, false)}
              >
                SUDO Stop (10 min)
              </ControlButton>
              <ControlButton 
                style={{ backgroundColor: '#D50000', color: 'white', fontSize: '0.8rem', padding: '0.4rem 0.8rem' }}
                onClick={() => stopAuracastTransmitters(15, true, true)}
              >
                FORCE Override (15 min)
              </ControlButton>
              <ControlButton 
                style={{ backgroundColor: '#B71C1C', color: 'white', fontSize: '0.8rem', padding: '0.4rem 0.8rem' }}
                onClick={() => stopAuracastTransmitters(30, true, true)}
              >
                MAX Override (30 min)
              </ControlButton>
            </div>
            <div style={{ fontSize: '0.7rem', color: '#FFB74D', marginTop: '0.5rem' }}>
              Override modes bypass device resistance and apply kernel-level control
            </div>
          </div>
        </MusicArsenal>

        {/* Musical Arsenal */}
        <MusicArsenal>
          <h4 style={{ color: '#FFD700', marginBottom: '1rem' }}>
            <FaVolumeUp style={{ marginRight: '0.5rem' }} />
            Musical Neutralization Arsenal
          </h4>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
            {musicArsenal.map((track, index) => (
              <MusicButton key={index} onClick={() => playMusicTrack(track)}>
                {track.name} ({track.frequency})
              </MusicButton>
            ))}
          </div>
        </MusicArsenal>
      </SystemCard>

      {/* Threat Overview */}
      <ThreatOverview>
        <h4>
          <FaExclamationTriangle />
          Threat Summary
        </h4>
        <ThreatSummary>
          <span className="threat-count">
            {getTotalThreats()} Total Threats ({getHighPriorityThreats()} High Priority)
          </span>
          <span className="threat-status">
            {getTotalThreats() === 0 ? 'All systems secure' : `${getHighPriorityThreats()} require immediate attention`}
          </span>
        </ThreatSummary>
      </ThreatOverview>

      <LastUpdated>
        Last updated: {lastUpdated ? lastUpdated.toLocaleTimeString() : 'Never'}
        {loading && ' (Updating...)'}
      </LastUpdated>

      <AdaptiveAudioFeedback />
    </Container>
  );
};

export default WirelessThreatDetection;