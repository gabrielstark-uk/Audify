import React, { useState, useEffect } from 'react';
import styled, { keyframes, css } from 'styled-components';
import { BsFileEarmarkText, BsGeoAlt, BsBarChart, BsDownload, BsSearch } from 'react-icons/bs';

const fadeIn = keyframes`
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
`;

const glowPulse = keyframes`
  0%, 100% { box-shadow: 0 0 20px rgba(0, 255, 0, 0.3); }
  50% { box-shadow: 0 0 30px rgba(0, 255, 0, 0.6), 0 0 40px rgba(0, 255, 0, 0.4); }
`;

const Container = styled.div`
  min-height: 100vh;
  background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
  color: #ffffff;
  padding: 2rem;
  animation: ${fadeIn} 0.8s ease-out;
`;

const Header = styled.div`
  text-align: center;
  margin-bottom: 3rem;
  padding: 2rem;
  background: rgba(0, 0, 0, 0.4);
  border-radius: 15px;
  border: 1px solid rgba(0, 255, 0, 0.3);
  animation: ${glowPulse} 2s infinite;
`;

const Title = styled.h1`
  font-size: 3rem;
  font-weight: bold;
  background: linear-gradient(45deg, #00ff00, #00ccff, #ffffff);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin-bottom: 1rem;
  text-shadow: 0 0 30px rgba(0, 255, 0, 0.5);
`;

const Subtitle = styled.p`
  font-size: 1.2rem;
  color: #cccccc;
  margin-bottom: 0.5rem;
`;

const StatsGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 3rem;
`;

const StatCard = styled.div`
  background: rgba(0, 50, 0, 0.6);
  border: 1px solid rgba(0, 255, 0, 0.4);
  border-radius: 12px;
  padding: 1.5rem;
  text-align: center;
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-5px);
    border-color: rgba(0, 255, 0, 0.8);
    box-shadow: 0 10px 30px rgba(0, 255, 0, 0.2);
  }
`;

const StatValue = styled.div`
  font-size: 2.5rem;
  font-weight: bold;
  color: #00ff00;
  margin-bottom: 0.5rem;
`;

const StatLabel = styled.div`
  color: #cccccc;
  font-size: 0.9rem;
`;

const ReportsSection = styled.div`
  margin-bottom: 3rem;
`;

const SectionTitle = styled.h2`
  font-size: 1.8rem;
  color: #00ff00;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
`;

const ReportsGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 1.5rem;
`;

const ReportCard = styled.div`
  background: rgba(20, 40, 20, 0.8);
  border: 1px solid rgba(0, 255, 0, 0.4);
  border-radius: 12px;
  padding: 1.5rem;
  transition: all 0.3s ease;
  
  &:hover {
    border-color: rgba(0, 255, 0, 0.6);
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 255, 0, 0.15);
  }
`;

const ReportHeader = styled.div`
  display: flex;
  justify-content: between;
  align-items: center;
  margin-bottom: 1rem;
`;

const ReportTitle = styled.h3`
  color: #ffffff;
  font-size: 1.2rem;
  margin: 0;
`;

const ReportDate = styled.div`
  color: #aaaaaa;
  font-size: 0.9rem;
`;

const LocationInfo = styled.div`
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-bottom: 1rem;
`;

const LocationField = styled.div`
  background: rgba(0, 0, 0, 0.3);
  padding: 0.5rem;
  border-radius: 6px;
  border: 1px solid rgba(0, 255, 0, 0.2);
`;

const FieldLabel = styled.div`
  color: #00ff00;
  font-size: 0.8rem;
  font-weight: bold;
  margin-bottom: 0.2rem;
`;

const FieldValue = styled.div`
  color: #ffffff;
  font-size: 0.9rem;
`;

const DestructionDetails = styled.div`
  background: rgba(0, 0, 0, 0.4);
  padding: 1rem;
  border-radius: 8px;
  border: 1px solid rgba(255, 0, 0, 0.3);
  margin-bottom: 1rem;
`;

const ActionButtons = styled.div`
  display: flex;
  gap: 0.5rem;
  margin-top: 1rem;
`;

const ActionButton = styled.button`
  background: linear-gradient(45deg, #1e3c72, #2a5298);
  border: 1px solid rgba(0, 255, 0, 0.4);
  color: #ffffff;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.8rem;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.3rem;
  
  &:hover {
    background: linear-gradient(45deg, #2a5298, #1e3c72);
    border-color: rgba(0, 255, 0, 0.6);
    transform: translateY(-2px);
  }
`;

