import React, { useState, useEffect } from 'react';
import styled, { keyframes } from 'styled-components';
import SecurityOverview from './SecurityOverview';
import DeviceManager from './DeviceManager';
import ThreatAnalytics from './ThreatAnalytics';
import UserProfile from './UserProfile';
import PricingPlans from './PricingPlans';
import IonosphereBeamControl from './IonosphereBeamControl';

const fadeIn = keyframes`
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
`;

const DashboardContainer = styled.div`
  min-height: 100vh;
  background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 50%, #2d2d5f 100%);
  color: white;
  animation: ${fadeIn} 0.6s ease-out;
`;

const Header = styled.header`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  padding: 20px 0;
  position: sticky;
  top: 0;
  z-index: 100;
`;

const HeaderContent = styled.div`
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
`;

const Logo = styled.div`
  font-size: 1.8rem;
  font-weight: 700;
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
`;

const Navigation = styled.nav`
  display: flex;
  gap: 30px;
`;

const NavButton = styled.button`
  background: ${props => props.$active ? 'linear-gradient(45deg, #00f5ff, #ff00f5)' : 'transparent'};
  border: ${props => props.$active ? 'none' : '1px solid rgba(255, 255, 255, 0.2)'};
  color: white;
  padding: 12px 24px;
  border-radius: 25px;
  font-size: 0.95rem;
  cursor: pointer;
  transition: all 0.3s ease;

  &:hover {
    background: ${props => props.$active ? 'linear-gradient(45deg, #00f5ff, #ff00f5)' : 'rgba(255, 255, 255, 0.1)'};
    transform: translateY(-2px);
  }
`;

const UserInfo = styled.div`
  display: flex;
  align-items: center;
  gap: 15px;
`;

const UserName = styled.span`
  font-weight: 500;
  color: rgba(255, 255, 255, 0.9);
`;

const UserRole = styled.span`
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  color: white;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
`;

const LogoutButton = styled.button`
  background: transparent;
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: rgba(255, 255, 255, 0.8);
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.3s ease;

  &:hover {
    background: rgba(255, 0, 0, 0.2);
    border-color: rgba(255, 0, 0, 0.5);
    color: white;
  }
`;

const MainContent = styled.main`
  max-width: 1400px;
  margin: 0 auto;
  padding: 30px 20px;
`;

const WelcomeSection = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 30px;
  margin-bottom: 30px;
  text-align: center;
`;

const WelcomeTitle = styled.h1`
  font-size: 2.5rem;
  margin-bottom: 10px;
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
`;

const WelcomeSubtitle = styled.p`
  color: rgba(255, 255, 255, 0.7);
  font-size: 1.2rem;
  margin-bottom: 20px;
`;

const StatusIndicator = styled.div`
  display: inline-flex;
  align-items: center;
  gap: 10px;
  background: rgba(0, 255, 0, 0.1);
  border: 1px solid rgba(0, 255, 0, 0.3);
  padding: 10px 20px;
  border-radius: 25px;
  color: #51cf66;
  font-weight: 500;
`;

const StatusDot = styled.div`
  width: 12px;
  height: 12px;
  background: #51cf66;
  border-radius: 50%;
  animation: pulse 2s infinite;

  @keyframes pulse {
    0% { opacity: 1; }
    50% { opacity: 0.5; }
    100% { opacity: 1; }
  }
`;

export default function UserDashboard({ user, onLogout }) {
  const [activeTab, setActiveTab] = useState('overview');
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    // Use simulated data since auth is bypassed
    setDashboardData({
      threats_neutralized: 5400,
      active_systems: 8,
      coverage_radius: 5000,
      last_threat: new Date().toISOString()
    });
    setLoading(false);
  };

  const handleLogout = () => {
    localStorage.removeItem('auth_token');
    localStorage.removeItem('user_data');
    onLogout();
  };

  const renderTabContent = () => {
    if (loading) {
      return (
        <div style={{ textAlign: 'center', padding: '50px' }}>
          <div style={{ color: 'rgba(255, 255, 255, 0.7)' }}>Loading dashboard...</div>
        </div>
      );
    }

    switch (activeTab) {
      case 'overview':
        return (
          <>
            <SecurityOverview data={dashboardData} />
            <IonosphereBeamControl />
          </>
        );
      case 'devices':
        return <DeviceManager user={user} />;
      case 'analytics':
        return <ThreatAnalytics user={user} />;
      case 'profile':
        return <UserProfile user={user} />;
      case 'pricing':
        return <PricingPlans user={user} />;
      case 'ionosphere':
        return <IonosphereBeamControl />;
      default:
        return (
          <>
            <SecurityOverview data={dashboardData} />
            <IonosphereBeamControl />
          </>
        );
    }
  };

  return (
    <DashboardContainer>
      <Header>
        <HeaderContent>
          <Logo>Quantum Security Platform</Logo>
          
          <Navigation>
            <NavButton 
              $active={activeTab === 'overview'} 
              onClick={() => setActiveTab('overview')}
            >
              Security Overview
            </NavButton>
            <NavButton 
              $active={activeTab === 'devices'} 
              onClick={() => setActiveTab('devices')}
            >
              Device Manager
            </NavButton>
            <NavButton 
              $active={activeTab === 'analytics'} 
              onClick={() => setActiveTab('analytics')}
            >
              Threat Analytics
            </NavButton>
            <NavButton 
              $active={activeTab === 'profile'} 
              onClick={() => setActiveTab('profile')}
            >
              Profile
            </NavButton>
            <NavButton 
              $active={activeTab === 'pricing'} 
              onClick={() => setActiveTab('pricing')}
            >
              Pricing Plans
            </NavButton>
            <NavButton 
              $active={activeTab === 'ionosphere'} 
              onClick={() => setActiveTab('ionosphere')}
            >
              Ionosphere Beams
            </NavButton>
          </Navigation>
          
          <UserInfo>
            <UserName>Welcome, {user?.full_name || user?.username}</UserName>
            <UserRole>{user?.subscription_plan?.toUpperCase() || 'FREE'}</UserRole>
            <LogoutButton onClick={handleLogout}>Logout</LogoutButton>
          </UserInfo>
        </HeaderContent>
      </Header>

      <MainContent>
        {activeTab === 'overview' && (
          <WelcomeSection>
            <WelcomeTitle>Defense Matrix Active</WelcomeTitle>
            <WelcomeSubtitle>
              Your quantum security systems are operational and protecting your digital assets
            </WelcomeSubtitle>
            <StatusIndicator>
              <StatusDot />
              All Systems Operational
            </StatusIndicator>
          </WelcomeSection>
        )}

        {renderTabContent()}
      </MainContent>
    </DashboardContainer>
  );
}