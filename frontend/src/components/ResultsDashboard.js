/**
 * Results Dashboard Component
 * Main display container for analysis results
 */

import React from 'react';
import './ResultsDashboard.css';
import RiskScoreCard from './RiskScoreCard';
import RiskDetailsTable from './RiskDetailsTable';
import RecommendationsList from './RecommendationsList';

const ResultsDashboard = ({ results }) => {
  if (!results) {
    return null;
  }

  const { overall_score, severity, risk_categories, recommendations } = results;

  return (
    <div className="results-dashboard">
      <div className="dashboard-header">
        <h2>Ethical Risk Analysis Results</h2>
      </div>

      {/* Overall Risk Score */}
      <RiskScoreCard score={overall_score} severity={severity} />

      {/* Risk Category Details */}
      <RiskDetailsTable categories={risk_categories} />

      {/* Recommendations */}
      <RecommendationsList recommendations={recommendations} />
    </div>
  );
};

export default ResultsDashboard;