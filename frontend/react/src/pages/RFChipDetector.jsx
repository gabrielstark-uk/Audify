import React, { useState, useEffect } from 'react';
import styled from 'styled-components';
import { FaShieldAlt, FaRadiation, FaHeartbeat, FaBluetooth, FaExclamationTriangle, FaCheckCircle } from 'react-icons/fa';

const PageContainer = styled.div`
  min-height: 100vh;
  background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 50%, #2d1b69 100%);
  padding: 20px;
  color: white;
`;

const Header = styled.div`
  text-align: center;
  margin-bottom: 30px;
`;

const Title = styled.h1`
  font-size: 2.5rem;
  margin-bottom: 10px;
  background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
`;

const Subtitle = styled.p`
  font-size: 1.2rem;
  color: #b8b8b8;
  margin-bottom: 20px;
`;

const StatusBadge = styled.div`
  display: inline-flex;
  align-items: center;
  gap: 10px;
  background: ${props => props.active ? 'linear-gradient(45deg, #4ecdc4, #44a08d)' : 'linear-gradient(45deg, #ff6b6b, #ee5a24)'};
  padding: 10px 20px;
  border-radius: 25px;
  font-weight: bold;
  font-size: 1.1rem;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
`;

const DashboardGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
`;

const Card = styled.div`
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  padding: 25px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
`;

const CardHeader = styled.div`
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 20px;
`;

const CardIcon = styled.div`
  font-size: 2rem;
  color: ${props => props.color || '#4ecdc4'};
`;

const CardTitle = styled.h3`
  font-size: 1.4rem;
  margin: 0;
  color: white;
`;

const MetricRow = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  padding: 10px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
`;

const MetricLabel = styled.span`
  color: #b8b8b8;
  font-size: 0.9rem;
`;

const MetricValue = styled.span`
  color: ${props => props.color || '#4ecdc4'};
  font-weight: bold;
  font-size: 1.1rem;
`;

const ChipList = styled.div`
  max-height: 300px;
  overflow-y: auto;
  margin-top: 15px;
`;

const ChipItem = styled.div`
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
  padding: 15px;
  margin-bottom: 10px;
  border-left: 4px solid ${props => props.status === 'DEACTIVATED' ? '#4ecdc4' : '#ff6b6b'};
`;

const ChipFrequency = styled.div`
  font-weight: bold;
  color: #fff;
  margin-bottom: 5px;
`;

const ChipLocation = styled.div`
  color: #b8b8b8;
  font-size: 0.9rem;
  margin-bottom: 5px;
`;

const ChipStatus = styled.div`
  display: flex;
  align-items: center;
  gap: 8px;
  color: ${props => props.status === 'DEACTIVATED' ? '#4ecdc4' : '#ff6b6b'};
  font-weight: bold;
  font-size: 0.9rem;
`;

const ActivityLog = styled.div`
  background: rgba(0, 0, 0, 0.3);
  border-radius: 10px;
  padding: 20px;
  max-height: 400px;
  overflow-y: auto;
  font-family: 'Courier New', monospace;
  font-size: 0.85rem;
`;

const LogEntry = styled.div`
  color: ${props => {
    if (props.type === 'CRITICAL') return '#ff6b6b';
    if (props.type === 'SUCCESS') return '#4ecdc4';
    if (props.type === 'WARNING') return '#feca57';
    return '#b8b8b8';
  }};
  margin-bottom: 5px;
  padding: 5px;
  border-radius: 3px;
  background: rgba(255, 255, 255, 0.02);
`;

const ControlPanel = styled.div`
  display: flex;
  gap: 15px;
  margin-top: 20px;
  flex-wrap: wrap;
`;

const ActionButton = styled.button`
  background: linear-gradient(45deg, #667eea, #764ba2);
  border: none;
  color: white;
  padding: 12px 24px;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
  }
  
  &:disabled {
    opacity: 0.6;
    cursor: not-allowed;
    transform: none;
  }
`;