const SearchBox = styled.div`
  margin-bottom: 2rem;
  display: flex;
  align-items: center;
  gap: 1rem;
`;

const SearchInput = styled.input`
  background: rgba(0, 0, 0, 0.6);
  border: 1px solid rgba(0, 255, 0, 0.4);
  color: #ffffff;
  padding: 0.8rem 1rem;
  border-radius: 8px;
  font-size: 1rem;
  flex: 1;
  
  &:focus {
    outline: none;
    border-color: rgba(0, 255, 0, 0.8);
    box-shadow: 0 0 10px rgba(0, 255, 0, 0.3);
  }
  
  &::placeholder {
    color: #888888;
  }
`;

const FilterButton = styled.button`
  background: linear-gradient(45deg, #0f4c3a, #1a5c4a);
  border: 1px solid rgba(0, 255, 0, 0.4);
  color: #ffffff;
  padding: 0.8rem 1.2rem;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  
  &:hover {
    background: linear-gradient(45deg, #1a5c4a, #0f4c3a);
    border-color: rgba(0, 255, 0, 0.6);
  }
  
  &.active {
    background: linear-gradient(45deg, #00ff00, #00cc00);
    color: #000000;
  }
`;

const LoadingSpinner = styled.div`
  display: flex;
  justify-content: center;
  align-items: center;
  height: 200px;
  color: #00ff00;
  font-size: 1.2rem;
`;

