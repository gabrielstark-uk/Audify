/**
 * Browser Compatible API Client
 * Handles browser-specific fetch compatibility issues with backend servers
 */

class BrowserCompatibleAPI {
  constructor() {
    this.baseURL = '/api';
    this.timeout = 15000;
  }

  /**
   * Make a browser-compatible API request
   */
  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    const method = options.method || 'GET';
    
    // Create request configuration that works across all browsers
    const requestConfig = {
      method,
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        'Cache-Control': 'no-cache',
        'Pragma': 'no-cache'
      },
      mode: 'cors',
      credentials: 'same-origin',
      cache: 'no-cache'
    };

    if (options.body) {
      requestConfig.body = JSON.stringify(options.body);
    }

    try {
      // Use AbortController for timeout handling
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), this.timeout);
      
      requestConfig.signal = controller.signal;

      const response = await fetch(url, requestConfig);
      clearTimeout(timeoutId);
      
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }

      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        return await response.json();
      }
      
      return await response.text();
    } catch (error) {
      if (error.name === 'AbortError') {
        throw new Error('Request timeout');
      }
      throw error;
    }
  }

  // Specific methods for dashboard endpoints
  async get24HourNeutralizationStatus() {
    return this.request('/24-7-neutralization/status');
  }

  async getQuantumNeutralizationStats() {
    return this.request('/quantum/neutralization-stats');
  }

  async getActiveThreats() {
    return this.request('/defense/active-threats');
  }

  async getSystemHealth() {
    return this.request('/security/system-health');
  }

  async getRecentThreats() {
    return this.request('/threats/recent');
  }

  async getSystemStatus() {
    return this.request('/security/system-status');
  }

  async getLaserDefenseStatus() {
    return this.request('/ada-laser/status');
  }

  async getPhoneTrackerStatus() {
    return this.request('/phone-tracker/status');
  }

  async getWirelessStatus() {
    return this.request('/wireless/status');
  }
}

// Create singleton instance
const browserAPI = new BrowserCompatibleAPI();

export default browserAPI;