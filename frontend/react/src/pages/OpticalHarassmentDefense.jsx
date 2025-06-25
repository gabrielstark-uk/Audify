import React, { useState, useEffect } from 'react';
import styled from 'styled-components';
import { FaEye, FaShieldAlt, FaBolt, FaRadiationAlt, FaCrosshairs, FaSignal } from 'react-icons/fa';
import { IoMdNuclear } from 'react-icons/io';
import { MdFlashOn, MdSecurity, MdWarning } from 'react-icons/md';
import axios from 'axios';

const Container = styled.div`
  min-height: 100vh;
  background: linear-gradient(135deg, #0a0a0a 0%, #1a0a0a 50%, #2a0a0a 100%);
  color: #fff;
  font-family: 'Roboto Mono', monospace;
  overflow-x: hidden;
`;

const Header = styled.div`
  text-align: center;
  padding: 2rem;
  background: linear-gradient(45deg, #ff0000, #ff4500, #ff6b00);
  background-size: 400% 400%;
  animation: gradientShift 3s ease infinite;
  
  @keyframes gradientShift {
    0%, 100% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
  }
`;

const Title = styled.h1`
  font-size: 3rem;
  margin: 0;
  text-shadow: 0 0 20px #ff0000;
  letter-spacing: 2px;
`;

const Subtitle = styled.p`
  font-size: 1.2rem;
  margin: 0.5rem 0 0 0;
  opacity: 0.9;
`;

const Dashboard = styled.div`
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  padding: 2rem;
  max-width: 1400px;
  margin: 0 auto;
`;

const StatusPanel = styled.div`
  background: rgba(255, 0, 0, 0.1);
  border: 2px solid #ff0000;
  border-radius: 15px;
  padding: 1.5rem;
  backdrop-filter: blur(10px);
  box-shadow: 0 0 30px rgba(255, 0, 0, 0.3);
`;

const PanelTitle = styled.h2`
  color: #ff0000;
  margin: 0 0 1rem 0;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1.5rem;
`;

const StatusGrid = styled.div`
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-top: 1rem;
`;

const StatusItem = styled.div`
  background: rgba(0, 0, 0, 0.5);
  padding: 1rem;
  border-radius: 8px;
  border: 1px solid #333;
  text-align: center;
`;

const StatusValue = styled.div`
  font-size: 2rem;
  font-weight: bold;
  color: ${props => props.critical ? '#ff0000' : '#00ff00'};
  margin-bottom: 0.5rem;
`;

const StatusLabel = styled.div`
  font-size: 0.9rem;
  color: #ccc;
`;

const ThreatsList = styled.div`
  max-height: 400px;
  overflow-y: auto;
  margin-top: 1rem;
`;

const ThreatItem = styled.div`
  background: rgba(255, 0, 0, 0.1);
  border: 1px solid #ff0000;
  border-radius: 8px;
  padding: 1rem;
  margin-bottom: 0.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
`;

const ThreatInfo = styled.div`
  flex: 1;
`;

const ThreatType = styled.div`
  color: #ff0000;
  font-weight: bold;
  font-size: 1.1rem;
  margin-bottom: 0.3rem;
`;

const ThreatDetails = styled.div`
  font-size: 0.9rem;
  color: #ccc;
`;

const ThreatStatus = styled.div`
  color: ${props => {
    switch(props.status) {
      case 'TARGETING_FOR_DESTRUCTION': return '#ffaa00';
      case 'IONOSPHERIC_BEAM_READY': return '#ff6600';
      case 'DESTRUCTION_IMMINENT': return '#ff0000';
      default: return '#00ff00';
    }
  }};
  font-weight: bold;
  text-align: center;
  animation: ${props => props.status === 'DESTRUCTION_IMMINENT' ? 'blink 0.5s infinite' : 'none'};
  
  @keyframes blink {
    0%, 50% { opacity: 1; }
    51%, 100% { opacity: 0.3; }
  }
`;

const DestructionLog = styled.div`
  max-height: 400px;
  overflow-y: auto;
  margin-top: 1rem;
`;

