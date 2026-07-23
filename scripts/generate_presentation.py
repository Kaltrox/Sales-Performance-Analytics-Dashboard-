import pptx
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os

def create_presentation():
    prs = pptx.Presentation()
    
    # 16:9 Aspect Ratio
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]
    
    # Theme Colors
    BG_COLOR = RGBColor(0x0F, 0x17, 0x2A)       # Dark Navy
    CARD_BG = RGBColor(0x1E, 0x29, 0x3B)        # Slate Card
    ACCENT_BLUE = RGBColor(0x38, 0xBD, 0xF8)    # Sky Blue
    ACCENT_GREEN = RGBColor(0x34, 0xD3, 0x99)   # Mint Green
    TEXT_WHITE = RGBColor(0xFF, 0xFF, 0xFF)     # White
    TEXT_MUTED = RGBColor(0x94, 0xA3, 0xB8)     # Light Gray
    
    def set_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = BG_COLOR

    # ----------------------------------------------------
    # SLIDE 1: Title Slide
    # ----------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    set_background(slide1)
    
    tb1 = slide1.shapes.add_textbox(Inches(1.5), Inches(2.2), Inches(10.33), Inches(3.0))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    
    p1 = tf1.paragraphs[0]
    p1.text = "Sales Performance Analytics Dashboard"
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = ACCENT_BLUE
    p1.alignment = PP_ALIGN.CENTER
    
    p2 = tf1.add_paragraph()
    p2.text = "An Interactive Business Intelligence Solution for Sales Analysis & Executive Decision Support"
    p2.font.size = Pt(20)
    p2.font.color.rgb = TEXT_WHITE
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(15)
    
    p3 = tf1.add_paragraph()
    p3.text = "Dataset: 3,000 Sales Transactions | Period: 2023 - 2026"
    p3.font.size = Pt(14)
    p3.font.color.rgb = TEXT_MUTED
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(25)

    # ----------------------------------------------------
    # SLIDE 2: Business Problem & Objectives
    # ----------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    set_background(slide2)
    
    # Title
    tb = slide2.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.7), Inches(1.0))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "Problem Statement & Objectives"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE
    
    # Content Card 1
    box1 = slide2.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    box1.fill.solid()
    box1.fill.fore_color.rgb = CARD_BG
    box1.line.color.rgb = ACCENT_BLUE
    
    tf_b1 = box1.text_frame
    tf_b1.word_wrap = True
    p = tf_b1.paragraphs[0]
    p.text = "❌ The Problem"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0xF8, 0x71, 0x71)
    
    p_sub = tf_b1.add_paragraph()
    p_sub.text = (
        "• Sales transactions stored in static spreadsheets make trend detection difficult.\n\n"
        "• Manual calculations delay critical management decisions.\n\n"
        "• Unidentified loss-making products erode overall corporate net margin."
    )
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = TEXT_WHITE
    p_sub.space_before = Pt(15)
    
    # Content Card 2
    box2 = slide2.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8))
    box2.fill.solid()
    box2.fill.fore_color.rgb = CARD_BG
    box2.line.color.rgb = ACCENT_GREEN
    
    tf_b2 = box2.text_frame
    tf_b2.word_wrap = True
    p = tf_b2.paragraphs[0]
    p.text = "🎯 Project Objectives"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    p_sub = tf_b2.add_paragraph()
    p_sub.text = (
        "• Build an interactive Streamlit + Plotly BI Analytics dashboard.\n\n"
        "• Track real-time KPIs: Sales, Profit, Orders, AOV, Avg Discount.\n\n"
        "• Compare category, regional, and customer segment dynamics.\n\n"
        "• Provide dynamic multi-filter capability and CSV export."
    )
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = TEXT_WHITE
    p_sub.space_before = Pt(15)

    # ----------------------------------------------------
    # SLIDE 3: Key Performance Indicators Overview
    # ----------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    set_background(slide3)
    
    tb = slide3.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.7), Inches(1.0))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "Top-Line KPI Metric Overview"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE
    
    kpis = [
        ("Total Sales", "$1,448,520", "💼 Gross Revenue Generated", ACCENT_BLUE),
        ("Total Profit", "$342,180", "📈 23.6% Net Margin", ACCENT_GREEN),
        ("Total Orders", "3,000", "📦 Fulfilled Transactions", RGBColor(0xFB, 0xBF, 0x24)),
        ("Avg Order Value", "$482.84", "🛒 Per Basket Spend", RGBColor(0xC0, 0x84, 0xFC))
    ]
    
    for i, (title, val, sub, color) in enumerate(kpis):
        left = Inches(0.8 + i * 2.95)
        card = slide3.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(2.2), Inches(2.7), Inches(3.6))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = color
        
        tf_c = card.text_frame
        tf_c.word_wrap = True
        
        p = tf_c.paragraphs[0]
        p.text = title.upper()
        p.font.size = Pt(14)
        p.font.color.rgb = TEXT_MUTED
        p.alignment = PP_ALIGN.CENTER
        
        p_val = tf_c.add_paragraph()
        p_val.text = val
        p_val.font.size = Pt(28)
        p_val.font.bold = True
        p_val.font.color.rgb = color
        p_val.alignment = PP_ALIGN.CENTER
        p_val.space_before = Pt(20)
        
        p_sub = tf_c.add_paragraph()
        p_sub.text = sub
        p_sub.font.size = Pt(12)
        p_sub.font.color.rgb = TEXT_WHITE
        p_sub.alignment = PP_ALIGN.CENTER
        p_sub.space_before = Pt(20)

    # ----------------------------------------------------
    # SLIDE 4: Strategic Recommendations
    # ----------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    set_background(slide4)
    
    tb = slide4.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.7), Inches(1.0))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "Strategic Recommendations for Executive Leadership"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE
    
    recs_card = slide4.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.73), Inches(4.8))
    recs_card.fill.solid()
    recs_card.fill.fore_color.rgb = CARD_BG
    recs_card.line.color.rgb = ACCENT_BLUE
    
    tf_r = recs_card.text_frame
    tf_r.word_wrap = True
    
    points = [
        ("1. Cap Discount Thresholds on Bulky Items", "Limit discounts on Furniture (Tables/Desks) to max 15% to safeguard margins from falling negative."),
        ("2. Expand High-Margin Bundling", "Combine Technology hardware (Laptops) with high-margin Office Supplies (Accessories, Storage)."),
        ("3. Regional Inventory Optimization", "Prioritize West & East warehouses with 60% of top-tier stock to meet elevated demand momentum."),
        ("4. Drive Direct Payment Channels", "Promote UPI and direct Online transactions to minimize third-party merchant processing fees.")
    ]
    
    for idx, (head, desc) in enumerate(points):
        p_h = tf_r.paragraphs[0] if idx == 0 else tf_r.add_paragraph()
        p_h.text = f"✔  {head}"
        p_h.font.size = Pt(18)
        p_h.font.bold = True
        p_h.font.color.rgb = ACCENT_GREEN
        if idx > 0:
            p_h.space_before = Pt(12)
            
        p_d = tf_r.add_paragraph()
        p_d.text = f"      {desc}"
        p_d.font.size = Pt(14)
        p_d.font.color.rgb = TEXT_WHITE

    os.makedirs("presentation", exist_ok=True)
    out_pptx = os.path.join("presentation", "presentation.pptx")
    prs.save(out_pptx)
    print(f"Successfully generated PowerPoint presentation at '{out_pptx}'.")

if __name__ == "__main__":
    create_presentation()
