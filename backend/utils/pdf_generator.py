"""
PDF Report Generator
Creates downloadable PDF reports of ethical risk assessments
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from datetime import datetime
from typing import Dict
import os


class PDFReportGenerator:
    """Generate professional PDF reports for ethical risk assessments"""
    
    def __init__(self):
        """Initialize PDF generator"""
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Section header
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        # Risk header
        self.styles.add(ParagraphStyle(
            name='RiskHeader',
            parent=self.styles['Heading3'],
            fontSize=14,
            textColor=colors.HexColor('#e74c3c'),
            spaceAfter=6,
            fontName='Helvetica-Bold'
        ))
        
        # Body text
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=11,
            alignment=TA_JUSTIFY,
            spaceAfter=12
        ))
    
    def generate_report(self, analysis_results: Dict, output_path: str) -> str:
        """
        Generate comprehensive PDF report
        
        Args:
            analysis_results: Results from EthicalRiskEngine
            output_path: Path to save PDF
        
        Returns:
            Path to generated PDF
        """
        doc = SimpleDocTemplate(
            output_path,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        story = []
        
        # Title
        story.append(Paragraph("Ethical Risk Assessment Report", self.styles['CustomTitle']))
        story.append(Spacer(1, 0.2*inch))
        
        # Metadata
        date_str = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        story.append(Paragraph(f"<i>Generated on {date_str}</i>", self.styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Executive Summary
        story.append(Paragraph("Executive Summary", self.styles['SectionHeader']))
        
        analysis = analysis_results.get('analysis', {})
        overall_score = analysis.get('overall_score', {})
        
        # Risk level box
        risk_level = overall_score.get('risk_level', 'unknown')
        score = overall_score.get('score', 0)
        
        risk_color = self._get_risk_color(risk_level)
        
        summary_data = [
            ['Overall Risk Score', f"{score}/100"],
            ['Risk Level', overall_score.get('severity', 'Unknown')],
            ['Risks Detected', str(analysis.get('risk_count', 0))],
            ['Analysis Version', analysis_results.get('metadata', {}).get('analysis_version', '1.0')]
        ]
        
        summary_table = Table(summary_data, colWidths=[3*inch, 2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Summary text
        summary_text = analysis.get('summary', '')
        for line in summary_text.split('\n'):
            if line.strip():
                story.append(Paragraph(line.strip(), self.styles['CustomBody']))
        
        story.append(Spacer(1, 0.4*inch))
        
        # Detected Risks Section
        detected_risks = analysis.get('detected_risks', [])
        
        if detected_risks:
            story.append(Paragraph("Detected Ethical Risks", self.styles['SectionHeader']))
            story.append(Spacer(1, 0.1*inch))
            
            for idx, risk in enumerate(detected_risks, 1):
                # Risk title
                risk_title = f"{idx}. {risk['category_display']}"
                story.append(Paragraph(risk_title, self.styles['RiskHeader']))
                
                # Risk details table
                risk_data = [
                    ['Confidence', f"{risk['confidence']:.1%}"],
                    ['Risk Score', f"{risk['score']}/100"],
                    ['Pattern Matches', str(risk['pattern_matches'])]
                ]
                
                risk_table = Table(risk_data, colWidths=[2*inch, 3*inch])
                risk_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#ecf0f1')),
                    ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('PADDING', (0, 0), (-1, -1), 6),
                ]))
                
                story.append(risk_table)
                story.append(Spacer(1, 0.1*inch))
                
                # Explanation
                story.append(Paragraph("<b>Explanation:</b>", self.styles['CustomBody']))
                story.append(Paragraph(risk['explanation'], self.styles['CustomBody']))
                
                # Evidence
                evidence = risk.get('evidence', {})
                phrases = evidence.get('phrases', [])
                keywords = evidence.get('keywords', [])
                
                if phrases:
                    story.append(Paragraph(f"<b>Problematic Phrases:</b> {', '.join(phrases)}", 
                                         self.styles['CustomBody']))
                
                if keywords:
                    story.append(Paragraph(f"<b>Risk Keywords:</b> {', '.join(keywords[:10])}", 
                                         self.styles['CustomBody']))
                
                story.append(Spacer(1, 0.2*inch))
        
        # Recommendations Section
        story.append(PageBreak())
        story.append(Paragraph("Recommendations for Risk Mitigation", self.styles['SectionHeader']))
        story.append(Spacer(1, 0.2*inch))
        
        recommendations = analysis_results.get('recommendations', [])
        
        if recommendations:
            # Group by category
            recs_by_category = {}
            for rec in recommendations:
                category = rec['category_display'] if 'category_display' in rec else rec['category'].replace('_', ' ').title()
                if category not in recs_by_category:
                    recs_by_category[category] = []
                recs_by_category[category].append(rec)
            
            for category, cat_recs in recs_by_category.items():
                story.append(Paragraph(f"<b>{category}</b>", self.styles['Heading4']))
                
                for idx, rec in enumerate(cat_recs[:5], 1):  # Limit to top 5 per category
                    priority = rec.get('priority', 'medium')
                    priority_color = {
                        'critical': '#e74c3c',
                        'high': '#e67e22',
                        'medium': '#f39c12',
                        'low': '#95a5a6'
                    }.get(priority, '#95a5a6')
                    
                    rec_text = f"<font color='{priority_color}'>●</font> {rec['recommendation']}"
                    story.append(Paragraph(rec_text, self.styles['CustomBody']))
                
                story.append(Spacer(1, 0.15*inch))
        
        # Footer
        story.append(Spacer(1, 0.5*inch))
        story.append(Paragraph(
            "<i>This report was generated by the Ethical Risk Assessment Engine. "
            "Recommendations should be reviewed by qualified professionals before implementation.</i>",
            self.styles['Normal']
        ))
        
        # Build PDF
        doc.build(story)
        
        return output_path
    
    def _get_risk_color(self, risk_level: str) -> str:
        """Get color code for risk level"""
        colors_map = {
            'low': '#27ae60',
            'medium': '#f39c12',
            'high': '#e74c3c'
        }
        return colors_map.get(risk_level, '#95a5a6')