const LogEntry = styled.div`
  background: rgba(0, 255, 0, 0.1);
  border: 1px solid #00ff00;
  border-radius: 8px;
  padding: 1rem;
  margin-bottom: 0.5rem;
`;

const LogHeader = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
`;

const DeviceType = styled.div`
  color: #00ff00;
  font-weight: bold;
  text-transform: uppercase;
`;

const DestructionPower = styled.div`
  color: #ff6600;
  font-weight: bold;
`;

const LogDetails = styled.div`
  font-size: 0.9rem;
  color: #ccc;
  line-height: 1.4;
`;

const InjuryStatus = styled.div`
  color: #ff4444;
  font-weight: bold;
  margin-top: 0.3rem;
`;

const IonosphereStatus = styled.div`
  background: rgba(0, 100, 255, 0.1);
  border: 2px solid #0066ff;
  border-radius: 15px;
  padding: 1.5rem;
  margin-top: 2rem;
  grid-column: 1 / -1;
`;

const IonosphereGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin-top: 1rem;
`;

const IonosphereItem = styled.div`
  background: rgba(0, 0, 0, 0.5);
  padding: 1rem;
  border-radius: 8px;
  border: 1px solid #0066ff;
  text-align: center;
`;

const IonosphereValue = styled.div`
  font-size: 1.5rem;
  font-weight: bold;
  color: #00aaff;
  margin-bottom: 0.5rem;
`;

const IonosphereLabel = styled.div`
  font-size: 0.9rem;
  color: #ccc;
`;

const PowerDisplay = styled.div`
  background: linear-gradient(45deg, #ff0000, #ff4500);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  font-size: 2.5rem;
  font-weight: bold;
  text-align: center;
  margin: 1rem 0;
  text-shadow: 0 0 20px #ff0000;
  animation: powerPulse 2s ease-in-out infinite;
  
  @keyframes powerPulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
  }
`;