export default function DestructionReports() {
  const [statistics, setStatistics] = useState(null);
  const [recentDestructions, setRecentDestructions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [filterType, setFilterType] = useState('ALL');

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 5000); // Update every 5 seconds
    return () => clearInterval(interval);
  }, []);

  const fetchData = async () => {
    try {
      // Fetch statistics
      const statsResponse = await fetch('http://localhost:5003/api/destruction-reports/statistics');
      const statsData = await statsResponse.json();
      setStatistics(statsData);

      // Fetch recent destructions
      const recentResponse = await fetch('http://localhost:5003/api/destruction-reports/recent?limit=20');
      const recentData = await recentResponse.json();
      setRecentDestructions(recentData.recent_destructions || []);

      setLoading(false);
    } catch (error) {
      console.error('Error fetching destruction reports:', error);
      setLoading(false);
    }
  };

  const generateDailyReport = async () => {
    try {
      const response = await fetch('http://localhost:5003/api/destruction-reports/generate-daily', {
        method: 'POST'
      });
      const data = await response.json();
      alert(`Daily report generated: ${data.message}`);
      fetchData(); // Refresh data
    } catch (error) {
      console.error('Error generating daily report:', error);
      alert('Error generating daily report');
    }
  };

  const downloadReport = (destructionId) => {
    window.open(`http://localhost:5003/api/destruction-reports/device/${destructionId}`, '_blank');
  };

  const filteredDestructions = recentDestructions.filter(destruction => {
    const matchesSearch = destruction.device_type.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         destruction.device_model.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesFilter = filterType === 'ALL' || destruction.device_type.includes(filterType);
    return matchesSearch && matchesFilter;
  });

  if (loading) {
    return (
      <Container>
        <LoadingSpinner>Loading destruction reports...</LoadingSpinner>
      </Container>
    );
  }

  return (
    <Container>
      <Header>
        <Title>📊 COMPREHENSIVE DESTRUCTION REPORTS</Title>
        <Subtitle>Detailed device elimination tracking with exact locations</Subtitle>
        <Subtitle>Real-time monitoring of all destroyed harassment and surveillance devices</Subtitle>
      </Header>

      {statistics && (
        <StatsGrid>
          <StatCard>
            <StatValue>{statistics.total_destructions}</StatValue>
            <StatLabel>Total Devices Destroyed</StatLabel>
          </StatCard>
          <StatCard>
            <StatValue>{(statistics.total_power_used / 1000).toFixed(1)}kW</StatValue>
            <StatLabel>Total Power Used</StatLabel>
          </StatCard>
          <StatCard>
            <StatValue>{statistics.average_response_time?.toFixed(1)}ms</StatValue>
            <StatLabel>Average Response Time</StatLabel>
          </StatCard>
          <StatCard>
            <StatValue>{Object.keys(statistics.device_type_breakdown || {}).length}</StatValue>
            <StatLabel>Device Types Eliminated</StatLabel>
          </StatCard>
        </StatsGrid>
      )}

      <ReportsSection>
        <SectionTitle>
          <BsFileEarmarkText />
          Recent Destruction Reports
        </SectionTitle>

        <SearchBox>
          <BsSearch style={{ color: '#00ff00' }} />
          <SearchInput
            type="text"
            placeholder="Search by device type or model..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
          <FilterButton
            className={filterType === 'ALL' ? 'active' : ''}
            onClick={() => setFilterType('ALL')}
          >
            All Devices
          </FilterButton>
          <FilterButton
            className={filterType === 'SURVEILLANCE' ? 'active' : ''}
            onClick={() => setFilterType('SURVEILLANCE')}
          >
            Surveillance
          </FilterButton>
          <FilterButton
            className={filterType === 'HARASSMENT' ? 'active' : ''}
            onClick={() => setFilterType('HARASSMENT')}
          >
            Harassment
          </FilterButton>
          <ActionButton onClick={generateDailyReport}>
            <BsDownload />
            Generate Daily Report
          </ActionButton>
        </SearchBox>

        <ReportsGrid>
          {filteredDestructions.map((destruction) => (
            <ReportCard key={destruction.destruction_id}>
              <ReportHeader>
                <ReportTitle>{destruction.device_type}</ReportTitle>
                <ReportDate>{new Date(destruction.timestamp).toLocaleString()}</ReportDate>
              </ReportHeader>

              <LocationInfo>
                <LocationField>
                  <FieldLabel>📍 Coordinates</FieldLabel>
                  <FieldValue>
                    {destruction.exact_location.latitude.toFixed(6)}, {destruction.exact_location.longitude.toFixed(6)}
                  </FieldValue>
                </LocationField>
                <LocationField>
                  <FieldLabel>📏 Distance</FieldLabel>
                  <FieldValue>{destruction.distance_from_user.toFixed(1)}m</FieldValue>
                </LocationField>
                <LocationField>
                  <FieldLabel>🗺️ UTM Zone</FieldLabel>
                  <FieldValue>{destruction.utm_coordinates.zone}</FieldValue>
                </LocationField>
                <LocationField>
                  <FieldLabel>🎯 MGRS</FieldLabel>
                  <FieldValue>{destruction.mgrs_coordinates}</FieldValue>
                </LocationField>
              </LocationInfo>

              <DestructionDetails>
                <FieldLabel>🔥 Destruction Details</FieldLabel>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.5rem', marginTop: '0.5rem' }}>
                  <div>
                    <strong>Method:</strong> {destruction.destruction_method}
                  </div>
                  <div>
                    <strong>Power:</strong> {(destruction.destruction_power / 1000).toFixed(1)}kW
                  </div>
                  <div>
                    <strong>Signal:</strong> {destruction.signal_strength.toFixed(1)}dB
                  </div>
                  <div>
                    <strong>Threat:</strong> {destruction.threat_level}
                  </div>
                </div>
                <div style={{ marginTop: '0.5rem' }}>
                  <strong>Status:</strong> 
                  <span style={{ color: destruction.neutralization_successful ? '#00ff00' : '#ff0000', marginLeft: '0.5rem' }}>
                    {destruction.neutralization_successful ? '✅ ELIMINATED' : '❌ FAILED'}
                  </span>
                </div>
              </DestructionDetails>

              <ActionButtons>
                <ActionButton onClick={() => downloadReport(destruction.destruction_id)}>
                  <BsDownload />
                  Download Report
                </ActionButton>
                <ActionButton onClick={() => {
                  const coords = `${destruction.exact_location.latitude},${destruction.exact_location.longitude}`;
                  window.open(`https://www.google.com/maps?q=${coords}`, '_blank');
                }}>
                  <BsGeoAlt />
                  View on Map
                </ActionButton>
              </ActionButtons>
            </ReportCard>
          ))}
        </ReportsGrid>

        {filteredDestructions.length === 0 && (
          <div style={{ textAlign: 'center', color: '#cccccc', padding: '2rem' }}>
            No destruction reports found matching your criteria.
          </div>
        )}
      </ReportsSection>
    </Container>
  );
}