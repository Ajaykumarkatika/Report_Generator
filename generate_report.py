import os
import csv
from fpdf import FPDF

# Ensure output folder exists
os.makedirs("output", exist_ok=True)




# Read data
with open("data/sample_data.csv", "r") as f:
    reader = csv.reader(f)
    headers = next(reader)
    rows = list(reader)

# Simple analysis (e.g., row count)
num_rows = len(rows)
num_cols = len(headers)

# Create PDF report
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

pdf.cell(200, 10, txt="Automated Data Report", ln=True, align='C')
pdf.ln(10)

pdf.cell(200, 10, txt=f"Total Rows: {num_rows}", ln=True)
pdf.cell(200, 10, txt=f"Total Columns: {num_cols}", ln=True)
pdf.ln(10)

pdf.set_font("Arial", size=10)
pdf.cell(200, 10, txt="Sample Data:", ln=True)
for row in rows[:5]:
    pdf.cell(200, 10, txt=str(row), ln=True)

# Save report
pdf.output("output/report.pdf")
print("PDF generated successfully!")
