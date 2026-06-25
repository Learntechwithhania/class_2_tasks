from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import re

# Read the markdown file
input_file = "AI_Prompting_2026_Complete_Slides.md"
output_file = "AI_Prompting_2026_Slides_Presentation.pdf"

with open(input_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Split content by slide separator (---)
slides_raw = content.split('\n---\n')

# Create PDF with landscape orientation for presentation
doc = SimpleDocTemplate(
    output_file,
    pagesize=landscape(A4),
    rightMargin=40,
    leftMargin=40,
    topMargin=40,
    bottomMargin=40
)

# Styles
styles = getSampleStyleSheet()

# Custom styles for presentation
title_style = ParagraphStyle(
    'SlideTitle',
    parent=styles['Heading1'],
    fontSize=28,
    textColor=colors.HexColor('#2c3e50'),
    alignment=TA_CENTER,
    spaceAfter=20,
    fontName='Helvetica-Bold'
)

subtitle_style = ParagraphStyle(
    'SlideSubtitle',
    parent=styles['Heading2'],
    fontSize=20,
    textColor=colors.HexColor('#3498db'),
    alignment=TA_CENTER,
    spaceAfter=15,
    fontName='Helvetica-Bold'
)

heading_style = ParagraphStyle(
    'SlideHeading',
    parent=styles['Heading2'],
    fontSize=18,
    textColor=colors.HexColor('#2c3e50'),
    spaceAfter=12,
    fontName='Helvetica-Bold'
)

subheading_style = ParagraphStyle(
    'SlideSubheading',
    parent=styles['Heading3'],
    fontSize=14,
    textColor=colors.HexColor('#34495e'),
    spaceAfter=10,
    fontName='Helvetica-Bold'
)

normal_style = ParagraphStyle(
    'SlideNormal',
    parent=styles['Normal'],
    fontSize=12,
    textColor=colors.black,
    spaceAfter=8,
    leading=16
)

bullet_style = ParagraphStyle(
    'SlideBullet',
    parent=styles['Normal'],
    fontSize=12,
    textColor=colors.black,
    leftIndent=20,
    spaceAfter=6,
    leading=16
)

section_header_style = ParagraphStyle(
    'SectionHeader',
    parent=styles['Heading1'],
    fontSize=32,
    textColor=colors.white,
    alignment=TA_CENTER,
    spaceAfter=0,
    fontName='Helvetica-Bold'
)

elements = []

def process_line(line):
    """Process markdown formatting in a line"""
    # Bold
    line = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', line)
    # Italic
    line = re.sub(r'\*(.+?)\*', r'<i>\1</i>', line)
    # Code
    line = re.sub(r'`(.+?)`', r'<font face="Courier">\1</font>', line)
    return line

def parse_slide(slide_text):
    """Parse a single slide and return formatted elements"""
    slide_elements = []
    lines = slide_text.strip().split('\n')

    if not lines or not lines[0].strip():
        return slide_elements

    # Check if this is a section header (starts with # and is all caps)
    first_line = lines[0].strip()
    if first_line.startswith('# ') and len(lines) > 1:
        section_title = first_line.lstrip('#').strip()
        if section_title.isupper() or 'PART' in section_title:
            # This is a section divider
            # Add colored background effect with spacers
            slide_elements.append(Spacer(1, 2*inch))
            p = Paragraph(section_title, section_header_style)
            # Create a colored table as background
            t = Table([[p]], colWidths=[7*inch])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#3498db')),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('TOPPADDING', (0, 0), (-1, -1), 30),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 30),
            ]))
            slide_elements.append(t)
            return slide_elements

    in_table = False
    table_rows = []

    for line in lines:
        line = line.strip()

        if not line:
            if in_table and table_rows:
                # End of table
                if len(table_rows) > 1:
                    col_count = len(table_rows[0])
                    col_width = 6.5 * inch / col_count
                    t = Table(table_rows, colWidths=[col_width] * col_count)
                    t.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, -1), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                        ('TOPPADDING', (0, 0), (-1, -1), 6),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                        ('GRID', (0, 0), (-1, -1), 1, colors.black)
                    ]))
                    slide_elements.append(t)
                    slide_elements.append(Spacer(1, 10))
                table_rows = []
                in_table = False
            else:
                slide_elements.append(Spacer(1, 6))
            continue

        # Table detection
        if '|' in line and not line.startswith('#'):
            cells = [cell.strip() for cell in line.split('|')]
            cells = [c for c in cells if c]  # Remove empty cells
            if cells:
                # Skip separator rows
                if not all(c.replace('-', '').replace(':', '').strip() == '' for c in cells):
                    table_rows.append(cells)
                    in_table = True
            continue

        # Headings
        if line.startswith('## '):
            if in_table and table_rows:
                # Finish table before heading
                if len(table_rows) > 1:
                    col_count = len(table_rows[0])
                    col_width = 6.5 * inch / col_count
                    t = Table(table_rows, colWidths=[col_width] * col_count)
                    t.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, -1), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                        ('TOPPADDING', (0, 0), (-1, -1), 6),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                        ('GRID', (0, 0), (-1, -1), 1, colors.black)
                    ]))
                    slide_elements.append(t)
                table_rows = []
                in_table = False

            text = process_line(line.lstrip('#').strip())
            slide_elements.append(Paragraph(text, subtitle_style))
        elif line.startswith('# '):
            text = process_line(line.lstrip('#').strip())
            slide_elements.append(Paragraph(text, title_style))
        elif line.startswith('### '):
            text = process_line(line.lstrip('#').strip())
            slide_elements.append(Paragraph(text, subheading_style))
        elif line.startswith('**') and line.endswith('**'):
            text = process_line(line)
            slide_elements.append(Paragraph(text, heading_style))
        # Bullet points
        elif line.startswith('- ') or line.startswith('* '):
            text = process_line(line.lstrip('-*').strip())
            slide_elements.append(Paragraph('• ' + text, bullet_style))
        # Numbered lists
        elif re.match(r'^\d+\.', line):
            text = process_line(line)
            slide_elements.append(Paragraph(text, bullet_style))
        # Checkmarks
        elif line.startswith('✅'):
            text = process_line(line)
            slide_elements.append(Paragraph(text, bullet_style))
        # Regular text
        else:
            text = process_line(line)
            if text:
                slide_elements.append(Paragraph(text, normal_style))

    # Handle table at end of slide
    if in_table and table_rows and len(table_rows) > 1:
        col_count = len(table_rows[0])
        col_width = 6.5 * inch / col_count
        t = Table(table_rows, colWidths=[col_width] * col_count)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        slide_elements.append(t)

    return slide_elements

# Process all slides
for i, slide in enumerate(slides_raw):
    if slide.strip():
        slide_content = parse_slide(slide)
        if slide_content:
            elements.extend(slide_content)
            # Add page break after each slide except the last one
            if i < len(slides_raw) - 1:
                elements.append(PageBreak())

# Build PDF
doc.build(elements)

print(f"PDF presentation created successfully!")
print(f"File: {output_file}")
print(f"Location: C:\\Users\\Star\\Downloads\\lecture_2_assignment\\{output_file}")
print(f"Total slides processed: {len(slides_raw)}")
