/**
 * Risk Score Card Component
 * Visual display of risk score with circular progress
 */

import React from 'react';
import './RiskScoreCard.css';

const RiskScoreCard = ({ score, level, severity }) => {
  const radius = 70;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (score / 100) * circumference;

  const getColor = () => {
    switch (level) {
      case 'high':
        return '#e74c3c';
      case 'medium':
        return '#f39c12';
      case 'low':
        return '#27ae60';
      default:
        return '#95a5a6';
    }
  };

  const color = getColor();

  return (
    <div className="risk-score-card">
      <h3>Overall Risk Score</h3>
      
      <div className="score-circle-container">
        <svg width="180" height="180" className="score-circle">
          {/* Background circle */}
          <circle
            cx="90"
            cy="90"
            r={radius}
            fill="none"
            stroke="#e9ecef"
            strokeWidth="12"
          />
          
          {/* Progress circle */}
          <circle
            cx="90"
            cy="90"
            r={radius}
            fill="none"
            stroke={color}
            strokeWidth="12"
            strokeLinecap="round"
            strokeDasharray={circumference}
            strokeDashoffset={strokeDashoffset}
            transform="rotate(-90 90 90)"
            className="progress-circle"
          />
        </svg>
        
        <div className="score-content">
          <div className="score-number" style={{ color }}>
            {Math.round(score)}
          </div>
          <div className="score-max">/100</div>
        </div>
      </div>

      <div className={`risk-level-badge level-${level}`}>
        {severity}
      </div>

      <div className="score-legend">
        <div className="legend-item">
          <span className="legend-dot low"></span>
          <span>0-30 Low</span>
        </div>
        <div className="legend-item">
          <span className="legend-dot medium"></span>
          <span>31-65 Medium</span>
        </div>
        <div className="legend-item">
          <span className="legend-dot high"></span>
          <span>66-100 High</span>
        </div>
      </div>
    </div>
  );
};

export default RiskScoreCard;