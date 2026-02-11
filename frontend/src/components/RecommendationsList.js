/**
 * Recommendations List Component
 * Display actionable recommendations
 */

import React, { useState } from 'react';
import './RecommendationsList.css';

// Simple icon components
const LightbulbIcon = () => (
  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="M9 18h6"></path>
    <path d="M10 22h4"></path>
    <path d="M15.09 14c.18-.98.65-1.74 1.41-2.5A4.65 4.65 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .23 2.23 1.5 3.5A4.61 4.61 0 0 1 8.91 14"></path>
  </svg>
);

const FilterIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon>
  </svg>
);

const AlertCircleIcon = () => (
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <circle cx="12" cy="12" r="10"></circle>
    <line x1="12" y1="8" x2="12" y2="12"></line>
    <line x1="12" y1="16" x2="12.01" y2="16"></line>
  </svg>
);

const AlertTriangleIcon = () => (
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"></path>
    <line x1="12" y1="9" x2="12" y2="13"></line>
    <line x1="12" y1="17" x2="12.01" y2="17"></line>
  </svg>
);

const InfoIcon = () => (
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <circle cx="12" cy="12" r="10"></circle>
    <line x1="12" y1="16" x2="12" y2="12"></line>
    <line x1="12" y1="8" x2="12.01" y2="8"></line>
  </svg>
);

const RecommendationsList = ({ recommendations }) => {
  const [filterPriority, setFilterPriority] = useState('all');
  const [filterCategory, setFilterCategory] = useState('all');

  if (!recommendations || recommendations.length === 0) {
    return (
      <div className="recommendations-list">
        <div className="section-header">
          <LightbulbIcon />
          <h3>Recommendations</h3>
        </div>
        <p className="no-recommendations">No recommendations available.</p>
      </div>
    );
  }

  // Get unique categories
  const categories = ['all', ...new Set(recommendations.map(r => r.category))];

  // Filter recommendations
  const filteredRecommendations = recommendations.filter(rec => {
    const priorityMatch = filterPriority === 'all' || rec.priority === filterPriority;
    const categoryMatch = filterCategory === 'all' || rec.category === filterCategory;
    return priorityMatch && categoryMatch;
  });

  const getPriorityIcon = (priority) => {
    switch (priority) {
      case 'critical':
        return <AlertCircleIcon />;
      case 'high':
        return <AlertTriangleIcon />;
      case 'medium':
        return <InfoIcon />;
      default:
        return <InfoIcon />;
    }
  };

  return (
    <div className="recommendations-list">
      <div className="section-header">
        <LightbulbIcon />
        <h3>Recommendations ({filteredRecommendations.length})</h3>
      </div>

      <div className="filter-controls">
        <div className="filter-group">
          <FilterIcon />
          <select
            value={filterPriority}
            onChange={(e) => setFilterPriority(e.target.value)}
            className="filter-select"
          >
            <option value="all">All Priorities</option>
            <option value="critical">Critical</option>
            <option value="high">High</option>
            <option value="medium">Medium</option>
            <option value="low">Low</option>
          </select>
        </div>

        <div className="filter-group">
          <FilterIcon />
          <select
            value={filterCategory}
            onChange={(e) => setFilterCategory(e.target.value)}
            className="filter-select"
          >
            {categories.map(cat => (
              <option key={cat} value={cat}>
                {cat === 'all' ? 'All Categories' : cat.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </option>
            ))}
          </select>
        </div>
      </div>

      <div className="recommendations-container">
        {filteredRecommendations.map((rec, index) => (
          <div key={index} className={`recommendation-card priority-${rec.priority}`}>
            <div className="recommendation-header">
              <span className="priority-badge">
                {getPriorityIcon(rec.priority)}
                {rec.priority}
              </span>
              <span className="category-badge">{rec.category.replace(/_/g, ' ')}</span>
            </div>
            <p className="recommendation-text">{rec.recommendation}</p>
          </div>
        ))}
      </div>

      {filteredRecommendations.length === 0 && (
        <p className="no-results">No recommendations match the current filters.</p>
      )}
    </div>
  );
};

export default RecommendationsList;