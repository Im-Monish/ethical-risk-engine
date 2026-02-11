/**
 * Loading Spinner Component
 */

import React from 'react';
import './LoadingSpinner.css';

const LoadingSpinner = () => {
  return (
    <div className="loading-container">
      <div className="spinner">
        <div className="spinner-ring"></div>
        <div className="spinner-ring"></div>
        <div className="spinner-ring"></div>
      </div>
      <div className="loading-text">
        <h3>Analyzing Ethical Risks...</h3>
        <p>Processing text with NLP and ML classification</p>
      </div>
    </div>
  );
};

export default LoadingSpinner;