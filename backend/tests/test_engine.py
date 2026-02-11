"""
Unit Tests for Ethical Risk Engine
"""

import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analyzers.nlp_analyzer import NLPAnalyzer
from analyzers.risk_classifier import RiskClassifier, RiskScorer
from analyzers.recommendation_engine import RecommendationEngine
from analyzers.ethical_risk_engine import EthicalRiskEngine


class TestNLPAnalyzer:
    """Test NLP Analyzer"""
    
    def setup_method(self):
        self.analyzer = NLPAnalyzer()
    
    def test_analyze_text_basic(self):
        """Test basic text analysis"""
        text = "Only male candidates will be considered for this position."
        result = self.analyzer.analyze_text(text)
        
        assert 'text_length' in result
        assert 'risk_patterns' in result
        assert result['text_length'] > 0
    
    def test_gender_bias_detection(self):
        """Test gender bias pattern detection"""
        text = "We prefer male candidates for this senior position."
        result = self.analyzer.analyze_text(text)
        
        assert 'gender_bias' in result['risk_patterns']
        assert result['risk_patterns']['gender_bias']['match_count'] > 0
    
    def test_privacy_violation_detection(self):
        """Test privacy violation detection"""
        text = "We collect and share your data with third parties without consent."
        result = self.analyzer.analyze_text(text)
        
        assert 'privacy_violation' in result['risk_patterns']


class TestRiskClassifier:
    """Test Risk Classifier"""
    
    def setup_method(self):
        self.classifier = RiskClassifier()
    
    def test_classify_features(self):
        """Test feature classification"""
        # Create sample features
        features = [0.5, 3, 0.2, 0, 0, 5.5, 0.7, 2, 3, 5, 1, 8, 2, 0, 3, 1, 0, 0]
        
        result = self.classifier.classify(features)
        
        assert isinstance(result, dict)
        assert 'gender_bias' in result
        assert all(0 <= v <= 1 for v in result.values())
    
    def test_get_primary_risks(self):
        """Test getting primary risks"""
        classifications = {
            'gender_bias': 0.8,
            'racial_bias': 0.2,
            'privacy_violation': 0.6
        }
        
        risks = self.classifier.get_primary_risks(classifications, threshold=0.3)
        
        assert len(risks) == 2  # Only gender_bias and privacy_violation
        assert risks[0][0] == 'gender_bias'  # Highest confidence first


class TestRiskScorer:
    """Test Risk Scorer"""
    
    def setup_method(self):
        self.scorer = RiskScorer()
    
    def test_calculate_overall_score(self):
        """Test overall score calculation"""
        classifications = {
            'gender_bias': 0.8,
            'privacy_violation': 0.6
        }
        pattern_matches = {
            'gender_bias': {'match_count': 5, 'weight': 1.0},
            'privacy_violation': {'match_count': 3, 'weight': 1.3}
        }
        
        result = self.scorer.calculate_overall_score(classifications, pattern_matches)
        
        assert 'score' in result
        assert 'risk_level' in result
        assert 0 <= result['score'] <= 100
        assert result['risk_level'] in ['low', 'medium', 'high']


class TestRecommendationEngine:
    """Test Recommendation Engine"""
    
    def setup_method(self):
        self.engine = RecommendationEngine()
    
    def test_generate_recommendations(self):
        """Test recommendation generation"""
        detected_risks = [
            ('gender_bias', 0.8),
            ('privacy_violation', 0.6)
        ]
        pattern_details = {
            'gender_bias': {
                'phrase_matches': ['prefer male'],
                'keyword_matches': ['male', 'he']
            }
        }
        
        result = self.engine.generate_recommendations(
            detected_risks, 75.0, pattern_details
        )
        
        assert len(result) > 0
        assert all('recommendation' in r for r in result)
        assert all('priority' in r for r in result)


class TestEthicalRiskEngine:
    """Test complete Ethical Risk Engine"""
    
    def setup_method(self):
        self.engine = EthicalRiskEngine()
    
    def test_full_analysis_gender_bias(self):
        """Test full analysis with gender bias"""
        text = "Only male candidates under 30 will be considered."
        result = self.engine.analyze(text)
        
        assert result['success'] is True
        assert 'analysis' in result
        assert 'recommendations' in result
        assert len(result['analysis']['detected_risks']) > 0
    
    def test_full_analysis_privacy(self):
        """Test full analysis with privacy violation"""
        text = "We collect your personal data and sell it to third parties."
        result = self.engine.analyze(text)
        
        assert result['success'] is True
        assert any(
            'privacy' in r['category'] 
            for r in result['analysis']['detected_risks']
        )
    
    def test_short_text_error(self):
        """Test error handling for short text"""
        text = "Hi"
        result = self.engine.analyze(text)
        
        assert result['success'] is False
        assert 'error' in result
    
    def test_quick_check(self):
        """Test quick check functionality"""
        text = "Automated decisions without explanation or human review."
        result = self.engine.quick_check(text)
        
        assert result['success'] is True
        assert 'risk_level' in result
        assert 'risk_count' in result


if __name__ == '__main__':
    pytest.main([__file__, '-v'])