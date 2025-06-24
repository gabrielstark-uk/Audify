import React, { useState, useEffect } from 'react';
import styled, { keyframes } from 'styled-components';

const pulse = keyframes`
  0% { transform: scale(1); }
  50% { transform: scale(1.05); }
  100% { transform: scale(1); }
`;

const Container = styled.div`
  display: flex;
  flex-direction: column;
  gap: 30px;
`;

const Title = styled.h2`
  color: white;
  font-size: 2rem;
  margin: 0;
  text-align: center;
`;

const Subtitle = styled.p`
  color: rgba(255, 255, 255, 0.7);
  font-size: 1.1rem;
  text-align: center;
  margin: 0;
`;

const PlansGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 25px;
  margin-top: 20px;
`;

const PlanCard = styled.div`
  background: ${props => props.$featured ? 
    'linear-gradient(135deg, rgba(0, 245, 255, 0.1) 0%, rgba(255, 0, 245, 0.1) 100%)' :
    'rgba(255, 255, 255, 0.05)'
  };
  backdrop-filter: blur(20px);
  border: ${props => props.$featured ? 
    '2px solid rgba(0, 245, 255, 0.5)' :
    '1px solid rgba(255, 255, 255, 0.1)'
  };
  border-radius: 20px;
  padding: 30px;
  position: relative;
  transition: all 0.3s ease;
  animation: ${props => props.$featured ? pulse : 'none'} 3s infinite;

  &:hover {
    transform: translateY(-10px);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
  }
`;

const FeaturedBadge = styled.div`
  position: absolute;
  top: -10px;
  left: 50%;
  transform: translateX(-50%);
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  color: white;
  padding: 8px 20px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 600;
`;

const PlanName = styled.h3`
  color: white;
  font-size: 1.5rem;
  margin: 0 0 10px 0;
  text-align: center;
`;

const PlanDescription = styled.p`
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.9rem;
  text-align: center;
  margin-bottom: 20px;
  line-height: 1.4;
`;

const PriceSection = styled.div`
  text-align: center;
  margin-bottom: 25px;
`;

const Price = styled.div`
  font-size: 2.5rem;
  font-weight: 700;
  color: #00f5ff;
  margin-bottom: 5px;
`;

const PriceUnit = styled.span`
  font-size: 1rem;
  color: rgba(255, 255, 255, 0.6);
`;

const Savings = styled.div`
  color: #51cf66;
  font-size: 0.9rem;
  font-weight: 500;
`;

const FeaturesList = styled.ul`
  list-style: none;
  padding: 0;
  margin: 0 0 25px 0;
`;

const FeatureItem = styled.li`
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 12px;
  font-size: 0.9rem;
  display: flex;
  align-items: center;
  gap: 10px;
  
  &:before {
    content: '✓';
    color: #51cf66;
    font-weight: bold;
    font-size: 1rem;
  }
`;

const LimitsSection = styled.div`
  background: rgba(255, 255, 255, 0.05);
  border-radius: 12px;
  padding: 15px;
  margin-bottom: 25px;
`;

const LimitItem = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;

  &:last-child {
    margin-bottom: 0;
  }
`;

const LimitLabel = styled.span`
  color: rgba(255, 255, 255, 0.6);
`;

const LimitValue = styled.span`
  color: #00f5ff;
  font-weight: 500;
`;

const BenefitsSection = styled.div`
  margin-bottom: 25px;
`;

const BenefitItem = styled.div`
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;
`;

const BenefitIcon = styled.span`
  color: ${props => props.$active ? '#51cf66' : '#666'};
  font-size: 1rem;
`;

const SelectButton = styled.button`
  width: 100%;
  background: ${props => props.$current ? 
    'rgba(0, 255, 0, 0.2)' :
    props.$featured ? 
      'linear-gradient(45deg, #00f5ff, #ff00f5)' :
      'rgba(255, 255, 255, 0.1)'
  };
  border: ${props => props.$current ? 
    '1px solid rgba(0, 255, 0, 0.5)' :
    'none'
  };
  color: white;
  padding: 15px;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 600;
  cursor: ${props => props.$current ? 'default' : 'pointer'};
  transition: all 0.3s ease;

  &:hover {
    ${props => !props.$current && `
      transform: translateY(-2px);
      box-shadow: 0 10px 30px rgba(0, 245, 255, 0.4);
    `}
  }

  &:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
`;

