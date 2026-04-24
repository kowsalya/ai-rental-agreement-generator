from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

def create_pdf(text, data, filename="agreement.pdf"):

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        name="Title",
        parent=styles["Heading1"],
        alignment=TA_CENTER,
        fontSize=18,
        spaceAfter=25
    )

    heading_style = ParagraphStyle(
        name="Heading",
        parent=styles["Heading2"],
        fontSize=12,
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        name="Normal",
        parent=styles["Normal"],
        fontSize=10,
        spaceAfter=8
    )

    content = []
    lines = text.split("\n")

    for line in lines:
        line = line.strip()

        if not line:
            content.append(Spacer(1, 10))
            continue

        if any(x in line.lower() for x in ["witness", "signature", "end of document"]):
            break

        if "RENTAL AGREEMENT" in line.upper():
            content.append(Paragraph(f"<b>{line}</b>", title_style))

        elif line[:2].isdigit():
            content.append(Paragraph(f"<b>{line}</b>", heading_style))

        else:
            content.append(Paragraph(line, normal_style))

    content.append(Spacer(1, 50))

    signature_table = Table([
        [
            Paragraph(f"_________________________<br/>{data['landlord']}<br/>(Landlord)", normal_style),
            Paragraph(f"_________________________<br/>{data['tenant']}<br/>(Tenant)", normal_style),
        ],
        [
            Paragraph("_________________________<br/>Witness 1<br/>Name:<br/>Address:", normal_style),
            Paragraph("_________________________<br/>Witness 2<br/>Name:<br/>Address:", normal_style),
        ]
    ], colWidths=[260, 260])

    signature_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 20),
    ]))

    content.append(signature_table)

    doc.build(content)

    return filename