/**
 * Risk Details Table Component
 * Expandable table showing detailed risk information
 */

import React, { useState } from 'react';
import './RiskDetailsTable.css';

// Simple icon components
const ChevronDownIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <polyline points="6 9 12 15 18 9"></polyline>
  </svg>
);

const ChevronRightIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <polyline points="9 18 15 12 9 6"></polyline>
  </svg>
);

const TableIcon = () => (
  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="M3 3h18v18H3z"></path>
    <path d="M21 9H3"></path>
    <path d="M21 15H3"></path>
    <path d="M12 3v18"></path>
  </svg>
);

const RiskDetailsTable = ({ categories }) => {
  const [expandedCategories, setExpandedCategories] = useState({});

  if (!categories || categories.length === 0) {
    return (
      <div className="risk-details-table">
        <div className="section-header">
          <TableIcon />
          <h3>Risk Category Details</h3>
        </div>
        <p className="no-data">No risk category data available.</p>
      </div>
    );
  }

  const toggleCategory = (categoryName) => {
    setExpandedCategories(prev => ({
      ...prev,
      [categoryName]: !prev[categoryName]
    }));
  };

  const getSeverityClass = (score) => {
    if (score >= 66) return 'high';
    if (score >= 31) return 'medium';
    return 'low';
  };

  return (
    <div className="risk-details-table">
      <div className="section-header">
        <TableIcon />
        <h3>Risk Category Details</h3>
      </div>

      <div className="table-container">
        <table className="details-table">
          <thead>
            <tr>
              <th>Category</th>
              <th>Score</th>
              <th>Severity</th>
              <th>Confidence</th>
              <th>Patterns</th>
              <th>Details</th>
            </tr>
          </thead>
          <tbody>
            {categories.map((category, index) => (
              <React.Fragment key={index}>
                <tr className="category-row">
                  <td className="category-name">
                    {category.category.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
                  </td>
                  <td className="score-cell">
                    <span className={`score-badge ${getSeverityClass(category.score)}`}>
                      {category.score.toFixed(1)}
                    </span>
                  </td>
                  <td>
                    <span className={`severity-badge ${getSeverityClass(category.score)}`}>
                      {category.score >= 66 ? 'High' : category.score >= 31 ? 'Medium' : 'Low'}
                    </span>
                  </td>
                  <td>{(category.confidence * 100).toFixed(0)}%</td>
                  <td>{category.pattern_matches}</td>
                  <td>
                    <button
                      className="expand-btn"
                      onClick={() => toggleCategory(category.category)}
                    >
                      {expandedCategories[category.category] ? <ChevronDownIcon /> : <ChevronRightIcon />}
                    </button>
                  </td>
                </tr>
                {expandedCategories[category.category] && (
                  <tr className="details-row">
                    <td colSpan="6">
                      <div className="details-content">
                        <div className="details-section">
                          <h4>Evidence</h4>
                          {category.evidence && category.evidence.length > 0 ? (
                            <ul className="evidence-list">
                              {category.evidence.map((item, i) => (
                                <li key={i}>"{item}"</li>
                              ))}
                            </ul>
                          ) : (
                            <p className="no-evidence">No specific evidence found</p>
                          )}
                        </div>
                        {category.risk_keywords && category.risk_keywords.length > 0 && (
                          <div className="details-section">
                            <h4>Risk Keywords</h4>
                            <div className="keywords-container">
                              {category.risk_keywords.map((keyword, i) => (
                                <span key={i} className="keyword-badge">{keyword}</span>
                              ))}
                            </div>
                          </div>
                        )}
                      </div>
                    </td>
                  </tr>
                )}
              </React.Fragment>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default RiskDetailsTable;