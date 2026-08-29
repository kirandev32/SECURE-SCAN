from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def create_report(target, ports, findings):

    filename = "vulnerability_report.pdf"

    pdf = canvas.Canvas(filename, pagesize=A4)

    y = 800

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "Vulnerability Scan Report")

    y -= 40

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, y, f"Target: {target}")

    y -= 40

    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(50, y, "Open Ports")

    y -= 25

    pdf.setFont("Helvetica", 10)

    for item in ports:
        text = f"Port {item['port']} - {item['service']}"
        pdf.drawString(60, y, text)
        y -= 20

    y -= 20

    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(50, y, "Security Findings")

    y -= 25

    pdf.setFont("Helvetica", 10)

    for finding in findings:

        pdf.drawString(
            60,
            y,
            f"{finding['severity']}: {finding['issue']}"
        )

        y -= 20

        if y < 50:
            pdf.showPage()
            y = 800

    pdf.save()

    return filename