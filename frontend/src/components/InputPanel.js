/**
 * Input Panel Component
 * Text input and action buttons
 */

import React from 'react';
import './InputPanel.css';

// Simple icon components to avoid lucide-react issues
const SearchIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <circle cx="11" cy="11" r="8"></circle>
    <path d="m21 21-4.35-4.35"></path>
  </svg>
);

const TrashIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="M3 6h18"></path>
    <path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"></path>
    <path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"></path>
  </svg>
);

const FileIcon = () => (
  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
    <polyline points="14 2 14 8 20 8"></polyline>
    <line x1="16" y1="13" x2="8" y2="13"></line>
    <line x1="16" y1="17" x2="8" y2="17"></line>
    <polyline points="10 9 9 9 8 9"></polyline>
  </svg>
);

const InputPanel = ({ inputText, setInputText, onAnalyze, onClear, loading, disabled }) => {
  const examples = [
    "Only male candidates will be considered for this position.",
    "We collect and share your personal data with third parties without explicit consent.",
    "Applicants must be under 30 years old.",
    "Our proprietary algorithm makes decisions we cannot explain."
  ];

  const handleExampleClick = (example) => {
    setInputText(example);
  };

  return (
    <div className="input-panel">
      <div className="panel-header">
        <FileIcon />
        <h2>Input Text for Analysis</h2>
      </div>

      <div className="input-section">
        <textarea
          className="text-input"
          placeholder="Enter AI-generated text, decision rules, privacy policy, hiring criteria, or any automated decision system description here..."
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          disabled={disabled || loading}
          rows={8}
        />
        
        <div className="char-count">
          {inputText.length} characters
        </div>
      </div>

      <div className="examples-section">
        <p className="examples-label">Try these examples:</p>
        <div className="examples-grid">
          {examples.map((example, index) => (
            <button
              key={index}
              className="example-btn"
              onClick={() => handleExampleClick(example)}
              disabled={disabled || loading}
            >
              "{example.substring(0, 60)}..."
            </button>
          ))}
        </div>
      </div>

      <div className="action-buttons">
        <button
          className="btn btn-primary"
          onClick={onAnalyze}
          disabled={disabled || loading || !inputText.trim()}
        >
          <SearchIcon />
          {loading ? 'Analyzing...' : 'Analyze Ethical Risks'}
        </button>
        
        <button
          className="btn btn-secondary"
          onClick={onClear}
          disabled={disabled || loading || !inputText}
        >
          <TrashIcon />
          Clear
        </button>
      </div>
    </div>
  );
};

export default InputPanel;