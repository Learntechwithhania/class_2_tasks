from reportlab.lib.pagesizes import A4, letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfgen import canvas

# Create PDF
pdf_file = "Fouzia_Sultan_Analysis_Chart.pdf"
doc = SimpleDocTemplate(pdf_file, pagesize=A4, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=18)

# Container for elements
elements = []

# Styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=20, textColor=colors.HexColor('#2c3e50'), alignment=TA_CENTER, spaceAfter=20)
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=16, textColor=colors.HexColor('#34495e'), spaceAfter=12)
normal_style = styles['Normal']

# Title
elements.append(Paragraph("AI Prompting Lab Report - Analysis Chart", title_style))
elements.append(Paragraph("<b>Student:</b> Fouzia Sultan", normal_style))
elements.append(Paragraph("<b>Analysis Date:</b> June 24, 2026", normal_style))
elements.append(Spacer(1, 20))

# Overall Score Box
elements.append(Paragraph("OVERALL ASSESSMENT", heading_style))
score_data = [
    ['Overall Score', '94/100'],
    ['Letter Grade', 'A+'],
    ['Status', '✅ READY TO SUBMIT']
]
score_table = Table(score_data, colWidths=[3.5*inch, 2*inch])
score_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#e8f5e9')),
    ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 12),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
    ('TOPPADDING', (0, 0), (-1, -1), 12),
    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#4caf50'))
]))
elements.append(score_table)
elements.append(Spacer(1, 20))

# Criteria Compliance
elements.append(Paragraph("1. CRITERIA COMPLIANCE ANALYSIS", heading_style))
criteria_data = [
    ['Criteria', 'Score', 'Quality'],
    ['What I Learned from Lab', '20/20', '⭐⭐⭐⭐⭐ Excellent'],
    ['How Prompting Improved', '18/20', '⭐⭐⭐⭐ Very Good'],
    ['Most Helpful Techniques', '20/20', '⭐⭐⭐⭐⭐ Excellent'],
    ['Challenges Faced', '18/20', '⭐⭐⭐⭐ Very Good'],
    ['How Challenges Solved', '18/20', '⭐⭐⭐⭐ Very Good']
]
criteria_table = Table(criteria_data, colWidths=[2.5*inch, 1*inch, 2*inch])
criteria_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 11),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
elements.append(criteria_table)
elements.append(Spacer(1, 20))

# Measurable Improvements
elements.append(Paragraph("2. MEASURABLE IMPROVEMENTS", heading_style))
improvements_data = [
    ['Metric', 'Before', 'After', 'Improvement'],
    ['Response Quality', '6/10', '9.5/10', '+58%'],
    ['Context Efficiency', 'Baseline', '-80% repetition', '80% reduction'],
    ['Problem-Solving Speed', 'Hours', 'Minutes', '80-90% faster'],
    ['Output Variety', 'Text only', 'Multimodal', '4x expansion']
]
improvements_table = Table(improvements_data, colWidths=[1.8*inch, 1.2*inch, 1.5*inch, 1.5*inch])
improvements_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
elements.append(improvements_table)
elements.append(Spacer(1, 20))

# Top Techniques
elements.append(Paragraph("3. TOP 5 MOST HELPFUL TECHNIQUES", heading_style))
techniques_data = [
    ['Rank', 'Technique', 'Impact', 'Rating'],
    ['🥇 #1', 'Brainstorm-Iterate Loop', '50-60% improvement', '⭐⭐⭐⭐⭐'],
    ['🥈 #2', 'Context Loading', '80% efficiency', '⭐⭐⭐⭐⭐'],
    ['🥉 #3', 'Neutral Framing', 'Honest feedback', '⭐⭐⭐⭐⭐'],
    ['#4', 'Map Territory First', 'Research-backed', '⭐⭐⭐⭐⭐'],
    ['#5', 'Multimodal Workflows', 'Time savings', '⭐⭐⭐⭐⭐']
]
techniques_table = Table(techniques_data, colWidths=[0.8*inch, 2*inch, 1.7*inch, 1.5*inch])
techniques_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
elements.append(techniques_table)
elements.append(Spacer(1, 20))

