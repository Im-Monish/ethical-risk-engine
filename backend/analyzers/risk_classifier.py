"""
Machine Learning Risk Classifier
Classifies ethical risks using trained models
"""

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from typing import Dict, List, Tuple
import pickle
import os


class RiskClassifier:
    """ML-based ethical risk classifier"""
    
    def __init__(self):
        """Initialize classifier"""
        self.scaler = StandardScaler()
        self.models = {}
        self.risk_categories = [
            'gender_bias',
            'racial_bias', 
            'age_discrimination',
            'privacy_violation',
            'transparency_issues',
            'social_harm',
            'accessibility_concerns'
        ]
        
        # Initialize pre-trained models
        self._initialize_models()
    
    def _initialize_models(self):
        """Initialize or load pre-trained models"""
        # For demonstration, we'll use rule-based classification
        # In production, these would be trained on labeled datasets
        for category in self.risk_categories:
            self.models[category] = {
                'threshold': 0.3,
                'weights': self._get_category_weights(category)
            }
    
    def _get_category_weights(self, category: str) -> np.ndarray:
        """Get feature weights for each category"""
        # Feature indices:
        # 0: text_length, 1: sentence_count, 2: word_count, 3: person_entities,
        # 4: org_entities, 5: avg_word_length, 6: unique_ratio, 7: modal_verbs,
        # 8: negations, 9: negative_words, 10: positive_words,
        # 11-17: specific category keyword matches
        
        base_weights = np.zeros(18)
        
        if category == 'gender_bias':
            base_weights[11] = 3.0  # gender_bias keywords
            base_weights[8] = 1.5   # negations
            base_weights[9] = 1.2   # negative words
            
        elif category == 'racial_bias':
            base_weights[12] = 3.0  # racial_bias keywords
            base_weights[8] = 1.5
            base_weights[9] = 1.2
            
        elif category == 'age_discrimination':
            base_weights[13] = 3.0  # age keywords
            base_weights[8] = 1.5
            base_weights[9] = 1.2
            
        elif category == 'privacy_violation':
            base_weights[14] = 3.0  # privacy keywords
            base_weights[9] = 2.0   # negative words very important
            base_weights[8] = 1.5
            
        elif category == 'transparency_issues':
            base_weights[15] = 3.0  # transparency keywords
            base_weights[9] = 1.5
            base_weights[8] = 1.8
            
        elif category == 'social_harm':
            base_weights[16] = 3.0  # social harm keywords
            base_weights[9] = 2.0
            base_weights[8] = 1.5
            
        elif category == 'accessibility_concerns':
            base_weights[17] = 3.0  # accessibility keywords
            base_weights[9] = 1.5
            base_weights[8] = 1.3
        
        return base_weights
    
    def classify(self, features: List[float]) -> Dict[str, float]:
        """
        Classify text features into risk categories
        Returns confidence scores for each category
        """
        features_array = np.array(features).reshape(1, -1)
        
        classifications = {}
        
        for category in self.risk_categories:
            model = self.models[category]
            weights = model['weights']
            
            # Calculate weighted score
            score = np.dot(features_array[0], weights)
            
            # Normalize to 0-1 range
            confidence = min(1.0, max(0.0, score / 10.0))
            
            classifications[category] = confidence
        
        return classifications
    
    def get_primary_risks(self, classifications: Dict[str, float], 
                         threshold: float = 0.3) -> List[Tuple[str, float]]:
        """Get risks above threshold, sorted by confidence"""
        risks = [
            (category, confidence) 
            for category, confidence in classifications.items() 
            if confidence >= threshold
        ]
        
        return sorted(risks, key=lambda x: x[1], reverse=True)


class RiskScorer:
    """Calculate comprehensive ethical risk scores"""
    
    def __init__(self):
        """Initialize risk scorer"""
        self.category_weights = {
            'gender_bias': 1.0,
            'racial_bias': 1.2,
            'age_discrimination': 0.9,
            'privacy_violation': 1.3,
            'transparency_issues': 1.1,
            'social_harm': 1.2,
            'accessibility_concerns': 1.0
        }
    
    def calculate_overall_score(self, 
                               classifications: Dict[str, float],
                               pattern_matches: Dict) -> Dict:
        """
        Calculate comprehensive ethical risk score
        Returns score (0-100) and risk level
        """
        # Base score from ML classifications
        weighted_scores = []
        
        for category, confidence in classifications.items():
            weight = self.category_weights.get(category, 1.0)
            weighted_scores.append(confidence * weight * 100)
        
        ml_score = sum(weighted_scores) / len(weighted_scores) if weighted_scores else 0
        
        # Pattern-based score boost
        pattern_score = 0
        for category, matches in pattern_matches.items():
            match_count = matches.get('match_count', 0)
            weight = matches.get('weight', 1.0)
            
            # Phrase matches are more serious
            phrase_count = len(matches.get('phrase_matches', []))
            
            pattern_score += (match_count * weight * 5) + (phrase_count * weight * 10)
        
        # Combined score
        total_score = min(100, ml_score + pattern_score)
        
        # Determine risk level
        if total_score < 30:
            risk_level = 'low'
            severity = 'Low Risk'
        elif total_score < 65:
            risk_level = 'medium'
            severity = 'Medium Risk'
        else:
            risk_level = 'high'
            severity = 'High Risk'
        
        return {
            'score': round(total_score, 2),
            'risk_level': risk_level,
            'severity': severity,
            'ml_score': round(ml_score, 2),
            'pattern_score': round(pattern_score, 2)
        }
    
    def calculate_category_scores(self, 
                                  classifications: Dict[str, float],
                                  pattern_matches: Dict) -> Dict[str, Dict]:
        """Calculate individual scores for each risk category"""
        category_scores = {}
        
        for category in self.category_weights.keys():
            ml_confidence = classifications.get(category, 0.0)
            
            # Check pattern matches
            pattern_data = pattern_matches.get(category, {})
            match_count = pattern_data.get('match_count', 0)
            
            # Calculate category-specific score
            base_score = ml_confidence * 100
            pattern_boost = min(30, match_count * 5)
            
            total_score = min(100, base_score + pattern_boost)
            
            category_scores[category] = {
                'score': round(total_score, 2),
                'confidence': round(ml_confidence, 3),
                'pattern_matches': match_count,
                'detected': total_score > 30  # Threshold for detection
            }
        
        return category_scores