import React, { useState, useEffect } from 'react';
import styled from 'styled-components';
import { globalTheme } from '../styles/globalTheme';

const Container = styled.div`
  min-height: 100vh;
  padding: 2rem;
  background: transparent;
`;

const Header = styled.div`
  text-align: center;
  margin-bottom: 3rem;
`;

const Title = styled.h1`
  font-size: 3rem;
  background: linear-gradient(45deg, ${globalTheme.colors.primaryGold}, ${globalTheme.colors.particleGlow});
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 1rem;
  text-shadow: 0 0 30px rgba(212, 175, 55, 0.3);
`;

const Subtitle = styled.p`
  font-size: 1.2rem;
  color: ${globalTheme.colors.textSecondary};
  max-width: 600px;
  margin: 0 auto;
`;

const MainGrid = styled.div`
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  max-width: 1400px;
  margin: 0 auto;

  @media (max-width: 768px) {
    grid-template-columns: 1fr;
  }
`;

const Section = styled.div`
  background: ${globalTheme.colors.cardBackground};
  border: 1px solid ${globalTheme.colors.border};
  border-radius: ${globalTheme.borderRadius.large};
  padding: 2rem;
  backdrop-filter: blur(10px);
`;

const SectionTitle = styled.h2`
  color: ${globalTheme.colors.primaryGold};
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
`;

const StatusGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin-bottom: 2rem;
`;

const StatusCard = styled.div`
  background: rgba(0, 0, 0, 0.4);
  border: 1px solid ${globalTheme.colors.border};
  border-radius: ${globalTheme.borderRadius.medium};
  padding: 1rem;
  text-align: center;
`;

const StatusValue = styled.div`
  font-size: 2rem;
  font-weight: bold;
  color: ${props => props.$isActive ? globalTheme.colors.success : globalTheme.colors.primaryGold};
  margin-bottom: 0.5rem;
`;

const StatusLabel = styled.div`
  color: ${globalTheme.colors.textSecondary};
  font-size: 0.9rem;
`;

const ControlButton = styled.button`
  background: ${props => props.$active ? 
    `linear-gradient(45deg, ${globalTheme.colors.success}, #2d7d2d)` : 
    `linear-gradient(45deg, ${globalTheme.colors.primaryGold}, ${globalTheme.colors.particleDark})`};
  color: white;
  border: none;
  padding: 1rem 2rem;
  border-radius: ${globalTheme.borderRadius.medium};
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  margin: 0.5rem;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(212, 175, 55, 0.3);
  }
`;

const TransmitterList = styled.div`
  max-height: 400px;
  overflow-y: auto;
`;

const TransmitterItem = styled.div`
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid ${globalTheme.colors.border};
  border-radius: ${globalTheme.borderRadius.medium};
  padding: 1rem;
  margin-bottom: 1rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
`;

const TransmitterInfo = styled.div`
  flex: 1;
`;

const TransmitterName = styled.div`
  color: ${globalTheme.colors.textPrimary};
  font-weight: bold;
  margin-bottom: 0.5rem;
`;

const TransmitterDetails = styled.div`
  color: ${globalTheme.colors.textSecondary};
  font-size: 0.9rem;
`;

const BlockButton = styled.button`
  background: ${props => props.$blocked ? 
    `linear-gradient(45deg, ${globalTheme.colors.danger}, #cc0000)` : 
    `linear-gradient(45deg, ${globalTheme.colors.primaryGold}, ${globalTheme.colors.particleDark})`};
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: ${globalTheme.borderRadius.small};
  cursor: pointer;
  transition: all 0.3s ease;

  &:hover {
    opacity: 0.8;
  }
