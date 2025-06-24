import React, { useState, useEffect } from 'react';
import styled, { keyframes } from 'styled-components';

const fadeIn = keyframes`
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
`;

const Container = styled.div`
  animation: ${fadeIn} 0.6s ease-out;
`;

const Header = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
`;

const Title = styled.h2`
  color: white;
  font-size: 2rem;
  margin: 0;
`;

const AddButton = styled.button`
  background: linear-gradient(45deg, #00f5ff, #ff00f5);
  border: none;
  border-radius: 12px;
  padding: 12px 24px;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 30px rgba(0, 245, 255, 0.4);
  }
`;

const DevicesGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
`;

const DeviceCard = styled.div`
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 20px;
  transition: all 0.3s ease;

  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
  }
`;

const DeviceHeader = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
`;

const DeviceName = styled.h3`
  color: white;
  margin: 0;
  font-size: 1.2rem;
`;

const DeviceStatus = styled.span`
  background: ${props => props.$status === 'active' ? 'rgba(0, 255, 0, 0.2)' : 'rgba(255, 0, 0, 0.2)'};
  color: ${props => props.$status === 'active' ? '#51cf66' : '#ff6b6b'};
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
`;

const DeviceInfo = styled.div`
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 15px;
`;

const InfoRow = styled.div`
  display: flex;
  justify-content: space-between;
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;
`;

const InfoLabel = styled.span`
  color: rgba(255, 255, 255, 0.6);
`;

const ThreatCounter = styled.div`
  background: rgba(255, 165, 0, 0.1);
  border: 1px solid rgba(255, 165, 0, 0.3);
  border-radius: 8px;
  padding: 10px;
  text-align: center;
  margin-bottom: 15px;
`;

const ThreatCount = styled.div`
  color: #ffa502;
  font-size: 1.5rem;
  font-weight: 700;
`;

const ThreatLabel = styled.div`
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.8rem;
`;

const ActionButtons = styled.div`
  display: flex;
  gap: 10px;
`;

const ActionButton = styled.button`
  background: ${props => props.$variant === 'danger' ? 'rgba(255, 0, 0, 0.2)' : 'rgba(255, 255, 255, 0.1)'};
  border: 1px solid ${props => props.$variant === 'danger' ? 'rgba(255, 0, 0, 0.3)' : 'rgba(255, 255, 255, 0.2)'};
  color: ${props => props.$variant === 'danger' ? '#ff6b6b' : 'white'};
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.3s ease;

  &:hover {
    background: ${props => props.$variant === 'danger' ? 'rgba(255, 0, 0, 0.3)' : 'rgba(255, 255, 255, 0.2)'};
  }
`;

const Modal = styled.div`
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
`;

const ModalContent = styled.div`
  background: rgba(15, 15, 35, 0.95);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 20px;
  padding: 30px;
  width: 90%;
  max-width: 500px;
`;

const ModalTitle = styled.h3`
  color: white;
  margin-bottom: 20px;
  font-size: 1.4rem;
`;

const Form = styled.form`
  display: flex;
  flex-direction: column;
  gap: 15px;
`;

const InputGroup = styled.div`
  display: flex;
  flex-direction: column;
  gap: 5px;
`;

const Label = styled.label`
  color: rgba(255, 255, 255, 0.9);
  font-size: 0.9rem;
`;

const Input = styled.input`
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  padding: 12px;
  color: white;
  font-size: 1rem;

  &:focus {
    outline: none;
    border-color: #00f5ff;
    box-shadow: 0 0 15px rgba(0, 245, 255, 0.3);
  }

  &::placeholder {
    color: rgba(255, 255, 255, 0.5);
  }
`;

const Select = styled.select`
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  padding: 12px;
  color: white;
  font-size: 1rem;

  &:focus {
    outline: none;
    border-color: #00f5ff;
  }

  option {
    background: #1a1a3e;
    color: white;
  }
`;

const ModalButtons = styled.div`
  display: flex;
  gap: 15px;
  justify-content: flex-end;
  margin-top: 20px;
`;

const EmptyState = styled.div`
  text-align: center;
  padding: 60px 20px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 16px;
  border: 1px solid rgba(255, 255, 255, 0.1);
`;

const EmptyTitle = styled.h3`
  color: white;
  margin-bottom: 10px;
`;

const EmptyText = styled.p`
  color: rgba(255, 255, 255, 0.6);
  margin-bottom: 20px;
