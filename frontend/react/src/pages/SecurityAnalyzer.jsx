import React, { useState, useEffect } from 'react';
import styled, { keyframes, css } from 'styled-components';
import PageContainer from '../components/common/PageContainer';
import PageHeader from '../components/common/PageHeader';
import { useNavigate } from 'react-router-dom';

// Keyframes properly defined outside component
const pulse = keyframes`
  0% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.05);
    opacity: 0.8;
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
`;

const rotate = keyframes`
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
`;

const fadeIn = keyframes`
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
`;

const Container = styled.div`
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
  animation: ${fadeIn} 0.5s ease-in-out;
`;

const Card = styled.div`
  background: ${props => props.theme.cardBackground || '#fff'};
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  padding: 2rem;
  margin-bottom: 2rem;
  transition: all 0.3s ease;

  &:hover {
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.15);
    transform: translateY(-3px);
  }
`;

const Title = styled.h2`
  color: ${props => props.theme.primaryText || '#333'};
  font-size: 1.8rem;
  margin-bottom: 1.5rem;
  border-bottom: 2px solid ${props => props.theme.accentColor || '#0078d4'};
  padding-bottom: 0.5rem;
`;

const Description = styled.p`
  color: ${props => props.theme.secondaryText || '#555'};
  font-size: 1.1rem;
  line-height: 1.6;
  margin-bottom: 1.5rem;
`;

const Button = styled.button`
  background: ${props => props.primary ? props.theme.primaryButton || '#0078d4' : 'transparent'};
  color: ${props => props.primary ? '#fff' : props.theme.secondaryText || '#555'};
  border: 2px solid ${props => props.primary ? props.theme.primaryButton || '#0078d4' : props.theme.secondaryButton || '#ddd'};
  border-radius: 4px;
  padding: 0.5rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  margin-right: 1rem;
  margin-bottom: 1rem;

  &:hover {
    background: ${props => props.primary 
      ? props.theme.primaryButtonHover || '#0062a8' 
      : props.theme.secondaryButtonHover || '#f5f5f5'};
    transform: translateY(-2px);
  }

  ${props => props.pulse && css`
    animation: ${pulse} 2s infinite ease-in-out;
  `}
`;

const Grid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
`;

const FeatureCard = styled.div`
  background: ${props => props.theme.cardBackground || '#fff'};
  border-radius: 8px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  transition: all 0.3s ease;
  border-top: 4px solid ${props => props.theme.accentColor || '#0078d4'};

  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15);
  }
`;

const FeatureTitle = styled.h3`
  color: ${props => props.theme.primaryText || '#333'};
  font-size: 1.3rem;
  margin-bottom: 1rem;
`;

const FeatureDescription = styled.p`
  color: ${props => props.theme.secondaryText || '#555'};
  font-size: 1rem;
  line-height: 1.5;
`;

const Icon = styled.div`
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: ${props => props.theme.accentColor || '#0078d4'};
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1rem;
  color: white;
  font-size: 1.5rem;

  ${props => props.rotating && css`
    animation: ${rotate} 3s linear infinite;
  `}
`;

const ResultsContainer = styled.div`
  margin-top: 2rem;
  display: ${props => props.show ? 'block' : 'none'};
  animation: ${fadeIn} 0.5s ease-in-out;
`;

const ResultItem = styled.div`
  padding: 1rem;
  border-radius: 4px;
  margin-bottom: 1rem;
  background: ${props => {
    switch(props.severity) {
      case 'high':
        return 'rgba(220, 53, 69, 0.1)';
      case 'medium':
        return 'rgba(255, 193, 7, 0.1)';
      case 'low':
        return 'rgba(40, 167, 69, 0.1)';
      default:
        return 'rgba(0, 123, 255, 0.1)';
    }
  }};
  border-left: 4px solid ${props => {
    switch(props.severity) {
      case 'high':
        return '#dc3545';
      case 'medium':
        return '#ffc107';
      case 'low':
        return '#28a745';
      default:
        return '#0078d4';
    }
  }};
`;

const ResultTitle = styled.h4`
  margin: 0 0 0.5rem 0;
  color: ${props => props.theme.primaryText || '#333'};
`;

const ResultDescription = styled.p`
  margin: 0;
  color: ${props => props.theme.secondaryText || '#555'};
`;

const LoadingSpinner = styled.div`
  display: inline-block;
  width: 2rem;
  height: 2rem;
  border: 4px solid rgba(0, 0, 0, 0.1);
  border-radius: 50%;
  border-top-color: ${props => props.theme.accentColor || '#0078d4'};
  animation: ${rotate} 1s linear infinite;
  margin-right: 1rem;
