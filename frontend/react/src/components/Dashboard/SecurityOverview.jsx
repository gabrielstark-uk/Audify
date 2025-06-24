import React from 'react';
import styled, { keyframes } from 'styled-components';

const pulse = keyframes`
  0% { transform: scale(1); }
  50% { transform: scale(1.05); }
  100% { transform: scale(1); }
`;

const GridContainer = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 25px;
  margin-bottom: 30px;
`;

const MetricCard = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 25px;
  transition: all 0.3s ease;

  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
  }
`;

const MetricHeader = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
`;

const MetricTitle = styled.h3`
  color: rgba(255, 255, 255, 0.9);
  font-size: 1.1rem;
  margin: 0;
`;

const MetricIcon = styled.div`
  width: 40px;
  height: 40px;
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
`;

const MetricValue = styled.div`
  font-size: 2.5rem;
  font-weight: 700;
  color: #00f5ff;
  margin-bottom: 10px;
`;

const MetricSubtext = styled.div`
  color: rgba(255, 255, 255, 0.6);
  font-size: 0.9rem;
`;

const SystemStatusGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
`;

const SystemCard = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 20px;
`;

const SystemHeader = styled.div`
  display: flex;
  justify-content: between;
  align-items: center;
  margin-bottom: 15px;
`;

const SystemName = styled.h4`
  color: white;
  margin: 0;
  font-size: 1rem;
`;

const SystemStatus = styled.span`
  background: ${props => 
    props.$status === 'OPERATIONAL' ? 'rgba(0, 255, 0, 0.2)' :
    props.$status === 'ACTIVE' ? 'rgba(0, 255, 255, 0.2)' :
    props.$status === 'ARMED' ? 'rgba(255, 165, 0, 0.2)' :
    'rgba(255, 255, 0, 0.2)'
  };
  color: ${props => 
    props.$status === 'OPERATIONAL' ? '#51cf66' :
    props.$status === 'ACTIVE' ? '#00f5ff' :
    props.$status === 'ARMED' ? '#ffa502' :
    '#ffff00'
  };
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
  animation: ${props => props.$status === 'ARMED' ? pulse : 'none'} 2s infinite;
`;

const LiveThreatsSection = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 25px;
  margin-bottom: 30px;
`;

const SectionTitle = styled.h3`
  color: white;
  margin-bottom: 20px;
  font-size: 1.3rem;
`;

const ThreatsList = styled.div`
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-height: 300px;
  overflow-y: auto;
`;

const ThreatItem = styled.div`
  background: rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
`;

const ThreatInfo = styled.div`
  display: flex;
  flex-direction: column;
  gap: 4px;
`;

const ThreatType = styled.span`
  color: white;
  font-weight: 500;
`;

const ThreatSource = styled.span`
  color: rgba(255, 255, 255, 0.6);
  font-size: 0.9rem;
`;

const ThreatStatus = styled.span`
  background: ${props => 
    props.$status === 'BLOCKED' ? 'rgba(0, 255, 0, 0.2)' :
    props.$status === 'QUARANTINED' ? 'rgba(255, 165, 0, 0.2)' :
    'rgba(255, 0, 0, 0.2)'
  };
  color: ${props => 
    props.$status === 'BLOCKED' ? '#51cf66' :
    props.$status === 'QUARANTINED' ? '#ffa502' :
    '#ff6b6b'
  };
  padding: 4px 8px;
  border-radius: 8px;
  font-size: 0.8rem;
  font-weight: 500;
`;

const EmptyState = styled.div`
  text-align: center;
  color: rgba(255, 255, 255, 0.6);
  padding: 40px;
  font-size: 1.1rem;
`;

