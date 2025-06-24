import React, { useState, useEffect } from 'react';
import styled from 'styled-components';

const Container = styled.div`
  display: flex;
  flex-direction: column;
  gap: 30px;
`;

const Title = styled.h2`
  color: white;
  font-size: 2rem;
  margin: 0;
`;

const StatsGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
`;

const StatCard = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 25px;
  text-align: center;
`;

const StatValue = styled.div`
  font-size: 2.5rem;
  font-weight: 700;
  color: #00f5ff;
  margin-bottom: 10px;
`;

const StatLabel = styled.div`
  color: rgba(255, 255, 255, 0.8);
  font-size: 1rem;
`;

const ChartContainer = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 25px;
`;

const ChartTitle = styled.h3`
  color: white;
  margin-bottom: 20px;
  font-size: 1.3rem;
`;

const ThreatList = styled.div`
  display: flex;
  flex-direction: column;
  gap: 12px;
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

const ThreatDetails = styled.span`
  color: rgba(255, 255, 255, 0.6);
  font-size: 0.9rem;
`;

const ThreatSeverity = styled.span`
  background: ${props => 
    props.$severity === 'HIGH' ? 'rgba(255, 0, 0, 0.2)' :
    props.$severity === 'MEDIUM' ? 'rgba(255, 165, 0, 0.2)' :
    'rgba(255, 255, 0, 0.2)'
  };
  color: ${props => 
    props.$severity === 'HIGH' ? '#ff6b6b' :
    props.$severity === 'MEDIUM' ? '#ffa502' :
    '#ffff00'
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

export default function ThreatAnalytics({ user }) {
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      const token = localStorage.getItem('auth_token');
      const response = await fetch('/api/dashboard/analytics', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.ok) {
        const data = await response.json();
        setAnalytics(data.analytics);
      }
    } catch (error) {
      console.error('Failed to fetch analytics:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <Container>
        <EmptyState>Loading threat analytics...</EmptyState>
      </Container>
    );
  }

  if (!analytics) {
    return (
      <Container>
        <Title>Threat Analytics</Title>
        <EmptyState>No analytics data available</EmptyState>
      </Container>
    );
  }

  const totalThreats = analytics.daily_threats?.reduce((sum, day) => sum + day.threats_detected, 0) || 0;
  const totalBlocked = analytics.daily_threats?.reduce((sum, day) => sum + day.threats_blocked, 0) || 0;
  const totalMalware = analytics.daily_threats?.reduce((sum, day) => sum + day.malware_prevented, 0) || 0;

  return (
    <Container>
      <Title>Threat Analytics</Title>

      <StatsGrid>
        <StatCard>
          <StatValue>{totalThreats}</StatValue>
          <StatLabel>Total Threats Detected</StatLabel>
        </StatCard>
        <StatCard>
          <StatValue>{totalBlocked}</StatValue>
          <StatLabel>Threats Blocked</StatLabel>
        </StatCard>
        <StatCard>
          <StatValue>{totalMalware}</StatValue>
          <StatLabel>Malware Prevented</StatLabel>
        </StatCard>
        <StatCard>
          <StatValue>{analytics.performance_metrics?.success_rate || 0}%</StatValue>
          <StatLabel>Success Rate</StatLabel>
        </StatCard>
      </StatsGrid>

      <ChartContainer>
        <ChartTitle>Threat Type Distribution</ChartTitle>
        <ThreatList>
          {Object.entries(analytics.threat_type_distribution || {}).map(([type, count]) => (
            <ThreatItem key={type}>
              <ThreatInfo>
                <ThreatType>{type.toUpperCase()}</ThreatType>
                <ThreatDetails>{count} incidents detected</ThreatDetails>
              </ThreatInfo>
              <ThreatSeverity $severity={count > 30 ? 'HIGH' : count > 15 ? 'MEDIUM' : 'LOW'}>
                {count > 30 ? 'HIGH' : count > 15 ? 'MEDIUM' : 'LOW'}
              </ThreatSeverity>
            </ThreatItem>
          ))}
        </ThreatList>
      </ChartContainer>

      <ChartContainer>
        <ChartTitle>Geographic Threat Sources</ChartTitle>
        <ThreatList>
          {analytics.geographic_threats?.map((geo, index) => (
            <ThreatItem key={index}>
              <ThreatInfo>
                <ThreatType>{geo.country}</ThreatType>
                <ThreatDetails>{geo.threats} threats ({geo.percentage}%)</ThreatDetails>
              </ThreatInfo>
              <ThreatSeverity $severity={geo.percentage > 25 ? 'HIGH' : geo.percentage > 15 ? 'MEDIUM' : 'LOW'}>
                {geo.percentage > 25 ? 'HIGH' : geo.percentage > 15 ? 'MEDIUM' : 'LOW'}
              </ThreatSeverity>
            </ThreatItem>
          ))}
        </ThreatList>
      </ChartContainer>
    </Container>
  );
}