`;

function SecurityAnalyzer() {
  const [isScanning, setIsScanning] = useState(false);
  const [scanComplete, setScanComplete] = useState(false);
  const [vulnerabilities, setVulnerabilities] = useState([]);
  const navigate = useNavigate();

  const startScan = () => {
    setIsScanning(true);
    setScanComplete(false);

    // Simulating a scan with timeout
    setTimeout(() => {
      setIsScanning(false);
      setScanComplete(true);
      setVulnerabilities([
        {
          id: 1,
          title: 'SQL Injection Vulnerability',
          description: 'Found potential SQL injection in database_export.py where user input is directly used in query construction.',
          severity: 'high',
          location: 'backend/api/database_export.py'
        },
        {
          id: 2,
          title: 'Insecure Deserialization',
          description: 'Detected use of pickle.dump with potential user data in app.py.',
          severity: 'high',
          location: 'backend/app.py'
        },
        {
          id: 3,
          title: 'Command Injection Risk',
          description: 'Subprocess with shell=True found in download_endpoints.py.',
          severity: 'medium',
          location: 'backend/api/download_endpoints.py'
        },
        {
          id: 4,
          title: 'NaN Injection Vulnerability',
          description: 'Direct float() conversion of user input in multiple API endpoints.',
          severity: 'medium',
          location: 'Multiple files'
        },
        {
          id: 5,
          title: 'Vulnerable Dependencies',
          description: 'Several npm packages may have known vulnerabilities.',
          severity: 'low',
          location: 'package.json'
        }
      ]);
    }, 3000);
  };

  const runFixScript = () => {
    // This would trigger the server-side fix script
    alert('Running fix_all_security_vulnerabilities.py script...');
    navigate('/security-analyzer');
  };

  return (
    <PageContainer>
      <PageHeader title="Security Analyzer" subtitle="Scan your application for potential security vulnerabilities" />

      <Container>
        <Card>
          <Title>Security Scanner</Title>
          <Description>
            Run a scan to check for potential security risks in your application. Scans are typically completed in under a minute and provide detailed information about any vulnerabilities found.
          </Description>

          {!isScanning && !scanComplete && (
            <Button primary onClick={startScan} pulse>Start Security Scan</Button>
          )}

          {isScanning && (
            <div>
              <LoadingSpinner />
              <span>Scanning application for vulnerabilities...</span>
            </div>
          )}

          <ResultsContainer show={scanComplete}>
            <Title>Scan Results</Title>
            <Description>
              {vulnerabilities.length > 0 
                ? `Found ${vulnerabilities.length} potential security vulnerabilities in your application.` 
                : 'No security vulnerabilities were found in your application.'}
            </Description>

            {vulnerabilities.map(vuln => (
              <ResultItem key={vuln.id} severity={vuln.severity}>
                <ResultTitle>{vuln.title}</ResultTitle>
                <ResultDescription>{vuln.description}</ResultDescription>
                <small>Location: {vuln.location}</small>
              </ResultItem>
            ))}

            {vulnerabilities.length > 0 && (
              <Button primary onClick={runFixScript}>Run Fix Script</Button>
            )}
          </ResultsContainer>
        </Card>

        <Title>Security Features</Title>
        <Grid>
          <FeatureCard>
            <Icon><i className="fas fa-shield-alt"></i></Icon>
            <FeatureTitle>Real-time Protection</FeatureTitle>
            <FeatureDescription>
              Monitor your application in real-time for suspicious activities and potential security threats.
            </FeatureDescription>
          </FeatureCard>

          <FeatureCard>
            <Icon rotating><i className="fas fa-sync"></i></Icon>
            <FeatureTitle>Automated Scans</FeatureTitle>
            <FeatureDescription>
              Schedule regular security scans to ensure your application remains secure as it evolves.
            </FeatureDescription>
          </FeatureCard>

          <FeatureCard>
            <Icon><i className="fas fa-code"></i></Icon>
            <FeatureTitle>Code Analysis</FeatureTitle>
            <FeatureDescription>
              Static code analysis identifies potential vulnerabilities before they become exploitable.
            </FeatureDescription>
          </FeatureCard>

          <FeatureCard>
            <Icon><i className="fas fa-robot"></i></Icon>
            <FeatureTitle>AI Threat Detection</FeatureTitle>
            <FeatureDescription>
              Advanced AI algorithms detect unusual patterns and zero-day threats that traditional scanners might miss.
            </FeatureDescription>
          </FeatureCard>
        </Grid>
      </Container>
    </PageContainer>
  );
}

export default SecurityAnalyzer;