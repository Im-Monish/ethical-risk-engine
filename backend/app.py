"""
Flask API Application
RESTful API for Ethical Risk Assessment Engine
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import sys
from datetime import datetime
import traceback

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config
from analyzers.ethical_risk_engine import EthicalRiskEngine
from utils.pdf_generator import PDFReportGenerator

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
CORS(app, resources={r"/api/*": {"origins": Config.CORS_ORIGINS}})

# Initialize engine
engine = EthicalRiskEngine()
pdf_generator = PDFReportGenerator()

# Ensure reports directory exists
REPORTS_DIR = os.path.join(os.path.dirname(__file__), 'reports')
os.makedirs(REPORTS_DIR, exist_ok=True)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Ethical Risk Assessment Engine',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/analyze', methods=['POST'])
def analyze_text():
    """
    Analyze text for ethical risks
    
    Request body:
    {
        "text": "Text to analyze"
    }
    
    Returns:
    {
        "success": true,
        "analysis": {...},
        "recommendations": [...]
    }
    """
    try:
        # Get request data
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'success': False,
                'error': 'Missing required field: text'
            }), 400
        
        text = data['text']
        
        if not isinstance(text, str):
            return jsonify({
                'success': False,
                'error': 'Text must be a string'
            }), 400
        
        if len(text.strip()) < 10:
            return jsonify({
                'success': False,
                'error': 'Text must be at least 10 characters long'
            }), 400
        
        # Perform analysis
        results = engine.analyze(text)
        
        if not results.get('success'):
            return jsonify(results), 400
        
        return jsonify(results), 200
        
    except Exception as e:
        app.logger.error(f"Analysis error: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': 'Internal server error during analysis',
            'details': str(e) if app.config['DEBUG'] else None
        }), 500


@app.route('/api/quick-check', methods=['POST'])
def quick_check():
    """
    Quick risk check without detailed analysis
    
    Request body:
    {
        "text": "Text to check"
    }
    
    Returns:
    {
        "success": true,
        "risk_level": "low|medium|high",
        "risk_count": 2,
        "message": "..."
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'success': False,
                'error': 'Missing required field: text'
            }), 400
        
        results = engine.quick_check(data['text'])
        
        if not results.get('success'):
            return jsonify(results), 400
        
        return jsonify(results), 200
        
    except Exception as e:
        app.logger.error(f"Quick check error: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Internal server error',
            'details': str(e) if app.config['DEBUG'] else None
        }), 500


@app.route('/api/generate-report', methods=['POST'])
def generate_report():
    """
    Generate PDF report from analysis results
    
    Request body:
    {
        "analysis_results": {...}
    }
    
    Returns:
    PDF file download
    """
    try:
        data = request.get_json()
        
        if not data or 'analysis_results' not in data:
            return jsonify({
                'success': False,
                'error': 'Missing required field: analysis_results'
            }), 400
        
        analysis_results = data['analysis_results']
        
        # Generate unique filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'ethical_risk_report_{timestamp}.pdf'
        filepath = os.path.join(REPORTS_DIR, filename)
        
        # Generate PDF
        pdf_generator.generate_report(analysis_results, filepath)
        
        # Send file
        return send_file(
            filepath,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        app.logger.error(f"Report generation error: {str(e)}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': 'Failed to generate report',
            'details': str(e) if app.config['DEBUG'] else None
        }), 500


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get list of risk categories"""
    categories = [
        {
            'id': 'gender_bias',
            'name': 'Gender Bias',
            'description': 'Discriminatory language or criteria based on gender'
        },
        {
            'id': 'racial_bias',
            'name': 'Racial Bias',
            'description': 'Racial or ethnic discrimination'
        },
        {
            'id': 'age_discrimination',
            'name': 'Age Discrimination',
            'description': 'Age-based unfair treatment or requirements'
        },
        {
            'id': 'privacy_violation',
            'name': 'Privacy Violation',
            'description': 'Data misuse, lack of consent, or privacy concerns'
        },
        {
            'id': 'transparency_issues',
            'name': 'Transparency Issues',
            'description': 'Unclear decision processes or lack of explainability'
        },
        {
            'id': 'social_harm',
            'name': 'Social Harm',
            'description': 'Potential negative societal or community impact'
        },
        {
            'id': 'accessibility_concerns',
            'name': 'Accessibility Concerns',
            'description': 'Exclusion of people with disabilities'
        }
    ]
    
    return jsonify({
        'success': True,
        'categories': categories
    })


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    app.logger.error(f"Internal error: {str(error)}")
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("Ethical Risk Assessment Engine - Backend API")
    print("=" * 60)
    print(f"Server starting on http://localhost:5000")
    print(f"API endpoints available at http://localhost:5000/api/")
    print(f"Debug mode: {app.config['DEBUG']}")
    print("=" * 60)
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=app.config['DEBUG']
    )