`;

export default function DeviceManager({ user }) {
  const [devices, setDevices] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showAddModal, setShowAddModal] = useState(false);
  const [newDevice, setNewDevice] = useState({
    device_name: '',
    device_type: 'laptop',
    ip_address: '',
    mac_address: '',
    operating_system: ''
  });

  useEffect(() => {
    fetchDevices();
  }, []);

  const fetchDevices = async () => {
    try {
      const token = localStorage.getItem('auth_token');
      const response = await fetch('/api/dashboard/devices', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.ok) {
        const data = await response.json();
        setDevices(data.devices || []);
      }
    } catch (error) {
      console.error('Failed to fetch devices:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAddDevice = async (e) => {
    e.preventDefault();
    
    try {
      const token = localStorage.getItem('auth_token');
      const response = await fetch('/api/dashboard/devices', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(newDevice)
      });

      if (response.ok) {
        setShowAddModal(false);
        setNewDevice({
          device_name: '',
          device_type: 'laptop',
          ip_address: '',
          mac_address: '',
          operating_system: ''
        });
        fetchDevices(); // Refresh the list
      }
    } catch (error) {
      console.error('Failed to add device:', error);
    }
  };

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setNewDevice(prev => ({
      ...prev,
      [name]: value
    }));
  };

  if (loading) {
    return (
      <Container>
        <div style={{ textAlign: 'center', color: 'rgba(255, 255, 255, 0.7)' }}>
          Loading devices...
        </div>
      </Container>
    );
  }

  return (
    <Container>
      <Header>
        <Title>Device Manager</Title>
        <AddButton onClick={() => setShowAddModal(true)}>
          Add Device
        </AddButton>
      </Header>

      {devices.length === 0 ? (
        <EmptyState>
          <EmptyTitle>No Devices Registered</EmptyTitle>
          <EmptyText>
            Add your devices to start monitoring and protecting them with our quantum defense systems.
          </EmptyText>
          <AddButton onClick={() => setShowAddModal(true)}>
            Add Your First Device
          </AddButton>
        </EmptyState>
      ) : (
        <DevicesGrid>
          {devices.map((device) => (
            <DeviceCard key={device.id}>
              <DeviceHeader>
                <DeviceName>{device.name}</DeviceName>
                <DeviceStatus $status={device.is_active ? 'active' : 'inactive'}>
                  {device.is_active ? 'Protected' : 'Offline'}
                </DeviceStatus>
              </DeviceHeader>

              <DeviceInfo>
                <InfoRow>
                  <InfoLabel>Type:</InfoLabel>
                  <span>{device.type}</span>
                </InfoRow>
                <InfoRow>
                  <InfoLabel>IP Address:</InfoLabel>
                  <span>{device.ip_address || 'N/A'}</span>
                </InfoRow>
                <InfoRow>
                  <InfoLabel>OS:</InfoLabel>
                  <span>{device.operating_system || 'Unknown'}</span>
                </InfoRow>
                <InfoRow>
                  <InfoLabel>Last Seen:</InfoLabel>
                  <span>{new Date(device.last_seen).toLocaleDateString()}</span>
                </InfoRow>
              </DeviceInfo>

              <ThreatCounter>
                <ThreatCount>{device.threat_count || 0}</ThreatCount>
                <ThreatLabel>Threats Blocked</ThreatLabel>
              </ThreatCounter>

              <ActionButtons>
                <ActionButton>Scan</ActionButton>
                <ActionButton>Settings</ActionButton>
                <ActionButton $variant="danger">Remove</ActionButton>
              </ActionButtons>
            </DeviceCard>
          ))}
        </DevicesGrid>
      )}

      {showAddModal && (
        <Modal onClick={() => setShowAddModal(false)}>
          <ModalContent onClick={(e) => e.stopPropagation()}>
            <ModalTitle>Add New Device</ModalTitle>
            <Form onSubmit={handleAddDevice}>
              <InputGroup>
                <Label>Device Name</Label>
                <Input
                  type="text"
                  name="device_name"
                  value={newDevice.device_name}
                  onChange={handleInputChange}
                  placeholder="e.g., My Laptop"
                  required
                />
              </InputGroup>

              <InputGroup>
                <Label>Device Type</Label>
                <Select
                  name="device_type"
                  value={newDevice.device_type}
                  onChange={handleInputChange}
                >
                  <option value="laptop">Laptop</option>
                  <option value="desktop">Desktop</option>
                  <option value="mobile">Mobile Device</option>
                  <option value="tablet">Tablet</option>
                  <option value="server">Server</option>
                  <option value="iot">IoT Device</option>
                </Select>
              </InputGroup>

              <InputGroup>
                <Label>IP Address (Optional)</Label>
                <Input
                  type="text"
                  name="ip_address"
                  value={newDevice.ip_address}
                  onChange={handleInputChange}
                  placeholder="e.g., 192.168.1.100"
                />
              </InputGroup>

              <InputGroup>
                <Label>MAC Address (Optional)</Label>
                <Input
                  type="text"
                  name="mac_address"
                  value={newDevice.mac_address}
                  onChange={handleInputChange}
                  placeholder="e.g., 00:1B:44:11:3A:B7"
                />
              </InputGroup>

              <InputGroup>
                <Label>Operating System (Optional)</Label>
                <Input
                  type="text"
                  name="operating_system"
                  value={newDevice.operating_system}
                  onChange={handleInputChange}
                  placeholder="e.g., Windows 11, macOS, Linux"
                />
              </InputGroup>

              <ModalButtons>
                <ActionButton type="button" onClick={() => setShowAddModal(false)}>
                  Cancel
                </ActionButton>
                <AddButton type="submit">
                  Add Device
                </AddButton>
              </ModalButtons>
            </Form>
          </ModalContent>
        </Modal>
      )}
    </Container>
  );
}