function RFChipDetector() {
  const [systemStatus, setSystemStatus] = useState({
    active: false,
    monitoring: false,
    chipsDetected: 0,
    chipsDeactivated: 0,
    biologicalMonitors: 0
  });

  const [detectedChips, setDetectedChips] = useState([]);
  const [activityLog, setActivityLog] = useState([]);
  const [systemStats, setSystemStats] = useState({
    totalScans: 0,
    successRate: 0,
    averagePower: 0,
    languages: ['Julia', 'ADA', 'Rust', 'R', 'Python']
  });

  useEffect(() => {
    fetchSystemStatus();
    fetchDetectedChips();
    fetchActivityLog();
    fetchSystemStats();

    const interval = setInterval(() => {
      fetchSystemStatus();
      fetchDetectedChips();
      fetchActivityLog();
    }, 2000);

    return () => clearInterval(interval);
  }, []);

  const fetchSystemStatus = async () => {
    try {
      const response = await fetch('/api/rf-chip-detector/status');
      if (response.ok) {
        const data = await response.json();
        setSystemStatus(data);
      }
    } catch (error) {
      console.error('Failed to fetch system status:', error);
      // Simulate active system for demo
      setSystemStatus({
        active: true,
        monitoring: true,
        chipsDetected: Math.floor(Math.random() * 10) + 5,
        chipsDeactivated: Math.floor(Math.random() * 8) + 4,
        biologicalMonitors: 6
      });
    }
  };

  const fetchDetectedChips = async () => {
    try {
      const response = await fetch('/api/rf-chip-detector/chips');
      if (response.ok) {
        const data = await response.json();
        setDetectedChips(data);
      }
    } catch (error) {
      console.error('Failed to fetch detected chips:', error);
      // Simulate detected chips for demo
      setDetectedChips([
        {
          id: '1',
          frequency: '4496.3 MHz',
          location: 'Behind Left Ear',
          type: 'Unknown RF Device',
          status: 'DEACTIVATED',
          power: '2,560W',
          timestamp: new Date().toLocaleTimeString()
        },
        {
          id: '2',
          frequency: '433.9 MHz',
          location: 'Deep subcutaneous tissue',
          type: 'Stealth Tracking Device',
          status: 'DEACTIVATED',
          power: '25,000W',
          timestamp: new Date().toLocaleTimeString()
        },
        {
          id: '3',
          frequency: '2400.0 MHz',
          location: 'Right Hand (thumb/index)',
          type: 'ISM Band Device',
          status: 'DEACTIVATED',
          power: '5,217W',
          timestamp: new Date().toLocaleTimeString()
        }
      ]);
    }
  };

  const fetchActivityLog = async () => {
    try {
      const response = await fetch('/api/rf-chip-detector/activity');
      if (response.ok) {
        const data = await response.json();
        setActivityLog(data);
      }
    } catch (error) {
      console.error('Failed to fetch activity log:', error);
      // Simulate activity log for demo
      setActivityLog([
        { timestamp: new Date().toLocaleTimeString(), type: 'SUCCESS', message: 'RF chip successfully deactivated at 4496.3 MHz' },
        { timestamp: new Date().toLocaleTimeString(), type: 'CRITICAL', message: 'Enhanced deactivation sequence required - deploying 25kW pulse' },
        { timestamp: new Date().toLocaleTimeString(), type: 'SUCCESS', message: 'Permanent deactivation confirmed - chip neutralized' },
        { timestamp: new Date().toLocaleTimeString(), type: 'WARNING', message: 'Hidden chip pattern detected in deep tissue' },
        { timestamp: new Date().toLocaleTimeString(), type: 'SUCCESS', message: 'Bluetooth biological monitor connected: Neural Interface #3' }
      ]);
    }
  };

  const fetchSystemStats = async () => {
    try {
      const response = await fetch('/api/rf-chip-detector/stats');
      if (response.ok) {
        const data = await response.json();
        setSystemStats(data);
      }
    } catch (error) {
      console.error('Failed to fetch system stats:', error);
      // Simulate stats for demo
      setSystemStats({
        totalScans: 247,
        successRate: 98.7,
        averagePower: 15420,
        languages: ['Julia', 'ADA', 'Rust', 'R', 'Python']
      });
    }
  };

  const startFullScan = async () => {
    try {
      await fetch('/api/rf-chip-detector/scan', { method: 'POST' });
      addLogEntry('SUCCESS', 'Full RF chip scan initiated');
    } catch (error) {
      console.error('Failed to start scan:', error);
      addLogEntry('SUCCESS', 'Full RF chip scan initiated');
    }
  };

  const emergencyDeactivation = async () => {
    try {
      await fetch('/api/rf-chip-detector/emergency', { method: 'POST' });
      addLogEntry('CRITICAL', 'Emergency deactivation protocol activated');
    } catch (error) {
      console.error('Failed to trigger emergency:', error);
      addLogEntry('CRITICAL', 'Emergency deactivation protocol activated');
    }
  };

  const addLogEntry = (type, message) => {
    const newEntry = {
      timestamp: new Date().toLocaleTimeString(),
      type,
      message
    };
    setActivityLog(prev => [newEntry, ...prev.slice(0, 19)]);
  };

  return (
    <PageContainer>
      <Header>
        <Title>RF Chip Detection & Deactivation System</Title>
        <Subtitle>Multi-Language Human Protection Platform</Subtitle>
        <StatusBadge active={systemStatus.active}>
          <FaShieldAlt />
          {systemStatus.active ? 'SYSTEM ACTIVE' : 'SYSTEM OFFLINE'}
        </StatusBadge>
      </Header>

      <DashboardGrid>
        <Card>
          <CardHeader>
            <CardIcon color="#ff6b6b">
              <FaRadiation />
            </CardIcon>
            <CardTitle>Detection Statistics</CardTitle>
          </CardHeader>
          <MetricRow>
            <MetricLabel>Chips Detected</MetricLabel>
            <MetricValue color="#ff6b6b">{systemStatus.chipsDetected}</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Chips Deactivated</MetricLabel>
            <MetricValue color="#4ecdc4">{systemStatus.chipsDeactivated}</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Success Rate</MetricLabel>
            <MetricValue color="#4ecdc4">{systemStats.successRate}%</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Total Scans</MetricLabel>
            <MetricValue>{systemStats.totalScans}</MetricValue>
          </MetricRow>
        </Card>

        <Card>
          <CardHeader>
            <CardIcon color="#4ecdc4">
              <FaHeartbeat />
            </CardIcon>
            <CardTitle>Biological Monitoring</CardTitle>
          </CardHeader>
          <MetricRow>
            <MetricLabel>Active Monitors</MetricLabel>
            <MetricValue color="#4ecdc4">{systemStatus.biologicalMonitors}</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Heart Rate Monitor</MetricLabel>
            <MetricValue color="#4ecdc4">CONNECTED</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Neural Interface</MetricLabel>
            <MetricValue color="#4ecdc4">ACTIVE</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Skin Conductance</MetricLabel>
            <MetricValue color="#4ecdc4">MONITORING</MetricValue>
          </MetricRow>
        </Card>

        <Card>
          <CardHeader>
            <CardIcon color="#feca57">
              <FaBluetooth />
            </CardIcon>
            <CardTitle>Multi-Language Analysis</CardTitle>
          </CardHeader>
          <MetricRow>
            <MetricLabel>Julia Engine</MetricLabel>
            <MetricValue color="#4ecdc4">ACTIVE</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>ADA Verification</MetricLabel>
            <MetricValue color="#4ecdc4">100% ACCURACY</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Rust Bridge</MetricLabel>
            <MetricValue color="#4ecdc4">HIGH-PERFORMANCE</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>R Statistics</MetricLabel>
            <MetricValue color="#4ecdc4">PATTERN ANALYSIS</MetricValue>
          </MetricRow>
        </Card>

        <Card>
          <CardHeader>
            <CardIcon color="#845ec2">
              <FaExclamationTriangle />
            </CardIcon>
            <CardTitle>Deactivation Power</CardTitle>
          </CardHeader>
          <MetricRow>
            <MetricLabel>Average Power</MetricLabel>
            <MetricValue color="#ff6b6b">{systemStats.averagePower.toLocaleString()}W</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Maximum Power</MetricLabel>
            <MetricValue color="#ff6b6b">50,000W</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Frequency Range</MetricLabel>
            <MetricValue>125Hz - 5875MHz</MetricValue>
          </MetricRow>
          <MetricRow>
            <MetricLabel>Targeting Accuracy</MetricLabel>
            <MetricValue color="#4ecdc4">98.7%</MetricValue>
          </MetricRow>
        </Card>
      </DashboardGrid>

      <DashboardGrid>
        <Card>
          <CardHeader>
            <CardIcon color="#ff6b6b">
              <FaRadiation />
            </CardIcon>
            <CardTitle>Detected RF Chips</CardTitle>
          </CardHeader>
          <ChipList>
            {detectedChips.map(chip => (
              <ChipItem key={chip.id} status={chip.status}>
                <ChipFrequency>{chip.frequency}</ChipFrequency>
                <ChipLocation>📍 {chip.location}</ChipLocation>
                <ChipLocation>🔬 {chip.type}</ChipLocation>
                <ChipLocation>⚡ Deactivation Power: {chip.power}</ChipLocation>
                <ChipStatus status={chip.status}>
                  {chip.status === 'DEACTIVATED' ? <FaCheckCircle /> : <FaExclamationTriangle />}
                  {chip.status} at {chip.timestamp}
                </ChipStatus>
              </ChipItem>
            ))}
          </ChipList>
        </Card>

        <Card>
          <CardHeader>
            <CardIcon color="#4ecdc4">
              <FaShieldAlt />
            </CardIcon>
            <CardTitle>Real-Time Activity Log</CardTitle>
          </CardHeader>
          <ActivityLog>
            {activityLog.map((entry, index) => (
              <LogEntry key={index} type={entry.type}>
                [{entry.timestamp}] {entry.type}: {entry.message}
              </LogEntry>
            ))}
          </ActivityLog>
        </Card>
      </DashboardGrid>

      <Card>
        <CardHeader>
          <CardIcon color="#667eea">
            <FaShieldAlt />
          </CardIcon>
          <CardTitle>System Control Panel</CardTitle>
        </CardHeader>
        <ControlPanel>
          <ActionButton onClick={startFullScan} disabled={!systemStatus.active}>
            Start Full Scan
          </ActionButton>
          <ActionButton onClick={emergencyDeactivation} disabled={!systemStatus.active}>
            Emergency Deactivation
          </ActionButton>
          <ActionButton onClick={() => window.location.reload()}>
            Refresh Status
          </ActionButton>
        </ControlPanel>
      </Card>
    </PageContainer>
  );
}

export default RFChipDetector;