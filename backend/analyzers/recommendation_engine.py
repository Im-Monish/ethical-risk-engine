"""
Recommendation Engine
Generates actionable recommendations for mitigating ethical risks
"""

from typing import Dict, List, Tuple


class RecommendationEngine:
    """Generate contextual recommendations for ethical risk mitigation"""
    
    def __init__(self):
        """Initialize recommendation templates"""
        self.recommendations = self._initialize_recommendations()
    
    def _initialize_recommendations(self) -> Dict:
        """Initialize recommendation templates for each risk category"""
        return {
            'gender_bias': {
                'primary': [
                    "Remove gender-specific language and use gender-neutral terms (e.g., 'they' instead of 'he/she')",
                    "Replace gendered job titles with neutral alternatives (e.g., 'firefighter' instead of 'fireman')",
                    "Eliminate gender preferences or requirements from decision criteria"
                ],
                'secondary': [
                    "Implement blind review processes to prevent gender-based bias",
                    "Ensure balanced representation in training data across all genders",
                    "Add explicit non-discrimination policy statement",
                    "Include gender diversity metrics in evaluation criteria"
                ],
                'technical': [
                    "Audit algorithms for disparate impact across gender groups",
                    "Balance training datasets with equal gender representation",
                    "Add fairness constraints to ML models (demographic parity)"
                ]
            },
            'racial_bias': {
                'primary': [
                    "Remove race, ethnicity, or nationality-based criteria from decision rules",
                    "Eliminate 'cultural fit' requirements that may mask racial bias",
                    "Replace nationality requirements with skill-based qualifications"
                ],
                'secondary': [
                    "Implement structured evaluation processes to reduce subjective bias",
                    "Ensure diverse representation in training data across racial groups",
                    "Add explicit equal opportunity statement",
                    "Monitor outcomes for disparate impact by race/ethnicity"
                ],
                'technical': [
                    "Test model predictions across racial subgroups for fairness",
                    "Use adversarial debiasing techniques in ML models",
                    "Apply equalized odds fairness constraints"
                ]
            },
            'age_discrimination': {
                'primary': [
                    "Remove age limits, requirements, or preferences from criteria",
                    "Replace 'recent graduate' requirements with experience-level specifications",
                    "Eliminate terms like 'digital native' that proxy for age"
                ],
                'secondary': [
                    "Focus on skills and qualifications rather than years of experience",
                    "Ensure age diversity in training data and test sets",
                    "Add age non-discrimination clause",
                    "Monitor age distribution in outcomes"
                ],
                'technical': [
                    "Test for age-based disparate impact in model predictions",
                    "Include age as a protected attribute in fairness audits",
                    "Apply calibration techniques across age groups"
                ]
            },
            'privacy_violation': {
                'primary': [
                    "Add explicit user consent mechanism before data collection",
                    "Implement clear opt-out options for data sharing",
                    "Specify exact data usage purposes and limitations"
                ],
                'secondary': [
                    "Minimize data collection to only necessary information",
                    "Provide transparent privacy policy in clear language",
                    "Implement data anonymization and encryption",
                    "Allow users to access and delete their data",
                    "Limit third-party data sharing"
                ],
                'technical': [
                    "Implement differential privacy techniques",
                    "Use encryption for data storage and transmission",
                    "Apply data minimization principles",
                    "Conduct regular privacy impact assessments"
                ]
            },
            'transparency_issues': {
                'primary': [
                    "Provide clear explanations of decision-making criteria",
                    "Disclose when automated/AI systems are used in decisions",
                    "Make appeals or review processes available"
                ],
                'secondary': [
                    "Document and publish algorithm methodology",
                    "Provide individualized explanations for automated decisions",
                    "Ensure human oversight for high-stakes decisions",
                    "Create accessible documentation of system behavior"
                ],
                'technical': [
                    "Implement explainable AI (XAI) techniques",
                    "Use interpretable model architectures",
                    "Generate feature importance explanations",
                    "Provide confidence scores with predictions"
                ]
            },
            'social_harm': {
                'primary': [
                    "Remove exclusionary criteria that disproportionately affect vulnerable groups",
                    "Add safeguards against exploiting disadvantaged populations",
                    "Implement accountability mechanisms for harmful outcomes"
                ],
                'secondary': [
                    "Conduct impact assessments on affected communities",
                    "Provide recourse mechanisms for those negatively impacted",
                    "Ensure diverse stakeholder input in design",
                    "Monitor for unintended consequences",
                    "Create channels for community feedback"
                ],
                'technical': [
                    "Test for disparate impact across demographic groups",
                    "Implement fairness metrics (equalized odds, demographic parity)",
                    "Use participatory design approaches",
                    "Conduct ongoing fairness audits"
                ]
            },
            'accessibility_concerns': {
                'primary': [
                    "Remove requirements that exclude people with disabilities",
                    "Provide accommodations for various disabilities",
                    "Ensure compatibility with assistive technologies"
                ],
                'secondary': [
                    "Follow WCAG accessibility guidelines",
                    "Offer alternative formats for content (text, audio, visual)",
                    "Include accessibility testing in development process",
                    "Provide clear accommodation request procedures"
                ],
                'technical': [
                    "Implement ARIA labels for screen readers",
                    "Ensure keyboard navigation support",
                    "Provide text alternatives for non-text content",
                    "Test with assistive technology users",
                    "Support multiple input modalities"
                ]
            }
        }
    
    def generate_recommendations(self, 
                                detected_risks: List[Tuple[str, float]],
                                risk_score: float,
                                pattern_details: Dict) -> List[Dict]:
        """
        Generate prioritized recommendations based on detected risks
        Returns list of actionable recommendations
        """
        all_recommendations = []
        
        for risk_category, confidence in detected_risks:
            category_recs = self.recommendations.get(risk_category, {})
            
            # Determine recommendation priority based on confidence
            rec_list = []
            
            # Always include primary recommendations
            rec_list.extend(category_recs.get('primary', []))
            
            # Add secondary if confidence is medium-high
            if confidence >= 0.5:
                rec_list.extend(category_recs.get('secondary', [])[:2])
            
            # Add technical if confidence is high
            if confidence >= 0.7:
                rec_list.extend(category_recs.get('technical', [])[:2])
            
            # Get specific context from pattern matches
            context = self._get_pattern_context(risk_category, pattern_details)
            
            # Create recommendation objects
            for rec_text in rec_list:
                all_recommendations.append({
                    'category': risk_category,
                    'recommendation': rec_text,
                    'priority': self._calculate_priority(confidence),
                    'confidence': round(confidence, 3),
                    'context': context
                })
        
        # Sort by priority and confidence
        all_recommendations.sort(key=lambda x: (x['priority'], x['confidence']), reverse=True)
        
        return all_recommendations
    
    def _calculate_priority(self, confidence: float) -> str:
        """Determine recommendation priority"""
        if confidence >= 0.7:
            return 'critical'
        elif confidence >= 0.5:
            return 'high'
        elif confidence >= 0.3:
            return 'medium'
        else:
            return 'low'
    
    def _get_pattern_context(self, category: str, pattern_details: Dict) -> str:
        """Extract specific context from pattern matches"""
        patterns = pattern_details.get(category, {})
        
        contexts = []
        
        # Get matched phrases (most specific)
        phrase_matches = patterns.get('phrase_matches', [])
        if phrase_matches:
            contexts.append(f"Detected problematic phrases: {', '.join(phrase_matches[:3])}")
        
        # Get keyword matches
        keyword_matches = patterns.get('keyword_matches', [])
        if keyword_matches and not phrase_matches:
            contexts.append(f"Risk indicators found: {', '.join(keyword_matches[:5])}")
        
        return ' | '.join(contexts) if contexts else 'Pattern-based detection'
    
    def generate_summary(self, 
                        detected_risks: List[Tuple[str, float]],
                        risk_score: float) -> str:
        """Generate executive summary of ethical risks"""
        if risk_score < 30:
            severity = "LOW"
            action = "Review recommended improvements for best practices."
        elif risk_score < 65:
            severity = "MEDIUM"
            action = "Address identified issues before deployment."
        else:
            severity = "HIGH"
            action = "IMMEDIATE ACTION REQUIRED - significant ethical concerns detected."
        
        risk_list = ', '.join([cat.replace('_', ' ').title() for cat, _ in detected_risks[:3]])
        
        summary = f"""
ETHICAL RISK ASSESSMENT SUMMARY

Overall Risk Level: {severity} (Score: {risk_score}/100)
Primary Concerns: {risk_list}

{action}

Key recommendations have been generated to mitigate identified risks.
Implement suggested changes before deploying this system or policy.
        """.strip()
        
        return summary
    
    def generate_detailed_explanation(self, 
                                     risk_category: str,
                                     confidence: float,
                                     pattern_data: Dict) -> str:
        """Generate detailed explanation for why a risk was detected"""
        explanations = {
            'gender_bias': "The text contains language or criteria that discriminate based on gender, which violates equal opportunity principles and may be illegal under anti-discrimination laws.",
            
            'racial_bias': "Racial or ethnic bias has been detected in the decision criteria. This creates discriminatory outcomes and violates civil rights protections.",
            
            'age_discrimination': "Age-based requirements or preferences have been identified. Age discrimination is prohibited in many jurisdictions and creates unfair barriers.",
            
            'privacy_violation': "The text describes data practices that may violate privacy rights, lack proper consent mechanisms, or expose users to unauthorized data collection or sharing.",
            
            'transparency_issues': "The decision process lacks adequate transparency or explainability. Users have the right to understand how automated decisions affecting them are made.",
            
            'social_harm': "The system or policy may cause disproportionate harm to vulnerable or marginalized groups, or lacks safeguards against negative societal impacts.",
            
            'accessibility_concerns': "Requirements or design choices exclude people with disabilities. Accessibility is both a legal requirement and ethical imperative."
        }
        
        base_explanation = explanations.get(risk_category, "Ethical concern detected in the text.")
        
        # Add confidence level context
        if confidence >= 0.7:
            confidence_note = "Strong indicators present."
        elif confidence >= 0.5:
            confidence_note = "Moderate indicators detected."
        else:
            confidence_note = "Some risk indicators found."
        
        # Add specific evidence if available
        evidence = []
        if pattern_data.get('phrase_matches'):
            evidence.append(f"Problematic phrases detected: {len(pattern_data['phrase_matches'])}")
        if pattern_data.get('keyword_matches'):
            evidence.append(f"Risk keywords found: {len(pattern_data['keyword_matches'])}")
        
        evidence_text = " | ".join(evidence) if evidence else ""
        
        full_explanation = f"{base_explanation} {confidence_note}"
        if evidence_text:
            full_explanation += f" ({evidence_text})"
        
        return full_explanation