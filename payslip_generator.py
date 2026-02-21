import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors

class PayslipGenerator:
    def __init__(self, output_dir='payslips'):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def generate_payslip(self, emp_data, payroll_data):
        emp_id, emp_name, email, phone, designation, department, base_salary, hire_date, _ = emp_data
        payroll_id, emp_id, month, bs, wd, lt, se, ded, ns, gen_date = payroll_data
        
        filename = f"{self.output_dir}/Payslip_{emp_id}_{month}.pdf"
        doc = SimpleDocTemplate(filename, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=20,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=30,
            alignment=1
        )
        elements.append(Paragraph("PAYSLIP", title_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Employee Info
        emp_info = [
            ['Employee Name:', emp_name],
            ['Employee ID:', str(emp_id)],
            ['Designation:', designation],
            ['Department:', department],
            ['Email:', email],
            ['Phone:', phone],
        ]
        emp_table = Table(emp_info, colWidths=[2*inch, 4*inch])
        emp_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E8E8E8')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(emp_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Payroll Details
        payroll_info = [
            ['Month:', month],
            ['Base Salary:', f'${bs:.2f}'],
            ['Working Days:', str(wd)],
            ['Leaves Taken:', str(lt)],
            ['Salary Earned:', f'${se:.2f}'],
            ['Deductions:', f'${ded:.2f}'],
            ['Net Salary:', f'${ns:.2f}'],
        ]
        payroll_table = Table(payroll_info, colWidths=[2*inch, 4*inch])
        payroll_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E8E8E8')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#FFE6E6')),
        ]))
        elements.append(payroll_table)
        elements.append(Spacer(1, 0.3*inch))
        
        footer_text = f"Generated on: {gen_date}"
        elements.append(Paragraph(footer_text, styles['Normal']))
        
        doc.build(elements)
        return filename