function OpticalHarassmentDefense() {
  const [systemStatus, setSystemStatus] = useState({
    system_active: true,
    total_threats_detected: 0,
    successful_destructions: 0,
    perpetrator_injuries: 0,
    destruction_success_rate: 0,
    injury_rate: 0,
    detection_range: '5.0km',
    max_destruction_power: '937,500W',
    ionosphere_frequency: '8.4MHz',
    device_breakdown: {},
    recent_activity: 0
  });

  const [activeThreats, setActiveThreats] = useState([]);
  const [destructionLog, setDestructionLog] = useState([]);
  const [ionosphereStatus, setIonosphereStatus] = useState({
    transmission_frequency: '8.4MHz',
    reflection_height: '250km',
    beam_focusing_efficiency: '95%',
    power_amplification_factor: '12.5x',
    active_carriers: ['2.4GHz', '5GHz', '6GHz', 'Sub-6GHz', 'mmWave'],
    ble_frequencies: ['2402MHz', '2426MHz', '2480MHz'],
    system_status: 'FULLY_OPERATIONAL',
    beam_ready: true
  });

  useEffect(() => {
    fetchSystemStatus();
    fetchActiveThreats();
    fetchDestructionLog();
    fetchIonosphereStatus();

    const interval = setInterval(() => {
      fetchSystemStatus();
      fetchActiveThreats();
      fetchDestructionLog();
    }, 2000);

    return () => clearInterval(interval);
  }, []);

  const fetchSystemStatus = async () => {
    try {
      const response = await axios.get('/api/optical-harassment/status');
      if (response.data.status === 'success') {
        setSystemStatus(response.data.data);
      }
    } catch (error) {
      console.error('Failed to fetch system status:', error);
    }
  };

  const fetchActiveThreats = async () => {
    try {
      const response = await axios.get('/api/optical-harassment/threats/active');
      if (response.data.status === 'success') {
        setActiveThreats(response.data.data.active_threats);
      }
    } catch (error) {
      console.error('Failed to fetch active threats:', error);
    }
  };

  const fetchDestructionLog = async () => {
    try {
      const response = await axios.get('/api/optical-harassment/destruction-log');
      if (response.data.status === 'success') {
        setDestructionLog(response.data.data.destruction_log);
      }
    } catch (error) {
      console.error('Failed to fetch destruction log:', error);
    }
  };

  const fetchIonosphereStatus = async () => {
    try {
      const response = await axios.get('/api/optical-harassment/ionosphere-status');
      if (response.data.status === 'success') {
        setIonosphereStatus(response.data.data);
      }
    } catch (error) {
      console.error('Failed to fetch ionosphere status:', error);
    }
  };

  const formatDeviceType = (type) => {
    return type.replace(/_/g, ' ').toUpperCase();
  };

  const formatLocation = (location) => {
    return `${location.x.toFixed(1)}m, ${location.y.toFixed(1)}m`;
  };

  const formatTimestamp = (timestamp) => {
    return new Date(timestamp).toLocaleTimeString();
  };

  return (
    <Container>
      <Header>
        <Title>
          <FaLaser /> OPTICAL HARASSMENT NEUTRALIZER <FaExplosion />
        </Title>
        <Subtitle>
          5KM Ionospheric Beaming • Device Explosion Technology • Perpetrator Injury System
        </Subtitle>
      </Header>

      <PowerDisplay>
        <FaBolt /> {systemStatus.max_destruction_power} DESTRUCTION POWER <FaBolt />
      </PowerDisplay>

      <Dashboard>
        <StatusPanel>
          <PanelTitle>
            <FaShieldAlt /> System Status
          </PanelTitle>
          <StatusGrid>
            <StatusItem>
              <StatusValue critical={systemStatus.total_threats_detected > 50}>
                {systemStatus.total_threats_detected}
              </StatusValue>
              <StatusLabel>Threats Detected</StatusLabel>
            </StatusItem>
            <StatusItem>
              <StatusValue critical={false}>
                {systemStatus.successful_destructions}
              </StatusValue>
              <StatusLabel>Devices Destroyed</StatusLabel>
            </StatusItem>
            <StatusItem>
              <StatusValue critical={true}>
                {systemStatus.perpetrator_injuries}
              </StatusValue>
              <StatusLabel>Perpetrator Injuries</StatusLabel>
            </StatusItem>
            <StatusItem>
              <StatusValue critical={false}>
                {systemStatus.destruction_success_rate.toFixed(1)}%
              </StatusValue>
              <StatusLabel>Success Rate</StatusLabel>
            </StatusItem>
          </StatusGrid>
        </StatusPanel>

        <StatusPanel>
          <PanelTitle>
            <FaCrosshairs /> Active Threats
          </PanelTitle>
          <ThreatsList>
            {activeThreats.length === 0 ? (
              <div style={{ textAlign: 'center', color: '#00ff00', padding: '2rem' }}>
                <FaShieldAlt style={{ fontSize: '3rem', marginBottom: '1rem' }} />
                <div>No optical harassment devices detected</div>
                <div style={{ fontSize: '0.9rem', marginTop: '0.5rem' }}>
                  5km radius secured by ionospheric beaming
                </div>
              </div>
            ) : (
              activeThreats.map(threat => (
                <ThreatItem key={threat.id}>
                  <ThreatInfo>
                    <ThreatType>
                      <FaLaser /> {formatDeviceType(threat.type)}
                    </ThreatType>
                    <ThreatDetails>
                      Location: {formatLocation(threat.location)} | 
                      Distance: {threat.distance.toFixed(1)}m | 
                      Power: {threat.power_level?.toFixed(1) || threat.frequency || threat.intensity || 'Unknown'}
                      {threat.wavelength && ` | ${threat.wavelength}nm`}
                    </ThreatDetails>
                  </ThreatInfo>
                  <ThreatStatus status={threat.status}>
                    {threat.status.replace(/_/g, ' ')}
                  </ThreatStatus>
                </ThreatItem>
              ))
            )}
          </ThreatsList>
        </StatusPanel>

        <StatusPanel>
          <PanelTitle>
            <FaExplosion /> Recent Destructions
          </PanelTitle>
          <DestructionLog>
            {destructionLog.length === 0 ? (
              <div style={{ textAlign: 'center', color: '#ccc', padding: '2rem' }}>
                No recent destructions
              </div>
            ) : (
              destructionLog.map(entry => (
                <LogEntry key={entry.id}>
                  <LogHeader>
                    <DeviceType>
                      <IoMdNuclear /> {formatDeviceType(entry.device_type)}
                    </DeviceType>
                    <DestructionPower>
                      {(entry.destruction_power / 1000).toFixed(0)}kW
                    </DestructionPower>
                  </LogHeader>
                  <LogDetails>
                    Location: {formatLocation(entry.location)} | 
                    Method: {entry.explosion_method.replace(/_/g, ' ')} | 
                    Time: {formatTimestamp(entry.timestamp)}
                  </LogDetails>
                  {entry.perpetrator_injured && (
                    <InjuryStatus>
                      <MdWarning /> PERPETRATOR INJURED: {entry.injury_type?.replace(/_/g, ' ').toUpperCase()}
                    </InjuryStatus>
                  )}
                </LogEntry>
              ))
            )}
          </DestructionLog>
        </StatusPanel>

        <StatusPanel>
          <PanelTitle>
            <MdSecurity /> Device Signatures
          </PanelTitle>
          <StatusGrid>
            <StatusItem>
              <StatusValue critical={true}>
                {Object.values(systemStatus.device_breakdown).reduce((a, b) => a + b, 0)}
              </StatusValue>
              <StatusLabel>Total Device Types</StatusLabel>
            </StatusItem>
            <StatusItem>
              <StatusValue critical={false}>
                {systemStatus.recent_activity}
              </StatusValue>
              <StatusLabel>Recent Activity</StatusLabel>
            </StatusItem>
            <StatusItem>
              <StatusValue critical={false}>
                {systemStatus.detection_range}
              </StatusValue>
              <StatusLabel>Detection Range</StatusLabel>
            </StatusItem>
            <StatusItem>
              <StatusValue critical={true}>
                {systemStatus.injury_rate.toFixed(1)}%
              </StatusValue>
              <StatusLabel>Injury Rate</StatusLabel>
            </StatusItem>
          </StatusGrid>
        </StatusPanel>

        <IonosphereStatus>
          <PanelTitle>
            <FaSignal /> Ionospheric Beaming System
          </PanelTitle>
          <IonosphereGrid>
            <IonosphereItem>
              <IonosphereValue>{ionosphereStatus.transmission_frequency}</IonosphereValue>
              <IonosphereLabel>Transmission Frequency</IonosphereLabel>
            </IonosphereItem>
            <IonosphereItem>
              <IonosphereValue>{ionosphereStatus.reflection_height}</IonosphereValue>
              <IonosphereLabel>Reflection Height</IonosphereLabel>
            </IonosphereItem>
            <IonosphereItem>
              <IonosphereValue>{ionosphereStatus.beam_focusing_efficiency}</IonosphereValue>
              <IonosphereLabel>Beam Focus Efficiency</IonosphereLabel>
            </IonosphereItem>
            <IonosphereItem>
              <IonosphereValue>{ionosphereStatus.power_amplification_factor}</IonosphereValue>
              <IonosphereLabel>Power Amplification</IonosphereLabel>
            </IonosphereItem>
            <IonosphereItem>
              <IonosphereValue>
                <MdFlashOn style={{ color: ionosphereStatus.beam_ready ? '#00ff00' : '#ff0000' }} />
              </IonosphereValue>
              <IonosphereLabel>Beam Ready Status</IonosphereLabel>
            </IonosphereItem>
            <IonosphereItem>
              <IonosphereValue style={{ color: '#00ff00' }}>ACTIVE</IonosphereValue>
              <IonosphereLabel>System Status</IonosphereLabel>
            </IonosphereItem>
          </IonosphereGrid>
        </IonosphereStatus>
      </Dashboard>
    </Container>
  );
}

export default OpticalHarassmentDefense;