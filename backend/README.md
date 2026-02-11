# Ethical Risk Assessment Engine

A full-stack application that analyzes AI outputs, policy text, and decision rules to identify ethical risks, measure severity, and provide actionable recommendations.

## 🎯 Features

- **Risk Detection**: Identifies bias, discrimination, privacy violations, transparency issues, and social harm
- **ML Classification**: Uses NLP and machine learning to categorize ethical risks
- **Risk Scoring**: Calculates severity scores (0-100) with risk levels
- **Smart Recommendations**: Provides actionable fixes for identified issues
- **Interactive Dashboard**: Real-time analysis with visual risk breakdowns
- **Report Generation**: Downloadable PDF reports with detailed findings

## 🏗️ Architecture

### Backend (Python/Flask)
- RESTful API with Flask
- NLP processing with spaCy and NLTK
- ML classification with scikit-learn
- Pattern matching and risk scoring algorithms

### Frontend (React)
- Modern React with hooks
- Real-time risk visualization
- Responsive dashboard
- Chart integration with Chart.js

## 📦 Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- pip and npm

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python app.py
```

Backend runs on `http://localhost:5000`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs on `http://localhost:3000`

## 🚀 Usage

1. Start both backend and frontend servers
2. Navigate to `http://localhost:3000`
3. Enter decision text, AI output, or policy statement
4. Click "Analyze Ethical Risks"
5. View detected risks, scores, and recommendations
6. Download PDF report if needed

## 🔬 Risk Categories

- **Gender Bias**: Discriminatory language based on gender
- **Racial Bias**: Racial or ethnic discrimination
- **Age Discrimination**: Age-based unfair treatment
- **Privacy Violation**: Data misuse, lack of consent
- **Transparency Issues**: Unclear decision processes
- **Social Harm**: Potential negative societal impact
- **Accessibility Concerns**: Exclusion of disabled individuals

## 📊 Risk Scoring

- **0-30**: Low Risk (Green)
- **31-65**: Medium Risk (Yellow)
- **66-100**: High Risk (Red)

## 🧪 Testing

Run backend tests:
```bash
cd backend
python -m pytest tests/
```

## 📝 License

MIT License