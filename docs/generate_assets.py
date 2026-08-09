#!/usr/bin/env python3
"""
EcoVerify Final Asset Generator Script
Generates docs/EcoVerify_Round1_FINAL.pptx and docs/EcoVerify_Round1_FINAL.pdf
for Round 1 submission to 2nd NextGen Hackathon 2026.
"""

import os
import sys

def create_presentation():
    try:
        from pptx import Presentation
        from pptx.util import Inches, Pt
        from pptx.enum.text import PP_ALIGN
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE
    except ImportError:
        os.system("pip install python-pptx --quiet")
        from pptx import Presentation
        from pptx.util import Inches, Pt
        from pptx.enum.text import PP_ALIGN
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette
    DARK_BG = RGBColor(13, 17, 23)        # #0D1117
    CARD_BG = RGBColor(22, 27, 34)        # #161B22
    ACCENT_GREEN = RGBColor(34, 197, 94)  # #22C55E
    TEXT_WHITE = RGBColor(240, 246, 252)  # #F0F6FC
    TEXT_MUTED = RGBColor(139, 148, 158) # #8B949E
    ACCENT_RED = RGBColor(239, 68, 68)    # #EF4444
    ACCENT_YELLOW = RGBColor(234, 179, 8)  # #EAB308

    blank_layout = prs.slide_layouts[6]

    slides_data = [
        {
            "title": "ECOVERIFY",
            "subtitle": "AI Agents That Fact-Check Corporate Green Claims",
            "meta": "Theme: GreenTech & Climate Action | ACM Fremont × SCRS NextGen 2026\nMandhati Sai Ganesh (@mandhatisaiganesh)",
            "type": "title"
        },
        {
            "title": "THE PROBLEM",
            "type": "metrics",
            "cards": [
                {"stat": "1,500+", "label": "Unverified Claims", "sub": "Published in marketing daily"},
                {"stat": "53%", "label": "Vague or Unfounded", "sub": "Found in EU green claims report"},
                {"stat": "$500B+", "label": "Capital Misdirected", "sub": "Away from real climate solutions annually"}
            ]
        },
        {
            "title": "WHY EXISTING APPROACHES FALL SHORT",
            "type": "comparison",
            "left": {"title": "Internal Carbon Software (Persefoni/Watershed)", "points": ["Companies measure themselves (self-reporting bias)", "Focus on internal reporting, not public auditing"]},
            "right": {"title": "Enterprise ESG Ratings (Sustainalytics/RepRisk)", "points": ["Opaque 3-digit aggregate scores", "Prohibitive $50,000+/year subscription cost"]}
        },
        {
            "title": "OUR SOLUTION",
            "type": "solution",
            "steps": ["Enter Company URL", "7 Specialized AI Agents", "GreenCheck Report Card"],
            "badges": ["External Public Data Access", "RAG Grounded Reasoning", "Transparent Evidence Trails"]
        },
        {
            "title": "HOW ECOVERIFY WORKS",
            "type": "verdicts",
            "verdicts": [
                {"color": ACCENT_GREEN, "tag": "SUPPORTED", "desc": "Verified by official regulatory compliance data"},
                {"color": ACCENT_YELLOW, "tag": "MISLEADING", "desc": "Omits negative context or cherry-picks data"},
                {"color": TEXT_MUTED, "tag": "UNVERIFIED", "desc": "Insufficient public regulatory records exist"},
                {"color": ACCENT_RED, "tag": "CONTRADICTED", "desc": "Direct conflict with EPA/SEC regulatory records"}
            ]
        },
        {
            "title": "7-AGENT ARCHITECTURE",
            "type": "architecture",
            "pipeline": [
                "1. Claim Extractor", "2. Evidence Hunter", "3. Source Credibility Evaluator",
                "4. Contradiction Detector", "5. RAG Reasoner", "6. Trust Scorer", "7. Report Generator"
            ],
            "note": "RAG Context Isolation Prevents Memory-Based Hallucinated Citations"
        },
        {
            "title": "THE VERIFICATION REPORT",
            "type": "diff",
            "items": [
                {"num": "01", "title": "Adversarial External Verification", "desc": "Verifies from outside government databases (EPA/SEC)"},
                {"num": "02", "title": "Line-Item Citation Trails", "desc": "Links claims directly to official public record URLs"},
                {"num": "03", "title": "Public & Democratized", "desc": "Free web interface for public transparency"}
            ]
        },
        {
            "title": "IMPACT + TARGET USERS",
            "type": "users",
            "users": [
                {"role": "Conscious Consumers", "action": "Verify product sustainability claims before buying"},
                {"role": "Journalists & NGOs", "action": "Research corporate compliance records rapidly"},
                {"role": "Retail Investors", "action": "Conduct claim-level ESG due diligence"}
            ]
        },
        {
            "title": "TECHNOLOGY + 48-HOUR BUILD PLAN",
            "type": "tech",
            "stack": "React  •  FastAPI  •  Google Gemini  •  ChromaDB  •  EPA/SEC APIs",
            "day1": "Day 1: Agent Pipeline + FastAPI Backend + Real-time WebSockets",
            "day2": "Day 2: Report Card UI + Evidence Deep-Dive + PDF Export"
        },
        {
            "title": "ECOVERIFY",
            "quote": "\"Green claims deserve more than trust.\nThey deserve evidence.\"",
            "closing": "Mandhati Sai Ganesh (@mandhatisaiganesh)\n2nd NextGen Hackathon 2026 | ACM Fremont Chapter × SCRS",
            "type": "closing"
        }
    ]

    for data in slides_data:
        slide = prs.slides.add_slide(blank_layout)
        
        # Background shape
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = DARK_BG
        bg.line.fill.background()

        # Title formatting
        if data["type"] != "title" and data["type"] != "closing":
            tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.733), Inches(0.8))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = data["title"]
            p.font.size = Pt(28)
            p.font.bold = True
            p.font.color.rgb = TEXT_WHITE
            p.font.name = "Arial"

        if data["type"] == "title":
            tb = slide.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.333), Inches(3.5))
            tf = tb.text_frame
            tf.word_wrap = True
            
            p1 = tf.paragraphs[0]
            p1.text = data["title"]
            p1.font.size = Pt(54)
            p1.font.bold = True
            p1.font.color.rgb = ACCENT_GREEN
            p1.alignment = PP_ALIGN.CENTER

            p2 = tf.add_paragraph()
            p2.text = data["subtitle"]
            p2.font.size = Pt(24)
            p2.font.color.rgb = TEXT_WHITE
            p2.alignment = PP_ALIGN.CENTER
            p2.space_before = Pt(20)

            p3 = tf.add_paragraph()
            p3.text = data["meta"]
            p3.font.size = Pt(14)
            p3.font.color.rgb = TEXT_MUTED
            p3.alignment = PP_ALIGN.CENTER
            p3.space_before = Pt(30)

        elif data["type"] == "metrics":
            for i, card in enumerate(data["cards"]):
                left = Inches(0.8 + i * 3.9)
                top = Inches(1.8)
                width = Inches(3.7)
                height = Inches(4.5)

                card_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
                card_box.fill.solid()
                card_box.fill.fore_color.rgb = CARD_BG
                card_box.line.color.rgb = ACCENT_GREEN

                tf = card_box.text_frame
                tf.word_wrap = True
                
                p = tf.paragraphs[0]
                p.text = card["stat"]
                p.font.size = Pt(44)
                p.font.bold = True
                p.font.color.rgb = ACCENT_GREEN
                p.alignment = PP_ALIGN.CENTER

                p2 = tf.add_paragraph()
                p2.text = card["label"]
                p2.font.size = Pt(20)
                p2.font.bold = True
                p2.font.color.rgb = TEXT_WHITE
                p2.alignment = PP_ALIGN.CENTER
                p2.space_before = Pt(15)

                p3 = tf.add_paragraph()
                p3.text = card["sub"]
                p3.font.size = Pt(14)
                p3.font.color.rgb = TEXT_MUTED
                p3.alignment = PP_ALIGN.CENTER
                p3.space_before = Pt(10)

        elif data["type"] == "comparison":
            for i, side_key in enumerate(["left", "right"]):
                side = data[side_key]
                left = Inches(0.8 + i * 5.9)
                top = Inches(1.8)
                width = Inches(5.6)
                height = Inches(4.5)

                card_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
                card_box.fill.solid()
                card_box.fill.fore_color.rgb = CARD_BG
                card_box.line.color.rgb = ACCENT_RED if i == 0 else ACCENT_YELLOW

                tf = card_box.text_frame
                tf.word_wrap = True
                
                p = tf.paragraphs[0]
                p.text = side["title"]
                p.font.size = Pt(20)
                p.font.bold = True
                p.font.color.rgb = TEXT_WHITE

                for pt in side["points"]:
                    p_pt = tf.add_paragraph()
                    p_pt.text = "• " + pt
                    p_pt.font.size = Pt(16)
                    p_pt.font.color.rgb = TEXT_MUTED
                    p_pt.space_before = Pt(15)

        elif data["type"] == "solution":
            for i, step in enumerate(data["steps"]):
                left = Inches(0.8 + i * 3.9)
                top = Inches(2.0)
                width = Inches(3.7)
                height = Inches(1.8)

                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
                box.fill.solid()
                box.fill.fore_color.rgb = CARD_BG
                box.line.color.rgb = ACCENT_GREEN

                tf = box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = f"Step {i+1}\n" + step
                p.font.size = Pt(18)
                p.font.bold = True
                p.font.color.rgb = ACCENT_GREEN
                p.alignment = PP_ALIGN.CENTER

            for i, badge in enumerate(data["badges"]):
                left = Inches(0.8 + i * 3.9)
                top = Inches(4.5)
                width = Inches(3.7)
                height = Inches(1.5)

                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
                box.fill.solid()
                box.fill.fore_color.rgb = CARD_BG
                box.line.color.rgb = TEXT_MUTED

                tf = box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = badge
                p.font.size = Pt(16)
                p.font.color.rgb = TEXT_WHITE
                p.alignment = PP_ALIGN.CENTER

        elif data["type"] == "verdicts":
            for i, v in enumerate(data["verdicts"]):
                left = Inches(0.8 + i * 2.95)
                top = Inches(2.0)
                width = Inches(2.7)
                height = Inches(4.5)

                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
                box.fill.solid()
                box.fill.fore_color.rgb = CARD_BG
                box.line.color.rgb = v["color"]

                tf = box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = v["tag"]
                p.font.size = Pt(22)
                p.font.bold = True
                p.font.color.rgb = v["color"]
                p.alignment = PP_ALIGN.CENTER

                p2 = tf.add_paragraph()
                p2.text = v["desc"]
                p2.font.size = Pt(14)
                p2.font.color.rgb = TEXT_WHITE
                p2.alignment = PP_ALIGN.CENTER
                p2.space_before = Pt(20)

        elif data["type"] == "architecture":
            tb = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.5))
            tf = tb.text_frame
            tf.word_wrap = True
            
            p = tf.paragraphs[0]
            p.text = "7-Agent Multi-Stage Execution Pipeline:"
            p.font.size = Pt(20)
            p.font.bold = True
            p.font.color.rgb = ACCENT_GREEN

            for step in data["pipeline"]:
                p_s = tf.add_paragraph()
                p_s.text = "  ➔  " + step
                p_s.font.size = Pt(16)
                p_s.font.color.rgb = TEXT_WHITE
                p_s.space_before = Pt(6)

            p_n = tf.add_paragraph()
            p_n.text = "\n" + data["note"]
            p_n.font.size = Pt(16)
            p_n.font.bold = True
            p_n.font.color.rgb = ACCENT_GREEN

        elif data["type"] == "diff":
            for i, item in enumerate(data["items"]):
                top = Inches(1.8 + i * 1.6)
                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top, Inches(11.733), Inches(1.3))
                box.fill.solid()
                box.fill.fore_color.rgb = CARD_BG
                box.line.color.rgb = ACCENT_GREEN

                tf = box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = f"{item['num']}. {item['title']} — {item['desc']}"
                p.font.size = Pt(18)
                p.font.bold = True
                p.font.color.rgb = TEXT_WHITE

        elif data["type"] == "users":
            for i, u in enumerate(data["users"]):
                left = Inches(0.8 + i * 3.9)
                top = Inches(2.0)
                width = Inches(3.7)
                height = Inches(4.2)

                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
                box.fill.solid()
                box.fill.fore_color.rgb = CARD_BG
                box.line.color.rgb = ACCENT_GREEN

                tf = box.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = u["role"]
                p.font.size = Pt(22)
                p.font.bold = True
                p.font.color.rgb = ACCENT_GREEN
                p.alignment = PP_ALIGN.CENTER

                p2 = tf.add_paragraph()
                p2.text = u["action"]
                p2.font.size = Pt(16)
                p2.font.color.rgb = TEXT_WHITE
                p2.alignment = PP_ALIGN.CENTER
                p2.space_before = Pt(20)

        elif data["type"] == "tech":
            box1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.733), Inches(1.5))
            box1.fill.solid()
            box1.fill.fore_color.rgb = CARD_BG
            box1.line.color.rgb = ACCENT_GREEN
            tf1 = box1.text_frame
            p1 = tf1.paragraphs[0]
            p1.text = "Technology Stack\n" + data["stack"]
            p1.font.size = Pt(20)
            p1.font.bold = True
            p1.font.color.rgb = TEXT_WHITE
            p1.alignment = PP_ALIGN.CENTER

            box2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.7), Inches(5.6), Inches(2.8))
            box2.fill.solid()
            box2.fill.fore_color.rgb = CARD_BG
            box2.line.color.rgb = TEXT_MUTED
            tf2 = box2.text_frame
            p2 = tf2.paragraphs[0]
            p2.text = data["day1"]
            p2.font.size = Pt(18)
            p2.font.color.rgb = TEXT_WHITE

            box3 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(3.7), Inches(5.6), Inches(2.8))
            box3.fill.solid()
            box3.fill.fore_color.rgb = CARD_BG
            box3.line.color.rgb = ACCENT_GREEN
            tf3 = box3.text_frame
            p3 = tf3.paragraphs[0]
            p3.text = data["day2"]
            p3.font.size = Pt(18)
            p3.font.color.rgb = TEXT_WHITE

        elif data["type"] == "closing":
            tb = slide.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.333), Inches(4.0))
            tf = tb.text_frame
            tf.word_wrap = True
            
            p1 = tf.paragraphs[0]
            p1.text = data["title"]
            p1.font.size = Pt(48)
            p1.font.bold = True
            p1.font.color.rgb = ACCENT_GREEN
            p1.alignment = PP_ALIGN.CENTER

            p2 = tf.add_paragraph()
            p2.text = data["quote"]
            p2.font.size = Pt(24)
            p2.font.italic = True
            p2.font.color.rgb = TEXT_WHITE
            p2.alignment = PP_ALIGN.CENTER
            p2.space_before = Pt(25)

            p3 = tf.add_paragraph()
            p3.text = data["closing"]
            p3.font.size = Pt(16)
            p3.font.color.rgb = TEXT_MUTED
            p3.alignment = PP_ALIGN.CENTER
            p3.space_before = Pt(35)

    out_pptx = "docs/EcoVerify_Round1_FINAL.pptx"
    prs.save(out_pptx)
    print(f"✅ Generated Final Presentation: {out_pptx}")

