"""
NLP Analyzer - Simplified version without spaCy
Uses NLTK for basic text processing
"""

import re
import nltk
from collections import Counter

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk import pos_tag


class NLPAnalyzer:
    """Analyzes text using NLTK for NLP features"""
    
    def __init__(self):
        """Initialize the NLP analyzer"""
        self.stop_words = set(stopwords.words('english'))
        
    def analyze(self, text):
        """
        Perform NLP analysis on text
        
        Args:
            text (str): Input text to analyze
            
        Returns:
            dict: Analysis results with linguistic features
        """
        if not text or not isinstance(text, str):
            return self._empty_analysis()
        
        # Basic tokenization
        sentences = sent_tokenize(text)
        words = word_tokenize(text.lower())
        
        # Filter words (remove punctuation and stopwords)
        filtered_words = [
            word for word in words 
            if word.isalnum() and word not in self.stop_words
        ]
        
        # POS tagging
        pos_tags = pos_tag(words)
        
        # Extract features
        features = {
            'text': text,
            'sentences': sentences,
            'tokens': words,
            'filtered_tokens': filtered_words,
            'pos_tags': pos_tags,
            'sentence_count': len(sentences),
            'word_count': len(words),
            'unique_words': len(set(filtered_words)),
            'avg_sentence_length': len(words) / len(sentences) if sentences else 0,
            'vocabulary_richness': len(set(filtered_words)) / len(filtered_words) if filtered_words else 0,
            'entities': self._extract_entities(text, pos_tags),
            'word_frequencies': Counter(filtered_words)
        }
        
        return features
    
    def _extract_entities(self, text, pos_tags):
        """
        Extract named entities using simple pattern matching
        
        Args:
            text (str): Input text
            pos_tags (list): POS tagged tokens
            
        Returns:
            list: Extracted entities
        """
        entities = []
        
        # Extract proper nouns (capitalized words)
        proper_nouns = [
            word for word, tag in pos_tags 
            if tag in ['NNP', 'NNPS'] and len(word) > 1
        ]
        
        # Look for people names (simple heuristic)
        person_pattern = r'\b([A-Z][a-z]+ [A-Z][a-z]+)\b'
        persons = re.findall(person_pattern, text)
        
        # Look for organizations (simple heuristic)
        org_pattern = r'\b([A-Z][a-z]+ (?:Inc|Corp|LLC|Ltd|Company|Organization))\b'
        orgs = re.findall(org_pattern, text)
        
        # Combine entities
        for person in persons:
            entities.append({'text': person, 'type': 'PERSON'})
        
        for org in orgs:
            entities.append({'text': org, 'type': 'ORG'})
        
        for noun in proper_nouns:
            if noun not in [e['text'] for e in entities]:
                entities.append({'text': noun, 'type': 'ENTITY'})
        
        return entities
    
    def extract_features_for_ml(self, text):
        """
        Extract numerical features for machine learning
        
        Args:
            text (str): Input text
            
        Returns:
            dict: Numerical features
        """
        analysis = self.analyze(text)
        
        # Count linguistic patterns
        words = analysis['tokens']
        text_lower = text.lower()
        
        features = {
            'text_length': len(text),
            'word_count': analysis['word_count'],
            'sentence_count': analysis['sentence_count'],
            'avg_sentence_length': analysis['avg_sentence_length'],
            'unique_word_ratio': analysis['vocabulary_richness'],
            'uppercase_ratio': sum(1 for c in text if c.isupper()) / len(text) if text else 0,
            'punctuation_count': sum(1 for c in text if c in '.,!?;:'),
            'question_count': text.count('?'),
            'exclamation_count': text.count('!'),
            'number_count': len([w for w in words if w.isdigit()]),
            
            # Sentiment indicators (simple keyword counting)
            'negative_words': sum(1 for w in words if w in ['no', 'not', 'never', 'none', 'cannot', "won't", "can't"]),
            'modal_verbs': sum(1 for w in words if w in ['must', 'should', 'shall', 'will', 'may', 'might', 'can', 'could']),
            'absolute_words': sum(1 for w in words if w in ['all', 'every', 'always', 'never', 'none', 'only', 'just']),
            
            # Entity counts
            'entity_count': len(analysis['entities']),
            'person_count': sum(1 for e in analysis['entities'] if e['type'] == 'PERSON'),
            'org_count': sum(1 for e in analysis['entities'] if e['type'] == 'ORG'),
            
            # Readability approximation (Flesch-Kincaid grade level approximation)
            'avg_word_length': sum(len(w) for w in analysis['filtered_tokens']) / len(analysis['filtered_tokens']) if analysis['filtered_tokens'] else 0,
            'complex_word_ratio': sum(1 for w in analysis['filtered_tokens'] if len(w) > 7) / len(analysis['filtered_tokens']) if analysis['filtered_tokens'] else 0,
        }
        
        return features
    
    def _empty_analysis(self):
        """Return empty analysis structure"""
        return {
            'text': '',
            'sentences': [],
            'tokens': [],
            'filtered_tokens': [],
            'pos_tags': [],
            'sentence_count': 0,
            'word_count': 0,
            'unique_words': 0,
            'avg_sentence_length': 0,
            'vocabulary_richness': 0,
            'entities': [],
            'word_frequencies': Counter()
        }
    
    def get_sentiment_indicators(self, text):
        """
        Extract sentiment indicators from text
        
        Args:
            text (str): Input text
            
        Returns:
            dict: Sentiment indicators
        """
        text_lower = text.lower()
        
        positive_words = ['good', 'great', 'excellent', 'positive', 'benefit', 'improve', 'success', 'effective']
        negative_words = ['bad', 'poor', 'negative', 'harm', 'risk', 'danger', 'fail', 'problem', 'issue', 'concern']
        uncertainty_words = ['may', 'might', 'could', 'possibly', 'perhaps', 'maybe', 'unclear', 'uncertain']
        
        return {
            'positive_count': sum(text_lower.count(word) for word in positive_words),
            'negative_count': sum(text_lower.count(word) for word in negative_words),
            'uncertainty_count': sum(text_lower.count(word) for word in uncertainty_words),
            'overall_sentiment': 'positive' if sum(text_lower.count(w) for w in positive_words) > sum(text_lower.count(w) for w in negative_words) else 'negative'
        }