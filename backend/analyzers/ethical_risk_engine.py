"""
Ethical Risk Engine
Main orchestrator that coordinates NLP analysis, ML classification, and recommendations
"""

from typing import Dict, List
from .nlp_analyzer import NLPAnalyzer
from .risk_classifier import RiskClassifier, RiskScorer
from .recommendation_engine import RecommendationEngine


class EthicalRiskEngine:
    """
    Main ethical risk assessment engine
    Orchestrates the complete analysis pipeline
    """
    
    def __init__(self):
        """Initialize all components"""
        self.nlp_analyzer = NLPAnalyzer()
        self.classifier = RiskClassifier()
        self.scorer = RiskScorer()
        self.recommender = RecommendationEngine()
    
    def analyze(self, text: str) -> Dict:
        """
        Complete end-to-end ethical risk analysis
        
        Args:
            text: Input text to analyze (AI output, policy, decision rule, etc.)
        
        Returns:
            Comprehensive analysis results with risks, scores, and recommendations
        """
        if not text or len(text.strip()) < 10:
            return {
                'error': 'Text too short for meaningful analysis. Please provide at least 10 characters.',
                'success': False
            }
        
        # Step 1: NLP Analysis
        nlp_results = self.nlp_analyzer.analyze_text(text)
        
        # Step 2: Extract features for ML
        features = self.nlp_analyzer.extract_features_for_ml(text)
        
        # Step 3: ML Classification
        classifications = self.classifier.classify(features)
        
        # Step 4: Get primary detected risks
        detected_risks = self.classifier.get_primary_risks(classifications, threshold=0.3)
        
        # Step 5: Calculate risk scores
        pattern_matches = nlp_results['risk_patterns']
        overall_score = self.scorer.calculate_overall_score(classifications, pattern_matches)
        category_scores = self.scorer.calculate_category_scores(classifications, pattern_matches)
        
        # Step 6: Generate recommendations
        recommendations = self.recommender.generate_recommendations(
            detected_risks,
            overall_score['score'],
            pattern_matches
        )
        
        # Step 7: Generate explanations
        detailed_risks = []
        for risk_category, confidence in detected_risks:
            pattern_data = pattern_matches.get(risk_category, {})
            explanation = self.recommender.generate_detailed_explanation(
                risk_category,
                confidence,
                pattern_data
            )
            
            detailed_risks.append({
                'category': risk_category,
                'category_display': risk_category.replace('_', ' ').title(),
                'confidence': round(confidence, 3),
                'score': category_scores[risk_category]['score'],
                'explanation': explanation,
                'pattern_matches': pattern_data.get('match_count', 0),
                'evidence': {
                    'phrases': pattern_data.get('phrase_matches', [])[:5],
                    'keywords': pattern_data.get('keyword_matches', [])[:10]
                }
            })
        
        # Step 8: Generate summary
        summary = self.recommender.generate_summary(detected_risks, overall_score['score'])
        
        # Step 9: Compile complete results
        results = {
            'success': True,
            'analysis': {
                'text_stats': {
                    'length': nlp_results['text_length'],
                    'word_count': nlp_results['word_count'],
                    'sentence_count': nlp_results['sentence_count']
                },
                'detected_risks': detailed_risks,
                'risk_count': len(detected_risks),
                'overall_score': overall_score,
                'category_scores': category_scores,
                'summary': summary
            },
            'recommendations': recommendations,
            'metadata': {
                'analysis_version': '1.0',
                'total_categories_checked': len(self.classifier.risk_categories),
                'ml_model': 'Rule-based + Pattern Matching',
                'confidence_threshold': 0.3
            }
        }
        
        return results
    
    def quick_check(self, text: str) -> Dict:
        """
        Quick risk check without detailed analysis
        Returns simplified results
        """
        if not text or len(text.strip()) < 10:
            return {'error': 'Text too short', 'success': False}
        
        # Quick NLP analysis
        nlp_results = self.nlp_analyzer.analyze_text(text)
        pattern_matches = nlp_results['risk_patterns']
        
        # Simple scoring
        risk_count = len(pattern_matches)
        
        if risk_count == 0:
            risk_level = 'low'
            message = 'No significant ethical risks detected'
        elif risk_count <= 2:
            risk_level = 'medium'
            message = f'{risk_count} potential ethical concerns identified'
        else:
            risk_level = 'high'
            message = f'{risk_count} ethical risks detected - detailed analysis recommended'
        
        return {
            'success': True,
            'risk_level': risk_level,
            'risk_count': risk_count,
            'message': message,
            'categories': list(pattern_matches.keys())
        }