export default function SecurityOverview({ data }) {
  if (!data) {
    return (
      <EmptyState>
        Loading security overview...
      </EmptyState>
    );
  }

  const { security_metrics, system_status, live_threats, usage_stats } = data;

  return (
    <>
      <GridContainer>
        <MetricCard>
          <MetricHeader>
            <MetricTitle>Devices Protected</MetricTitle>
            <MetricIcon>🛡️</MetricIcon>
          </MetricHeader>
          <MetricValue>{security_metrics?.devices_protected || 0}</MetricValue>
          <MetricSubtext>Active defense systems</MetricSubtext>
        </MetricCard>

        <MetricCard>
          <MetricHeader>
            <MetricTitle>Threats Blocked (30d)</MetricTitle>
            <MetricIcon>🚫</MetricIcon>
          </MetricHeader>
          <MetricValue>{security_metrics?.threats_blocked_30d || 0}</MetricValue>
          <MetricSubtext>Malware & attacks prevented</MetricSubtext>
        </MetricCard>

        <MetricCard>
          <MetricHeader>
            <MetricTitle>Security Score</MetricTitle>
            <MetricIcon>⭐</MetricIcon>
          </MetricHeader>
          <MetricValue>{security_metrics?.security_score || 0}%</MetricValue>
          <MetricSubtext>Overall protection level</MetricSubtext>
        </MetricCard>

        <MetricCard>
          <MetricHeader>
            <MetricTitle>System Uptime</MetricTitle>
            <MetricIcon>⚡</MetricIcon>
          </MetricHeader>
          <MetricValue>{usage_stats?.uptime_percentage || 0}%</MetricValue>
          <MetricSubtext>Defense matrix availability</MetricSubtext>
        </MetricCard>
      </GridContainer>

      <SystemStatusGrid>
        <SystemCard>
          <SystemHeader>
            <SystemName>Quantum Defense Matrix</SystemName>
            <SystemStatus $status={system_status?.quantum_defense}>
              {system_status?.quantum_defense || 'UNKNOWN'}
            </SystemStatus>
          </SystemHeader>
          <MetricSubtext>Particle beam neutralization active</MetricSubtext>
        </SystemCard>

        <SystemCard>
          <SystemHeader>
            <SystemName>Account Destruction</SystemName>
            <SystemStatus $status={system_status?.account_destruction}>
              {system_status?.account_destruction || 'UNKNOWN'}
            </SystemStatus>
          </SystemHeader>
          <MetricSubtext>0.3ms response time ready</MetricSubtext>
        </SystemCard>

        <SystemCard>
          <SystemHeader>
            <SystemName>Temporal Matrix</SystemName>
            <SystemStatus $status={system_status?.temporal_matrix}>
              {system_status?.temporal_matrix || 'UNKNOWN'}
            </SystemStatus>
          </SystemHeader>
          <MetricSubtext>Time distortion fields online</MetricSubtext>
        </SystemCard>

        <SystemCard>
          <SystemHeader>
            <SystemName>Consciousness Interface</SystemName>
            <SystemStatus $status={system_status?.consciousness_interface}>
              {system_status?.consciousness_interface || 'UNKNOWN'}
            </SystemStatus>
          </SystemHeader>
          <MetricSubtext>Psychic firewall monitoring</MetricSubtext>
        </SystemCard>

        <SystemCard>
          <SystemHeader>
            <SystemName>Malware Shield</SystemName>
            <SystemStatus $status={system_status?.malware_shield}>
              {system_status?.malware_shield || 'UNKNOWN'}
            </SystemStatus>
          </SystemHeader>
          <MetricSubtext>360-degree protection active</MetricSubtext>
        </SystemCard>
      </SystemStatusGrid>

      <LiveThreatsSection>
        <SectionTitle>Live Threat Detection</SectionTitle>
        {live_threats && live_threats.length > 0 ? (
          <ThreatsList>
            {live_threats.slice(0, 8).map((threat, index) => (
              <ThreatItem key={threat.id || index}>
                <ThreatInfo>
                  <ThreatType>{threat.type}</ThreatType>
                  <ThreatSource>Source: {threat.source_ip} → {threat.target_device}</ThreatSource>
                </ThreatInfo>
                <ThreatStatus $status={threat.status}>
                  {threat.status}
                </ThreatStatus>
              </ThreatItem>
            ))}
          </ThreatsList>
        ) : (
          <EmptyState>
            No active threats detected. Your systems are secure.
          </EmptyState>
        )}
      </LiveThreatsSection>
    </>
  );
}