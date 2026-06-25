import subprocess
import sys

# First, let's try to install required libraries
print("Installing required libraries...")

# Try to install markdown and weasyprint
try:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "markdown", "weasyprint", "-q"])
    print("Libraries installed successfully!")
except:
    print("Error installing libraries. Trying alternative method...")

# Now convert markdown to PDF
try:
    import markdown
    from weasyprint import HTML, CSS

    # Read the markdown file
    with open('Report_Analysis_Chart.md', 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Convert markdown to HTML
    html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])

    # Add CSS styling
    html_with_style = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                padding: 40px;
                max-width: 1000px;
                margin: 0 auto;
            }}
            h1 {{
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
            }}
            h2 {{
                color: #34495e;
                margin-top: 30px;
                border-bottom: 2px solid #95a5a6;
                padding-bottom: 5px;
            }}
            h3 {{
                color: #7f8c8d;
                margin-top: 20px;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
                font-size: 12px;
            }}
            th, td {{
                border: 1px solid #bdc3c7;
                padding: 8px;
                text-align: left;
            }}
            th {{
                background-color: #3498db;
                color: white;
                font-weight: bold;
            }}
            tr:nth-child(even) {{
                background-color: #ecf0f1;
            }}
            code, pre {{
                background-color: #f4f4f4;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
            }}
            pre {{
                padding: 15px;
                overflow-x: auto;
            }}
            .score-box {{
                background-color: #e8f5e9;
                border: 2px solid #4caf50;
                padding: 20px;
                border-radius: 5px;
                margin: 20px 0;
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    # Convert HTML to PDF
    HTML(string=html_with_style).write_pdf('Report_Analysis_Chart.pdf')
    print("✅ PDF created successfully: Report_Analysis_Chart.pdf")

except Exception as e:
    print(f"Error with weasyprint: {e}")
    print("Trying alternative method with reportlab...")

    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "reportlab", "-q"])
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_CENTER, TA_LEFT

        # Read the markdown file
        with open('Report_Analysis_Chart.md', 'r', encoding='utf-8') as f:
            content = f.read()

        # Create PDF
        pdf = SimpleDocTemplate("Report_Analysis_Chart.pdf", pagesize=A4)
        styles = getSampleStyleSheet()
        story = []

        # Add title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=30,
            alignment=TA_CENTER
        )

        story.append(Paragraph("AI Prompting Lab Report - Analysis Chart", title_style))
        story.append(Paragraph("Student: Fouzia Sultan", styles['Normal']))
        story.append(Paragraph("Analysis Date: June 24, 2026", styles['Normal']))
        story.append(Spacer(1, 20))

        # Add score box
        score_data = [
            ['OVERALL ASSESSMENT SCORE', '94/100'],
            ['LETTER GRADE', 'A+'],
            ['STATUS', '✅ READY TO SUBMIT']
        ]
        score_table = Table(score_data, colWidths=[4*inch, 2*inch])
        score_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#e8f5e9')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 14),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#4caf50'))
        ]))
        story.append(score_table)
        story.append(Spacer(1, 30))

        # Add main content
        lines = content.split('\n')
        for line in lines[:100]:  # First 100 lines
            if line.startswith('# '):
                story.append(Paragraph(line.replace('# ', ''), styles['Heading1']))
            elif line.startswith('## '):
                story.append(Paragraph(line.replace('## ', ''), styles['Heading2']))
            elif line.startswith('### '):
                story.append(Paragraph(line.replace('### ', ''), styles['Heading3']))
            elif line.strip():
                story.append(Paragraph(line, styles['Normal']))
            story.append(Spacer(1, 6))

        pdf.build(story)
        print("✅ PDF created successfully with reportlab: Report_Analysis_Chart.pdf")

    except Exception as e2:
        print(f"Error with reportlab: {e2}")
        print("Please install one of these tools manually:")
        print("  pip install weasyprint")
        print("  OR")
        print("  pip install reportlab")
