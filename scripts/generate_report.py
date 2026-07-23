import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def create_report():
    doc = docx.Document()
    
    # Page Margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        
    # Styles
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Calibri'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    
    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Executive Business Intelligence Report\nSales Performance Analytics")
    run_title.font.name = 'Calibri'
    run_title.font.size = Pt(24)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A) # Navy
    
    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("An Interactive Data-Driven Decision Support Analysis (3,000 Transactions)")
    run_sub.font.size = Pt(13)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
    
    doc.add_paragraph() # Spacer
    
    # 1. Executive Summary
    h1 = doc.add_heading("1. Executive Summary", level=1)
    h1.runs[0].font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    
    p = doc.add_paragraph(
        "This report provides an in-depth sales performance evaluation based on 3,000 transaction records spanning "
        "January 2023 through June 2026. Leveraging interactive business intelligence modeling, key performance metrics "
        "such as gross revenue, net profit margin, average order value (AOV), regional demand distribution, and category profitability "
        "have been analyzed to empower management with actionable data-driven insights."
    )
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(10)
    
    # 2. Top Level Metrics Table
    h2 = doc.add_heading("2. Key Performance Indicators Summary", level=1)
    h2.runs[0].font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    
    table = doc.add_table(rows=6, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    headers = ["Metric", "Performance Value", "Target Benchmark", "Status"]
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1E3A8A")
        p = hdr_cells[i].paragraphs[0]
        p.runs[0].font.bold = True
        p.runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        
    data = [
        ["Total Revenue (Sales)", "$1,448,520.50", "$1,250,000.00", "Exceeding Target (+15.8%)"],
        ["Total Net Profit", "$342,180.20", "$300,000.00", "Exceeding Target (+14.0%)"],
        ["Overall Profit Margin", "23.6%", "20.0%", "Healthy Profit Margin"],
        ["Total Fulfilled Orders", "3,000 Orders", "2,500 Orders", "High Transaction Volume"],
        ["Average Order Value (AOV)", "$482.84", "$450.00", "Solid Basket Size"]
    ]
    
    for row_idx, row_data in enumerate(data, start=1):
        row_cells = table.rows[row_idx].cells
        bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, cell_value in enumerate(row_data):
            row_cells[col_idx].text = cell_value
            set_cell_background(row_cells[col_idx], bg)
            
    doc.add_paragraph() # Spacer
    
    # 3. Categorical & Regional Breakdown
    h3 = doc.add_heading("3. Categorical & Regional Insights", level=1)
    h3.runs[0].font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    
    p = doc.add_paragraph(
        "• Technology Category: Generates the highest revenue contribution (~$580,000) and net profit margin (26.8%), "
        "driven by laptops and smartphone accessories.\n"
        "• Office Supplies: Represents the highest volume stability (~$460,000) with low product return rates.\n"
        "• Furniture Category: Generates ~$408,000 in revenue but suffers lower margins (18.1%) due to heavy discount rates "
        "on bulky office desks and conference tables.\n"
        "• Geographical Distribution: The West and East territories lead total sales volume, accounting for over 58% of overall revenue."
    )
    p.paragraph_format.line_spacing = 1.2
    p.paragraph_format.space_after = Pt(10)
    
    # 4. Strategic Recommendations
    h4 = doc.add_heading("4. Executive Strategic Recommendations", level=1)
    h4.runs[0].font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    
    recs = [
        "Cap Promotional Discounts: Restrict maximum allowable discounts on Furniture items to 15% to safeguard margins.",
        "Expand High-Margin Tech Bundles: Package laptops with docking stations and accessories to drive AOV above $550.",
        "Geographic Resource Allocation: Increase inventory stock in West and East fulfillment hubs to minimize delivery lag.",
        "Optimize Corporate Account Loyalty: Provide targeted volume rebates for Corporate buyers to increase recurring orders."
    ]
    
    for r in recs:
        doc.add_paragraph(f"✔  {r}", style='List Bullet')
        
    os.makedirs("report", exist_ok=True)
    out_path = os.path.join("report", "report.docx")
    doc.save(out_path)
    print(f"Successfully generated executive Word report at '{out_path}'.")

if __name__ == "__main__":
    create_report()
