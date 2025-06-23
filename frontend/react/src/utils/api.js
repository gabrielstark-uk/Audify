/**
 * Ultra-Fast API utility functions with zero-latency optimization
 */

import fastApiClient from './FastApiClient.js';
import zeroLatencyOptimizer from './ZeroLatencyOptimizer.js';

const API_BASE_URL = '/api';

// Enhanced API client with fetch fallback and error handling
const createApiRequest = async (url, options = {}) => {
  const method = options.method || 'GET';
  const headers = {
    'Accept': 'application/json',
    ...(method === 'POST' || method === 'PUT' ? { 'Content-Type': 'application/json' } : {}),
    ...options.headers
  };

  // Try native fetch first (works with Vite proxy)
  if (typeof fetch !== 'undefined') {
    try {
      const response = await fetch(url, {
        method,
        headers,
        body: options.body || undefined,
        credentials: 'same-origin'
      });
      
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }
      
      const contentType = response.headers.get('content-type');
      if (contentType && contentType.includes('application/json')) {
        return await response.json();
      }
      return await response.text();
    } catch (fetchError) {
      console.warn('Fetch failed, trying XMLHttpRequest:', fetchError.message);
      // Fall back to XMLHttpRequest
    }
  }

  // XMLHttpRequest fallback
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest();
    
    xhr.open(method, url, true);
    
    // Set headers
    Object.entries(headers).forEach(([key, value]) => {
      xhr.setRequestHeader(key, value);
    });
    
    xhr.timeout = 15000; // 15 second timeout
    
    xhr.onload = () => {
      if (xhr.status >= 200 && xhr.status < 300) {
        try {
          const contentType = xhr.getResponseHeader('content-type');
          if (contentType && contentType.includes('application/json')) {
            resolve(JSON.parse(xhr.responseText));
          } else {
            resolve(xhr.responseText);
          }
        } catch (e) {
          resolve(xhr.responseText);
        }
      } else {
        reject(new Error(`HTTP ${xhr.status}: ${xhr.statusText || 'Request failed'}`));
      }
    };
    
    xhr.onerror = () => reject(new Error('Network error'));
    xhr.ontimeout = () => reject(new Error('Request timeout'));
    
    xhr.send(options.body || null);
  });
};

/**
 * Make a high-performance request to the API with optimization
 * @param {string} endpoint - The API endpoint
 * @param {object} options - Request options
 * @returns {Promise} Response promise
 */
export const requestAPI = async (endpoint, options = {}) => {
  const url = `${API_BASE_URL}${endpoint}`;
  
  try {
    return await createApiRequest(url, {
      method: options.method || 'GET',
      headers: options.headers,
      body: options.body ? (typeof options.body === 'string' ? options.body : JSON.stringify(options.body)) : null
    });
  } catch (error) {
    console.error('API request failed:', error);
    throw error;
  }
};

/**
 * GET request helper
 * @param {string} endpoint - The API endpoint
 * @returns {Promise} Response promise
 */
export const apiGet = (endpoint) => {
  return requestAPI(endpoint, { method: 'GET' });
};

/**
 * POST request helper
 * @param {string} endpoint - The API endpoint
 * @param {object} data - Request data
 * @returns {Promise} Response promise
 */
export const apiPost = (endpoint, data) => {
  return requestAPI(endpoint, {
    method: 'POST',
    body: JSON.stringify(data),
  });
};

/**
 * PUT request helper
 * @param {string} endpoint - The API endpoint
 * @param {object} data - Request data
 * @returns {Promise} Response promise
 */
export const apiPut = (endpoint, data) => {
  return requestAPI(endpoint, {
    method: 'PUT',
    body: JSON.stringify(data),
  });
};

/**
 * DELETE request helper
 * @param {string} endpoint - The API endpoint
 * @returns {Promise} Response promise
 */
export const apiDelete = (endpoint) => {
  return requestAPI(endpoint, { method: 'DELETE' });
};