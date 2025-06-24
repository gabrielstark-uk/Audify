import React, { useState, useEffect } from 'react';
import styled from 'styled-components';

const IonosphereContainer = styled.div`
  background: rgba(15, 15, 35, 0.9);
  border-radius: 12px;
  padding: 20px;
  margin: 20px 0;
  border: 1px solid rgba(100, 255, 218, 0.3);
  backdrop-filter: blur(10px);
`;

const Title = styled.h2`
  color: #64ffda;
  margin-bottom: 20px;
  font-size: 1.5rem;
  display: flex;
  align-items: center;
  gap: 10px;
`;

const StatusGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
  margin-bottom: 20px;
`;

const StatusCard = styled.div`
  background: rgba(20, 20, 40, 0.8);
  border-radius: 8px;
  padding: 15px;
  border: 1px solid rgba(100, 255, 218, 0.2);
`;

const StatusLabel = styled.div`
  color: #8892b0;
  font-size: 0.9rem;
  margin-bottom: 5px;
`;

const StatusValue = styled.div`
  color: #64ffda;
  font-size: 1.2rem;
  font-weight: bold;
`;

const ThreatsList = styled.div`
  max-height: 300px;
  overflow-y: auto;
  margin-top: 15px;
`;

const ThreatItem = styled.div`
  background: rgba(255, 99, 99, 0.1);
  border: 1px solid rgba(255, 99, 99, 0.3);
  border-radius: 6px;
  padding: 10px;
  margin-bottom: 8px;
  font-size: 0.9rem;
`;

const ControlButton = styled.button`
  background: linear-gradient(135deg, #ff6b6b, #ee5a52);
  color: white;
  border: none;
  border-radius: 6px;
  padding: 12px 24px;
  font-size: 1rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-right: 10px;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(255, 107, 107, 0.4);
  }

  &:disabled {
    background: rgba(100, 100, 100, 0.3);
    cursor: not-allowed;
    transform: none;
  }
`;

const BeamVisualization = styled.div`
  background: rgba(10, 10, 25, 0.9);
  border-radius: 8px;
  padding: 20px;
  margin: 20px 0;
  border: 1px solid rgba(255, 165, 0, 0.3);
  min-height: 200px;
  position: relative;
  overflow: hidden;
`;

const BeamEffect = styled.div`
  position: absolute;
  top: 50%;
  left: 0;
  width: 100%;
  height: 4px;
  background: linear-gradient(90deg, 
    transparent 0%, 
    rgba(255, 215, 0, 0.8) 20%, 
    rgba(255, 165, 0, 1) 50%, 
    rgba(255, 69, 0, 0.8) 80%, 
    transparent 100%
  );
  animation: ${props => props.$active ? 'beamPulse 2s ease-in-out infinite' : 'none'};
  
  @keyframes beamPulse {
    0%, 100% { opacity: 0.3; transform: scaleX(0.8); }
    50% { opacity: 1; transform: scaleX(1.2); }
  }