def create_pdf():
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
    except ImportError:
        os.system("pip install reportlab --quiet")
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors

    out_pdf = "docs/EcoVerify_Round1_FINAL.pdf"
    doc = SimpleDocTemplate(out_pdf, pagesize=letter, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40)
    story = []

    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#166534')
    )

    h1_style = ParagraphStyle(
        'DocH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#15803D'),
        spaceBefore=12,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'DocBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#1F2937'),
        spaceAfter=6
    )

    quote_style = ParagraphStyle(
        'DocQuote',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#047857'),
        spaceBefore=4,
        spaceAfter=8
    )

    story.append(Paragraph("EcoVerify — Round 1 Submission Proposal", title_style))
    story.append(Paragraph("<b>Hackathon:</b> 2nd NextGen Hackathon 2026 | ACM Fremont × SCRS", body_style))
    story.append(Paragraph("<b>Theme:</b> GreenTech & Climate Action | <b>Submission Date:</b> August 12, 2026", body_style))
    story.append(Paragraph("<b>Lead Author:</b> Mandhati Sai Ganesh (<a href='https://github.com/mandhatisaiganesh'>@mandhatisaiganesh</a>)", body_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#166534'), spaceBefore=8, spaceAfter=12))

    story.append(Paragraph("Tagline & Core Value Proposition", h1_style))
    story.append(Paragraph('"AI agents that fact-check corporate green claims by cross-referencing web marketing against authoritative government and regulatory compliance databases."', quote_style))

    story.append(Paragraph("1. Problem Statement", h1_style))
    story.append(Paragraph("Greenwashing misdirects over <b>$500 billion annually</b> in green investment capital. Over 1,500 unverified claims appear daily in corporate communications, and the European Commission found that 53% of corporate green claims are vague, misleading, or unfounded. Manual ESG auditing costs $50,000+ per company, leaving consumers and retail investors without accessible claim verification tools.", body_style))

    story.append(Paragraph("2. Why Existing Approaches Fall Short", h1_style))
    story.append(Paragraph("• <b>Internal Carbon Software (Persefoni, Watershed):</b> Designed for self-reporting. Companies measure themselves; no external auditing of public marketing statements.<br/>• <b>Enterprise ESG Ratings (Sustainalytics, RepRisk):</b> Output opaque 3-digit scores for institutional funds at $50,000+/year, lacking line-item claim verification or public access.<br/>• <b>AI Compliance Scanners (Manifest Climate):</b> Check if reports conform to CSRD/TCFD frameworks without verifying assertions against external government compliance databases.", body_style))

    story.append(Paragraph("3. Proposed Solution", h1_style))
    story.append(Paragraph("EcoVerify is an autonomous multi-agent AI system that investigates public corporate environmental claims from the <b>outside in</b>. It extracts claims from web pages, harvests official evidence (EPA ECHO, SEC EDGAR, NewsAPI), assesses source credibility, detects metric contradictions, runs RAG-grounded environmental reasoning, and generates an interactive <b>GreenCheck Report Card</b>.", body_style))

    story.append(Paragraph("4. 7-Agent Architecture Overview", h1_style))
    
    table_data = [
        ["Agent", "Primary Responsibility", "Tools / Data Sources", "Validation"],
        ["1. Claim Extractor", "Extract discrete green claims & metrics", "BeautifulSoup, Gemini NLP", "Pydantic Schema"],
        ["2. Evidence Hunter", "Query regulatory & news databases", "EPA ECHO, SEC EDGAR, ChromaDB", "Cosine > 0.65"],
        ["3. Credibility Evaluator", "Assign Tier 1-4 authority weights", "Domain Whitelist, Registrar", "SSL / Domain Regex"],
        ["4. Contradiction Detector", "Flag metric & temporal conflicts", "Gemini Chain-of-Thought", "Numeric Sign Delta"],
        ["5. RAG Environmental Reasoner", "Synthesize veracity (RAG context only)", "Gemini 2.0 Flash (RAG prompt)", "RAG Context Match"],
        ["6. Trust Scoring Engine", "Compute company Trust Score (0-100)", "Deterministic Scoring Model", "Range [0-100]"],
        ["7. Report Generator", "Format UI state & generate PDF", "Jinja2, WeasyPrint, WebSockets", "Schema Check"]
    ]

    t = Table(table_data, colWidths=[110, 180, 140, 100])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#166534')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9),
        ('BOTTOMPADDING', (0,0), (-1,0), 6),
        ('TOPPADDING', (0,0), (-1,0), 6),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D1D5DB')),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t)
    story.append(Spacer(1, 10))

    story.append(Paragraph("5. Unique Innovations", h1_style))
    story.append(Paragraph("1. <b>Adversarial External Verification:</b> Investigates from the outside using government records rather than self-reported data.<br/>2. <b>Line-Item Citation Trails:</b> Replaces opaque scores with direct clickable URL citations to official regulatory records.<br/>3. <b>Public Accessibility:</b> Democratizes corporate environmental verification via a free public web application.", body_style))

    story.append(Paragraph("6. Technology Stack & 48-Hour Development Plan", h1_style))
    story.append(Paragraph("<b>Stack:</b> React, Vite, Vanilla CSS, FastAPI, WebSockets, Google Gemini 2.0 Flash, ChromaDB, SQLite, EPA ECHO API, SEC EDGAR API.<br/><b>Day 1 (H0-H12):</b> Agent Pipeline, EPA/SEC API Integrations, FastAPI Backend, WebSocket Real-time Feed.<br/><b>Day 2 (H12-H24):</b> Report Card UI, Evidence Trail Deep-Dive, Controlled Benchmark Corpus, PDF Generator, Pitch Rehearsal.", body_style))

    doc.build(story)
    print(f"✅ Generated Final PDF Proposal: {out_pdf}")

if __name__ == "__main__":
    create_presentation()
    create_pdf()
