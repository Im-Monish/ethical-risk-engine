/**
 * API Service
 * Handles all backend communication
 */

import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000, // 30 seconds
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      // Server responded with error
      console.error('API Error:', error.response.data);
    } else if (error.request) {
      // Request made but no response
      console.error('Network Error:', error.request);
    } else {
      // Other errors
      console.error('Error:', error.message);
    }
    return Promise.reject(error);
  }
);

/**
 * Analyze text for ethical risks
 */
export const analyzeText = async (text) => {
  try {
    const response = await api.post('/analyze', { text });
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Failed to analyze text' };
  }
};

/**
 * Quick risk check
 */
export const quickCheck = async (text) => {
  try {
    const response = await api.post('/quick-check', { text });
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Failed to perform quick check' };
  }
};

/**
 * Generate PDF report
 */
export const generateReport = async (analysisResults) => {
  try {
    const response = await api.post('/generate-report', 
      { analysis_results: analysisResults },
      { responseType: 'blob' }
    );
    
    // Create download link
    const url = window.URL.createObjectURL(new Blob([response.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', `ethical_risk_report_${Date.now()}.pdf`);
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.URL.revokeObjectURL(url);
    
    return { success: true };
  } catch (error) {
    throw error.response?.data || { error: 'Failed to generate report' };
  }
};

/**
 * Get risk categories
 */
export const getRiskCategories = async () => {
  try {
    const response = await api.get('/categories');
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Failed to fetch categories' };
  }
};

/**
 * Health check
 */
export const healthCheck = async () => {
  try {
    const response = await api.get('/health');
    return response.data;
  } catch (error) {
    throw error;
  }
};

export default api;