const CurrentPlan = styled.div`
  background: rgba(0, 255, 0, 0.1);
  border: 1px solid rgba(0, 255, 0, 0.3);
  border-radius: 12px;
  padding: 15px;
  text-align: center;
  margin-bottom: 20px;
`;

const CurrentPlanText = styled.div`
  color: #51cf66;
  font-weight: 500;
`;

const EmptyState = styled.div`
  text-align: center;
  color: rgba(255, 255, 255, 0.6);
  padding: 40px;
  font-size: 1.1rem;
`;

export default function PricingPlans({ user }) {
  const [plans, setPlans] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPlans();
  }, []);

  const fetchPlans = async () => {
    try {
      const response = await fetch('/api/pricing/plans');
      if (response.ok) {
        const data = await response.json();
        setPlans(data.plans || []);
      }
    } catch (error) {
      console.error('Failed to fetch plans:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSelectPlan = (planName) => {
    console.log('Selected plan:', planName);
    // Implement plan selection logic here
    // This would typically redirect to a payment flow
  };

  if (loading) {
    return (
      <Container>
        <EmptyState>Loading pricing plans...</EmptyState>
      </Container>
    );
  }

  const currentPlan = user?.subscription_plan || 'free';

  return (
    <Container>
      <Title>Quantum Security Pricing Plans</Title>
      <Subtitle>
        Choose the perfect protection level for your digital security needs
      </Subtitle>

      <PlansGrid>
        {plans.map((plan, index) => {
          const isCurrent = plan.plan_name === currentPlan;
          const isFeatured = plan.plan_name === 'enterprise';
          
          return (
            <PlanCard key={plan.plan_name} $featured={isFeatured}>
              {isFeatured && <FeaturedBadge>Most Popular</FeaturedBadge>}
              
              {isCurrent && (
                <CurrentPlan>
                  <CurrentPlanText>Your Current Plan</CurrentPlanText>
                </CurrentPlan>
              )}

              <PlanName>{plan.display_name}</PlanName>
              <PlanDescription>{plan.description}</PlanDescription>

              <PriceSection>
                <Price>
                  ${plan.pricing.monthly}
                  <PriceUnit>/month</PriceUnit>
                </Price>
                {plan.pricing.yearly_savings > 0 && (
                  <Savings>Save ${plan.pricing.yearly_savings}/year with annual billing</Savings>
                )}
              </PriceSection>

              <LimitsSection>
                <LimitItem>
                  <LimitLabel>Devices:</LimitLabel>
                  <LimitValue>{plan.limits.max_devices}</LimitValue>
                </LimitItem>
                <LimitItem>
                  <LimitLabel>API Calls:</LimitLabel>
                  <LimitValue>{plan.limits.api_calls}</LimitValue>
                </LimitItem>
              </LimitsSection>

              <FeaturesList>
                {plan.features.map((feature, idx) => (
                  <FeatureItem key={idx}>{feature}</FeatureItem>
                ))}
              </FeaturesList>

              <BenefitsSection>
                <BenefitItem>
                  <BenefitIcon $active={plan.benefits.priority_support}>
                    {plan.benefits.priority_support ? '⚡' : '📧'}
                  </BenefitIcon>
                  {plan.benefits.priority_support ? 'Priority Support' : 'Email Support'}
                </BenefitItem>
                <BenefitItem>
                  <BenefitIcon $active={plan.benefits.quantum_access}>
                    {plan.benefits.quantum_access ? '🔬' : '❌'}
                  </BenefitIcon>
                  Quantum Features
                </BenefitItem>
                <BenefitItem>
                  <BenefitIcon $active={plan.benefits.temporal_access}>
                    {plan.benefits.temporal_access ? '⏰' : '❌'}
                  </BenefitIcon>
                  Temporal Defense
                </BenefitItem>
                <BenefitItem>
                  <BenefitIcon $active={plan.benefits.consciousness_access}>
                    {plan.benefits.consciousness_access ? '🧠' : '❌'}
                  </BenefitIcon>
                  Consciousness Interface
                </BenefitItem>
              </BenefitsSection>

              <SelectButton 
                $current={isCurrent}
                $featured={isFeatured}
                onClick={() => handleSelectPlan(plan.plan_name)}
                disabled={isCurrent}
              >
                {isCurrent ? 'Current Plan' : 
                 plan.pricing.monthly === 0 ? 'Get Started Free' : 
                 'Upgrade Now'}
              </SelectButton>
            </PlanCard>
          );
        })}
      </PlansGrid>
    </Container>
  );
}