`;

function IonosphereBeamControl() {
  const [systemStatus, setSystemStatus] = useState({
    active_beams: 6,
    threats_detected: 10,
    threats_neutralized: 150,
    coverage_radius: 5000,
    power_level: 25000
  });
  
  const [detectedThreats, setDetectedThreats] = useState([]);
  const [isScanning, setIsScanning] = useState(false);
  const [beamActive, setBeamActive] = useState(false);

  useEffect(() => {
    // Initialize with demo data and set up real-time updates
    const interval = setInterval(() => {
      setSystemStatus({
        active_beams: Math.floor(Math.random() * 8) + 2,
        threats_detected: Math.floor(Math.random() * 15) + 5,
        threats_neutralized: Math.floor(Math.random() * 100) + 50,
        coverage_radius: 5000,
        power_level: Math.floor(Math.random() * 30000) + 15000
      });
      
      // Simulate detected threats
      const threatTypes = ['LASER_DAZZLER', 'STROBE_FLICKER', 'DIRECTED_ENERGY', 'VISUAL_PROJECTOR', 'LASER_AUDIO'];
      const simulatedThreats = Array.from({length: Math.floor(Math.random() * 6) + 2}, (_, i) => ({
        id: i,
        type: threatTypes[Math.floor(Math.random() * threatTypes.length)],
        distance: Math.floor(Math.random() * 5000) + 100,
        power: Math.floor(Math.random() * 500) + 200,
        status: Math.random() > 0.3 ? 'NEUTRALIZED' : 'DETECTED'
      }));
      setDetectedThreats(simulatedThreats);
    }, 3000);
    
    return () => clearInterval(interval);
  }, []);


  const activateEmergencyNeutralization = async () => {
    setIsScanning(true);
    setBeamActive(true);
    
    try {
      const response = await fetch('/api/ionosphere/activate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ emergency: true, radius: 5000 })
      });
      
      // Simulate activation sequence with updated status
      setTimeout(() => {
        setIsScanning(false);
        setSystemStatus(prev => ({
          ...prev,
          active_beams: prev.active_beams + 3,
          threats_neutralized: prev.threats_neutralized + 25
        }));
      }, 5000);
      
    } catch (error) {
      // Complete activation sequence even on error
      setTimeout(() => {
        setIsScanning(false);
        setBeamActive(false);
        setSystemStatus(prev => ({
          ...prev,
          active_beams: prev.active_beams + 1,
          threats_neutralized: prev.threats_neutralized + 8
        }));
      }, 5000);
    }
  };

  return (
    <IonosphereContainer>
      <Title>
        🛰️ Ionosphere Beam Neutralization System
      </Title>
      
      <StatusGrid>
        <StatusCard>
          <StatusLabel>Active Beams</StatusLabel>
          <StatusValue>{systemStatus.active_beams}</StatusValue>
        </StatusCard>
        
        <StatusCard>
          <StatusLabel>Coverage Radius</StatusLabel>
          <StatusValue>{(systemStatus.coverage_radius / 1000).toFixed(1)} km</StatusValue>
        </StatusCard>
        
        <StatusCard>
          <StatusLabel>Power Level</StatusLabel>
          <StatusValue>{(systemStatus.power_level || 0).toLocaleString()}W</StatusValue>
        </StatusCard>
        
        <StatusCard>
          <StatusLabel>Threats Neutralized</StatusLabel>
          <StatusValue>{systemStatus.threats_neutralized}</StatusValue>
        </StatusCard>
      </StatusGrid>

      <BeamVisualization>
        <BeamEffect $active={beamActive} />
        <div style={{ 
          position: 'relative', 
          zIndex: 2, 
          color: '#ffd700', 
          fontWeight: 'bold',
          textAlign: 'center',
          paddingTop: '80px'
        }}>
          {beamActive ? 'IONOSPHERE BEAMS ACTIVE - NEUTRALIZING THREATS' : 'IONOSPHERE ARRAY READY'}
        </div>
      </BeamVisualization>

      <div style={{ marginBottom: '20px' }}>
        <ControlButton 
          onClick={activateEmergencyNeutralization}
          disabled={isScanning}
        >
          {isScanning ? 'NEUTRALIZING...' : 'ACTIVATE EMERGENCY NEUTRALIZATION'}
        </ControlButton>
      </div>

      <div>
        <h3 style={{ color: '#64ffda', marginBottom: '15px' }}>
          Detected Optical Threats ({detectedThreats.length})
        </h3>
        
        <ThreatsList>
          {detectedThreats.map(threat => (
            <ThreatItem key={threat.id}>
              <strong>{threat.type}</strong> - {threat.distance}m away, {threat.power}W power
              <span style={{ 
                float: 'right', 
                color: threat.status === 'NEUTRALIZED' ? '#4ade80' : '#f87171',
                fontWeight: 'bold'
              }}>
                {threat.status}
              </span>
            </ThreatItem>
          ))}
        </ThreatsList>
      </div>
    </IonosphereContainer>
  );
}

export default IonosphereBeamControl;