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

const ProfileCard = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 30px;
`;

const ProfileHeader = styled.div`
  display: flex;
  align-items: center;
  gap: 20px;
  margin-bottom: 30px;
`;

const Avatar = styled.div`
  width: 80px;
  height: 80px;
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2rem;
  font-weight: 700;
  color: white;
`;

const ProfileInfo = styled.div`
  flex: 1;
`;

const ProfileName = styled.h3`
  color: white;
  margin: 0;
  font-size: 1.5rem;
`;

const ProfileEmail = styled.p`
  color: rgba(255, 255, 255, 0.7);
  margin: 5px 0;
  font-size: 1rem;
`;

const ProfileRole = styled.span`
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  color: white;
  padding: 6px 15px;
  border-radius: 15px;
  font-size: 0.9rem;
  font-weight: 500;
`;

const InfoGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
`;

const InfoCard = styled.div`
  background: rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 20px;
`;

const InfoTitle = styled.h4`
  color: white;
  margin: 0 0 15px 0;
  font-size: 1.1rem;
`;

const InfoItem = styled.div`
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;

  &:last-child {
    margin-bottom: 0;
  }
`;

const InfoLabel = styled.span`
  color: rgba(255, 255, 255, 0.6);
`;

const SubscriptionCard = styled.div`
  background: linear-gradient(135deg, rgba(0, 245, 255, 0.1) 0%, rgba(255, 0, 245, 0.1) 100%);
  border: 1px solid rgba(0, 245, 255, 0.3);
  border-radius: 16px;
  padding: 25px;
`;

const SubscriptionTitle = styled.h3`
  color: white;
  margin: 0 0 10px 0;
  font-size: 1.3rem;
`;

const SubscriptionPlan = styled.div`
  color: #00f5ff;
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 15px;
`;

const FeaturesList = styled.ul`
  list-style: none;
  padding: 0;
  margin: 0;
`;

const FeatureItem = styled.li`
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 8px;
  font-size: 0.9rem;
  
  &:before {
    content: '✓';
    color: #51cf66;
    font-weight: bold;
    margin-right: 10px;
  }
`;

const ApiKeyCard = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 25px;
`;

const ApiKeyTitle = styled.h3`
  color: white;
  margin: 0 0 15px 0;
  font-size: 1.3rem;
`;

const ApiKeyDisplay = styled.div`
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  padding: 15px;
  font-family: 'Courier New', monospace;
  color: #00f5ff;
  word-break: break-all;
  margin-bottom: 15px;
`;

const Button = styled.button`
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  border: none;
  border-radius: 8px;
  padding: 10px 20px;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-right: 10px;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 30px rgba(0, 245, 255, 0.4);
  }
`;

const SecondaryButton = styled.button`
  background: transparent;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 8px;
  padding: 10px 20px;
  color: rgba(255, 255, 255, 0.8);
  cursor: pointer;
  transition: all 0.3s ease;

  &:hover {
    background: rgba(255, 255, 255, 0.1);
    color: white;
  }
`;

const EmptyState = styled.div`
  text-align: center;
  color: rgba(255, 255, 255, 0.6);
  padding: 40px;
  font-size: 1.1rem;
`;

export default function UserProfile({ user }) {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProfile();
  }, []);

  const fetchProfile = async () => {
    try {
      const token = localStorage.getItem('auth_token');
      const response = await fetch('/api/auth/user-profile', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.ok) {
        const data = await response.json();
        setProfile(data.user);
      }
    } catch (error) {
      console.error('Failed to fetch profile:', error);
    } finally {
      setLoading(false);
    }
  };

  const copyApiKey = () => {
    if (profile?.api_key) {
      navigator.clipboard.writeText(profile.api_key);
      // You could add a toast notification here
    }
  };

  if (loading) {
    return (
      <Container>
        <EmptyState>Loading profile...</EmptyState>
      </Container>
    );
  }

  if (!profile) {
    return (
      <Container>
        <Title>User Profile</Title>
        <EmptyState>Profile data not available</EmptyState>
      </Container>
    );
  }

  const getInitials = (name) => {
    return name ? name.split(' ').map(n => n[0]).join('').toUpperCase() : 'U';
  };

  return (
    <Container>
      <Title>User Profile</Title>

      <ProfileCard>
        <ProfileHeader>
          <Avatar>{getInitials(profile.full_name || profile.username)}</Avatar>
          <ProfileInfo>
            <ProfileName>{profile.full_name || profile.username}</ProfileName>
            <ProfileEmail>{profile.email}</ProfileEmail>
            <ProfileRole>{profile.role?.toUpperCase() || 'USER'}</ProfileRole>
          </ProfileInfo>
        </ProfileHeader>

        <InfoGrid>
          <InfoCard>
            <InfoTitle>Account Information</InfoTitle>
            <InfoItem>
              <InfoLabel>User ID:</InfoLabel>
              <span>{profile.id}</span>
            </InfoItem>
            <InfoItem>
              <InfoLabel>Username:</InfoLabel>
              <span>{profile.username}</span>
            </InfoItem>
            <InfoItem>
              <InfoLabel>Member Since:</InfoLabel>
              <span>{new Date(profile.created_at).toLocaleDateString()}</span>
            </InfoItem>
            <InfoItem>
              <InfoLabel>Last Login:</InfoLabel>
              <span>{profile.last_login ? new Date(profile.last_login).toLocaleDateString() : 'N/A'}</span>
            </InfoItem>
          </InfoCard>

          <InfoCard>
            <InfoTitle>Security Settings</InfoTitle>
            <InfoItem>
              <InfoLabel>Security Clearance:</InfoLabel>
              <span>Level {profile.security_clearance || 1}</span>
            </InfoItem>
            <InfoItem>
              <InfoLabel>2FA Status:</InfoLabel>
              <span style={{ color: profile.two_factor_enabled ? '#51cf66' : '#ff6b6b' }}>
                {profile.two_factor_enabled ? 'Enabled' : 'Disabled'}
              </span>
            </InfoItem>
            <InfoItem>
              <InfoLabel>Email Verified:</InfoLabel>
              <span style={{ color: profile.email_verified ? '#51cf66' : '#ff6b6b' }}>
                {profile.email_verified ? 'Verified' : 'Pending'}
              </span>
            </InfoItem>
          </InfoCard>
        </InfoGrid>
      </ProfileCard>

      <SubscriptionCard>
        <SubscriptionTitle>Current Subscription</SubscriptionTitle>
        <SubscriptionPlan>
          {profile.plan_details?.display_name || profile.subscription_plan?.toUpperCase() || 'FREE'}
        </SubscriptionPlan>
        <p style={{ color: 'rgba(255, 255, 255, 0.8)', marginBottom: '15px' }}>
          {profile.plan_details?.description || 'Basic protection features'}
        </p>
        {profile.plan_details?.features && (
          <FeaturesList>
            {profile.plan_details.features.slice(0, 5).map((feature, index) => (
              <FeatureItem key={index}>{feature}</FeatureItem>
            ))}
          </FeaturesList>
        )}
      </SubscriptionCard>

      <ApiKeyCard>
        <ApiKeyTitle>API Key</ApiKeyTitle>
        <ApiKeyDisplay>
          {profile.api_key || 'No API key generated'}
        </ApiKeyDisplay>
        <Button onClick={copyApiKey}>Copy API Key</Button>
        <SecondaryButton>Regenerate Key</SecondaryButton>
      </ApiKeyCard>
    </Container>
  );
}