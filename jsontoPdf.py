import json
from fpdf import FPDF
import os

# Configuration
JSON_FILE = "report.json" 
OUTPUT_PDF = "Financial_Reports_Full.pdf"

class FinancialPDF(FPDF):
    def header(self):
        self.set_font("helvetica", "B", 16)
        # Using new_x and new_y is the modern fpdf2 way to handle line breaks
        self.cell(0, 10, "Corporate Quarterly Earnings Portfolio", center=True, new_x="LMARGIN", new_y="NEXT")
        self.line(10, 22, 200, 22) 
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def add_table(self, title, rows):
        self.set_font("helvetica", "B", 12)
        self.set_text_color(0, 51, 102) 
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0) 
        
        # Table Header Styling
        self.set_fill_color(220, 230, 241)
        self.set_font("helvetica", "B", 10)
        
        # self.epw is back! It works in fpdf2
        col_width = self.epw / len(rows[0])
        
        for i, row in enumerate(rows):
            if i > 0: self.set_font("helvetica", "", 10) 
            for item in row:
                # fill=(i==0) colors the header row
                self.cell(col_width, 10, str(item), border=1, fill=(i==0))
            self.ln()
        self.ln(5)

def generate_from_json():
    if not os.path.exists(JSON_FILE):
        print(f"Error: {JSON_FILE} not found!")
        return

    with open(JSON_FILE, "r") as f:
        data_list = json.load(f)

    # Orientation 'P' (Portrait), Unit 'mm', Format 'A4'
    pdf = FinancialPDF(orientation='P', unit='mm', format='A4')
    
    if isinstance(data_list, dict):
        data_list = [data_list]

    for report in data_list:
        pdf.add_page()
        
        # Company Summary Banner
        pdf.set_font("helvetica", "B", 14)
        pdf.set_fill_color(240, 240, 240)
        company_name = report.get('company', 'N/A')
        period = report.get('period', 'N/A')
        
        # Create a header bar for each company
        pdf.cell(0, 12, f" {company_name} | {period}", border=1, fill=True, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)

        # 1. Financial Highlights Table
        if "financial_highlights" in report:
            table_data = [["Metric", "Value", "Growth"]]
            for item in report["financial_highlights"]:
                table_data.append([item["metric"], item["value"], item["growth"]])
            pdf.add_table("Key Financial Metrics", table_data)

        # 2. Segment Performance Table
        if "segment_performance" in report:
            segment_data = [["Business Segment", "Revenue Contribution"]]
            for key, val in report["segment_performance"].items():
                segment_data.append([key, val])
            pdf.add_table("Segment Performance", segment_data)

    pdf.output(OUTPUT_PDF)
    print(f"✨ Success! {OUTPUT_PDF} created with {len(data_list)} reports.")

if __name__ == "__main__":
    generate_from_json()