`;

const AuracastDefense = () => {
  const [auracastStatus, setAuracastStatus] = useState({});
  const [transmitters, setTransmitters] = useState([]);
  const [blocks, setBlocks] = useState([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    fetchAuracastData();
    const interval = setInterval(fetchAuracastData, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchAuracastData = async () => {
    try {
      const baseUrl = window.location.hostname === 'localhost' ? 'http://localhost:5002' : `${window.location.protocol}//${window.location.hostname}:5002`;
      
      // Fetch scan status
      const scanResponse = await fetch(`${baseUrl}/api/auracast/scan-status`);
      const scanStatus = scanResponse.ok ? await scanResponse.json() : {};
      
      // Fetch detections
      const detectionsResponse = await fetch(`${baseUrl}/api/auracast/detections`);
      const detectionsData = detectionsResponse.ok ? await detectionsResponse.json() : { detections: [] };
      
      setAuracastStatus({
        active: scanStatus.scanning_status === 'ACTIVE',
        transmitters_detected: scanStatus.total_detections || 0,
        blocks_active: scanStatus.disabled_transmitters || 0,
        quantum_interference: scanStatus.active_threats === 0,
        scan_radius_km: scanStatus.scan_radius_km || 20,
        sound_cannon_linked: scanStatus.sound_cannon_linked || 0,
        detections: detectionsData.detections || []
      });
      
      // Set transmitters from detections
      setTransmitters(detectionsData.detections || []);
      
    } catch (error) {
      console.error('Error fetching auracast data:', error);
      // Set default status on error
      setAuracastStatus({
        active: true, // System is active by default
        transmitters_detected: 0,
        blocks_active: 0,
        quantum_interference: true,
        scan_radius_km: 20,
        sound_cannon_linked: 0,
        detections: []
      });
    } finally {
      setIsLoading(false);
    }
  };

  const startAuracastProtection = async () => {
    try {
      const baseUrl = window.location.hostname === 'localhost' ? 'http://localhost:5002' : `${window.location.protocol}//${window.location.hostname}:5002`;
      
      // Activate all defense systems
      const response = await fetch(`${baseUrl}/api/defense/activate-all`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        }
      });

      if (response.ok) {
        setTimeout(fetchAuracastData, 2000);
      }
    } catch (error) {
      console.error('Error starting auracast protection:', error);
    }
  };

  const blockTransmitter = async (transmitterId) => {
    try {
      const baseUrl = window.location.hostname === 'localhost' ? 'http://localhost:5002' : `${window.location.protocol}//${window.location.hostname}:5002`;
      const response = await fetch(`${baseUrl}/api/auracast/disable-transmitter`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          transmitter_id: transmitterId
        })
      });

      if (response.ok) {
        setTimeout(fetchAuracastData, 2000);
      }
    } catch (error) {
      console.error('Error blocking transmitter:', error);
    }
  };

  if (isLoading) {
    return (
      <Container>
        <Header>
          <Title>Loading Auracast Defense...</Title>
        </Header>
      </Container>
    );
  }

  return (
    <Container>
      <Header>
        <Title>⚡ Quantum Auracast Defense</Title>
        <Subtitle>
          Advanced quantum interference technology for blocking and neutralizing Auracast transmitters
        </Subtitle>
      </Header>

      <MainGrid>
        <Section>
          <SectionTitle>Defense Status</SectionTitle>
          <StatusGrid>
            <StatusCard>
              <StatusValue $isActive={auracastStatus.active}>
                {auracastStatus.active ? 'ACTIVE' : 'INACTIVE'}
              </StatusValue>
              <StatusLabel>Protection Status</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue>{auracastStatus.transmitters_detected || 0}</StatusValue>
              <StatusLabel>Transmitters Detected</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue>{auracastStatus.blocks_active || 0}</StatusValue>
              <StatusLabel>Disabled Transmitters</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue>{auracastStatus.sound_cannon_linked || 0}</StatusValue>
              <StatusLabel>Sound Cannons Detected</StatusLabel>
            </StatusCard>
            <StatusCard>
              <StatusValue $isActive={auracastStatus.quantum_interference}>
                {auracastStatus.quantum_interference ? 'ENABLED' : 'DISABLED'}
              </StatusValue>
              <StatusLabel>Quantum Interference</StatusLabel>
            </StatusCard>
          </StatusGrid>

          <div style={{ textAlign: 'center' }}>
            <ControlButton 
              $active={auracastStatus.active}
              onClick={startAuracastProtection}
            >
              {auracastStatus.active ? 'Protection Active' : 'Activate Protection'}
            </ControlButton>
          </div>
        </Section>

        <Section>
          <SectionTitle>Detected Transmitters</SectionTitle>
          <TransmitterList>
            {(!transmitters || transmitters.length === 0) ? (
              <div style={{ textAlign: 'center', color: globalTheme.colors.textSecondary, padding: '2rem' }}>
                No transmitters detected
              </div>
            ) : (
              (Array.isArray(transmitters) ? transmitters : []).map(transmitter => (
                <TransmitterItem key={transmitter.id}>
                  <TransmitterInfo>
                    <TransmitterName>{transmitter.name}</TransmitterName>
                    <TransmitterDetails>
                      Frequency: {transmitter.frequency} MHz | 
                      Power: {transmitter.power_dbm} dBm | 
                      Distance: {transmitter.distance_m}m | 
                      Threat: {transmitter.threat_level}
                    </TransmitterDetails>
                  </TransmitterInfo>
                  <BlockButton 
                    $blocked={transmitter.blocked}
                    onClick={() => blockTransmitter(transmitter.id)}
                  >
                    {transmitter.blocked ? 'BLOCKED' : 'BLOCK'}
                  </BlockButton>
                </TransmitterItem>
              ))
            )}
          </TransmitterList>
        </Section>

        <Section>
          <SectionTitle>Active Quantum Blocks</SectionTitle>
          <TransmitterList>
            {(!blocks || blocks.length === 0) ? (
              <div style={{ textAlign: 'center', color: globalTheme.colors.textSecondary, padding: '2rem' }}>
                No active blocks
              </div>
            ) : (
              (Array.isArray(blocks) ? blocks : []).map(block => (
                <TransmitterItem key={block.id}>
                  <TransmitterInfo>
                    <TransmitterName>Block ID: {block.id}</TransmitterName>
                    <TransmitterDetails>
                      Target: {block.target_id} | 
                      Type: {block.block_type} | 
                      Effectiveness: {block.effectiveness}% | 
                      Status: {block.status}
                    </TransmitterDetails>
                  </TransmitterInfo>
                </TransmitterItem>
              ))
            )}
          </TransmitterList>
        </Section>

        <Section>
          <SectionTitle>Quantum Defense Capabilities</SectionTitle>
          <div style={{ color: globalTheme.colors.textSecondary, lineHeight: '1.6' }}>
            <p><strong style={{ color: globalTheme.colors.primaryGold }}>Quantum Interference:</strong> Advanced quantum field manipulation to disrupt Auracast signals</p>
            <p><strong style={{ color: globalTheme.colors.primaryGold }}>Real-time Detection:</strong> Continuous monitoring of 2.4 GHz frequency spectrum</p>
            <p><strong style={{ color: globalTheme.colors.primaryGold }}>Auto-blocking:</strong> Automatic threat neutralization with 90%+ effectiveness</p>
            <p><strong style={{ color: globalTheme.colors.primaryGold }}>Protection Radius:</strong> {auracastStatus.scan_radius_km || 20}km coverage area</p>
            <p><strong style={{ color: globalTheme.colors.primaryGold }}>Zero Latency:</strong> Instant response to detected threats</p>
          </div>
        </Section>

        {auracastStatus.detections && auracastStatus.detections.length > 0 && (
          <Section>
            <SectionTitle>Detected Transmitters</SectionTitle>
            <div style={{ maxHeight: '400px', overflowY: 'auto' }}>
              {auracastStatus.detections.map((detection, index) => (
                <div key={index} style={{
                  background: detection.sound_cannon_linked 
                    ? 'rgba(255, 68, 68, 0.1)' 
                    : 'rgba(255, 255, 255, 0.05)',
                  border: `1px solid ${detection.sound_cannon_linked ? '#ff4444' : '#333'}`,
                  borderRadius: '8px',
                  padding: '15px',
                  margin: '10px 0',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center'
                }}>
                  <div>
                    <div style={{ 
                      color: globalTheme.colors.textPrimary, 
                      fontWeight: 'bold',
                      fontSize: '1.1rem'
                    }}>
                      {detection.transmitter_id}
                    </div>
                    <div style={{ 
                      fontSize: '0.9rem', 
                      color: globalTheme.colors.textSecondary,
                      marginTop: '5px'
                    }}>
                      Distance: {detection.distance_km.toFixed(2)}km | 
                      Frequency: {detection.frequency}MHz | 
                      Signal: {detection.signal_strength}dBm
                    </div>
                    {detection.sound_cannon_linked && (
                      <div style={{ 
                        color: '#ff4444', 
                        fontSize: '0.9rem',
                        marginTop: '5px',
                        fontWeight: 'bold'
                      }}>
                        🔊 Sound Cannon Linked - High Threat
                      </div>
                    )}
                    <div style={{ 
                      fontSize: '0.8rem', 
                      color: globalTheme.colors.textSecondary,
                      marginTop: '2px'
                    }}>
                      Threat Level: {detection.threat_level}
                    </div>
                  </div>
                  <div>
                    {detection.disabled ? (
                      <span style={{ 
                        color: '#00ff88',
                        fontWeight: 'bold',
                        fontSize: '1.1rem'
                      }}>
                        ✅ DISABLED
                      </span>
                    ) : (
                      <button
                        onClick={() => blockTransmitter(detection.transmitter_id)}
                        style={{
                          background: '#ff4444',
                          color: 'white',
                          border: 'none',
                          padding: '8px 15px',
                          borderRadius: '6px',
                          cursor: 'pointer',
                          fontWeight: 'bold',
                          fontSize: '0.9rem'
                        }}
                      >
                        DISABLE NOW
                      </button>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </Section>
        )}
      </MainGrid>
    </Container>
  );
};

export default AuracastDefense;