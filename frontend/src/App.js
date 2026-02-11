/**
 * Main App Component
 * Ethical Risk Assessment Engine
 */

import React, { useState, useEffect } from 'react';
import './App.css';
import { analyzeText, generateReport, healthCheck } from './services/api';
import InputPanel from './components/InputPanel';
import ResultsDashboard from './components/ResultsDashboard';
import LoadingSpinner from './components/LoadingSpinner';
import Header from './components/Header';

/* ================= ICONS (INLINE SVG) ================= */

const AlertCircleIcon = ({ size = 20 }) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
  >
    <circle cx="12" cy="12" r="10" />
    <line x1="12" y1="8" x2="12" y2="12" />
    <line x1="12" y1="16" x2="12.01" y2="16" />
  </svg>
);

const CheckCircleIcon = ({ size = 20 }) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
  >
    <path d="M9 12l2 2 4-4" />
    <circle cx="12" cy="12" r="10" />
  </svg>
);

/* ================= APP COMPONENT ================= */

function App() {
  const [inputText, setInputText] = useState('');
  const [analysisResults, setAnalysisResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [backendStatus, setBackendStatus] = useState('checking');

  // Check backend health on mount
  useEffect(() => {
    checkBackendHealth();
  }, []);

  const checkBackendHealth = async () => {
    try {
      await healthCheck();
      setBackendStatus('healthy');
    } catch (err) {
      setBackendStatus('error');
    }
  };

  const handleAnalyze = async () => {
    if (!inputText.trim()) {
      setError('Please enter some text to analyze');
      return;
    }

    if (inputText.trim().length < 10) {
      setError('Text must be at least 10 characters long');
      return;
    }

    setLoading(true);
    setError(null);
    setAnalysisResults(null);

    try {
      const results = await analyzeText(inputText);

      if (results.success) {
        setAnalysisResults(results);
      } else {
        setError(results.error || 'Analysis failed');
      }
    } catch (err) {
      setError(err.error || 'Failed to analyze text. Please try again.');
      console.error('Analysis error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadReport = async () => {
    if (!analysisResults) return;

    try {
      setLoading(true);
      await generateReport(analysisResults);
    } catch (err) {
      setError('Failed to generate report. Please try again.');
      console.error('Report generation error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => {
    setInputText('');
    setAnalysisResults(null);
    setError(null);
  };

  return (
    <div className="App">
      <Header />

      {/* Backend Status Banner */}
      {backendStatus === 'error' && (
        <div className="status-banner error">
          <AlertCircleIcon size={20} />
          <span>
            Backend server is not responding. Please ensure the backend is
            running on port 5000.
          </span>
        </div>
      )}

      {backendStatus === 'healthy' && !analysisResults && (
        <div className="status-banner success">
          <CheckCircleIcon size={20} />
          <span>System ready for analysis</span>
        </div>
      )}

      <div className="container">
        {/* Error Display */}
        {error && (
          <div className="error-message">
            <AlertCircleIcon size={20} />
            <span>{error}</span>
          </div>
        )}

        {/* Input Panel */}
        <InputPanel
          inputText={inputText}
          setInputText={setInputText}
          onAnalyze={handleAnalyze}
          onClear={handleClear}
          loading={loading}
          disabled={backendStatus !== 'healthy'}
        />

        {/* Loading State */}
        {loading && <LoadingSpinner />}

        {/* Results Dashboard */}
        {analysisResults && !loading && (
          <ResultsDashboard
            results={analysisResults}
            onDownloadReport={handleDownloadReport}
          />
        )}
      </div>

      {/* Footer */}
      <footer className="footer">
        <p>
          Ethical Risk Assessment Engine v1.0 | Powered by NLP & Machine
          Learning |
          {backendStatus === 'healthy' && (
            <span className="status-dot healthy"></span>
          )}
          {backendStatus === 'error' && (
            <span className="status-dot error"></span>
          )}
        </p>
      </footer>
    </div>
  );
}

export default App;
