import React from 'react';
import './Header.css';

const ShieldIcon = () => (
  <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="M12 2L4 6v6c0 5 3.5 9.5 8 10 4.5-.5 8-5 8-10V6l-8-4z" />
  </svg>
);

const AlertTriangleIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"></path>
  </svg>
);

const Header = () => {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <ShieldIcon />
          <div>
            <h1>Ethical Risk Assessment Engine</h1>
            <p className="tagline">AI-Powered Ethical Analysis & Risk Detection</p>
          </div>
        </div>
        <div className="header-info">
          <AlertTriangleIcon />
          <span>Analyze • Detect • Recommend</span>
        </div>
      </div>
    </header>
  );
};

export default Header;