# Challenges
elements.append(Paragraph("4. CHALLENGES & SOLUTIONS (100% Success Rate)", heading_style))
challenges_data = [
    ['Challenge', 'Solution', 'Result'],
    ['Info Overload', 'Specific constraints', '70% reduction'],
    ['Sycophancy', 'Neutral framing', 'Quality improved'],
    ['Context Limits', 'Projects feature', 'Consistency maintained'],
    ['Data Analysis', 'Verify code', 'Errors caught'],
    ['Image Quality', 'Multi-tool workflow', '10-15 min output'],
    ['Model Choice', 'Cross-testing', '30-40% better'],
    ['Safety', 'Plan-Review-Approve', 'Zero data loss'],
    ['Cost Management', 'Strategic use', 'Budget optimized']
]
challenges_table = Table(challenges_data, colWidths=[1.8*inch, 2*inch, 2*inch])
challenges_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 9),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
elements.append(challenges_table)
elements.append(Spacer(1, 20))

# Quality Metrics
elements.append(Paragraph("5. CONTENT QUALITY METRICS", heading_style))
quality_data = [
    ['Quality Factor', 'Score', 'Percentage'],
    ['Comprehensiveness', '19/20', '95%'],
    ['Depth of Analysis', '18/20', '90%'],
    ['Structure & Organization', '20/20', '100%'],
    ['Evidence & Examples', '17/20', '85%'],
    ['Measurable Outcomes', '19/20', '95%'],
    ['Practical Application', '18/20', '90%'],
    ['Critical Thinking', '19/20', '95%'],
    ['Professional Presentation', '20/20', '100%'],
    ['Completeness', '18/20', '90%'],
    ['References & Citations', '20/20', '100%'],
    ['TOTAL', '188/200', '94%']
]
quality_table = Table(quality_data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])
quality_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#e8f5e9')),
    ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
elements.append(quality_table)
elements.append(PageBreak())

# Final Verdict
elements.append(Paragraph("6. FINAL VERDICT", heading_style))
elements.append(Paragraph("<b>✅ EXCELLENT REPORT</b>", normal_style))
elements.append(Spacer(1, 10))
elements.append(Paragraph("<b>Student:</b> Fouzia Sultan", normal_style))
elements.append(Paragraph("<b>Course:</b> AI-101 - AI Prompting in 2026", normal_style))
elements.append(Paragraph("<b>Date:</b> June 24, 2026", normal_style))
elements.append(Spacer(1, 15))

elements.append(Paragraph("<b>Report demonstrates:</b>", normal_style))
elements.append(Paragraph("✅ Complete understanding of all 13 core concepts", normal_style))
elements.append(Paragraph("✅ Clear growth from novice to expert prompting", normal_style))
elements.append(Paragraph("✅ Practical application with measurable results", normal_style))
elements.append(Paragraph("✅ Systematic problem-solving (8/8 challenges solved)", normal_style))
elements.append(Paragraph("✅ Critical thinking and reflection", normal_style))
elements.append(Spacer(1, 20))

# Performance Summary
elements.append(Paragraph("<b>Performance Summary:</b>", normal_style))
performance_data = [
    ['Category', 'Score', 'Grade'],
    ['Technical Understanding', '95%', 'A+'],
    ['Practical Application', '90%', 'A'],
    ['Problem Solving', '95%', 'A+'],
    ['Communication', '100%', 'A+'],
    ['OVERALL', '94%', 'A+']
]
performance_table = Table(performance_data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])
performance_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 11),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ('TOPPADDING', (0, 0), (-1, -1), 10),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#e8f5e9')),
    ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
    ('FONTSIZE', (0, -1), (-1, -1), 13),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
elements.append(performance_table)
elements.append(Spacer(1, 20))

elements.append(Paragraph("<b>Status: ✅ READY FOR SUBMISSION</b>", normal_style))
elements.append(Spacer(1, 15))
elements.append(Paragraph("Evaluated by: Claude Code (Deep Analysis Mode)", normal_style))
elements.append(Paragraph("Evaluation Date: June 24, 2026", normal_style))
elements.append(Paragraph("Confidence Level: 95%", normal_style))

# Build PDF
doc.build(elements)
print(f"PDF created successfully: {pdf_file}")
print(f"Location: C:\\Users\\Star\\Downloads\\lecture_2_assignment\\{pdf_file}")
