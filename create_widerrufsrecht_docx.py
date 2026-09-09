from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).parent
OUTPUT = ROOT / "Widerrufsrecht-Mindplus.docx"


def set_run_font(run, size=10.5, bold=False):
    run.font.name = "Arial"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)


def add_paragraph(doc, text="", size=10.5, bold=False, space_after=7):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(space_after)
    paragraph.paragraph_format.line_spacing = 1.12
    run = paragraph.add_run(text)
    set_run_font(run, size=size, bold=bold)
    return paragraph


def add_heading(doc, text):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(14)
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.keep_with_next = True
    run = paragraph.add_run(text)
    set_run_font(run, size=12, bold=True)
    return paragraph


document = Document()
section = document.sections[0]
section.top_margin = Cm(2.3)
section.bottom_margin = Cm(2.3)
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.5)

title = document.add_paragraph()
title.style = document.styles["Title"]
title.alignment = WD_ALIGN_PARAGRAPH.LEFT
title.paragraph_format.space_after = Pt(16)
title_run = title.add_run("Widerrufsrecht Mind+")
set_run_font(title_run, size=20, bold=True)

add_paragraph(
    document,
    "Informationen zum gesetzlichen Widerrufsrecht bei der einmaligen Bestellung des digitalen Mind+ Zugangs.",
    size=11,
    space_after=14,
)

add_heading(document, "Widerrufsrecht")
add_paragraph(
    document,
    "Sie haben das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen. Die Widerrufsfrist beträgt vierzehn Tage ab dem Tag des Vertragsabschlusses."
)
add_paragraph(
    document,
    "Um Ihr Widerrufsrecht auszuüben, müssen Sie uns, NEXT MOVE DIGITAL LTD, 2 Cresswell Gardens, F-3, SW5 0BJ, London, Vereinigtes Königreich, E-Mail: support@mindplus.store, mittels einer eindeutigen Erklärung über Ihren Entschluss, diesen Vertrag zu widerrufen, informieren. Sie können dafür das untenstehende Muster Widerrufsformular verwenden; dies ist jedoch nicht vorgeschrieben."
)
add_paragraph(
    document,
    "Zur Wahrung der Widerrufsfrist reicht es aus, dass Sie die Mitteilung über die Ausübung des Widerrufsrechts vor Ablauf der Widerrufsfrist absenden."
)

add_heading(document, "Folgen des Widerrufs")
add_paragraph(
    document,
    "Wenn Sie diesen Vertrag widerrufen, erstatten wir Ihnen alle Zahlungen, die wir von Ihnen erhalten haben, unverzüglich und spätestens binnen vierzehn Tagen ab dem Tag, an dem die Mitteilung über Ihren Widerruf bei uns eingegangen ist. Für diese Rückzahlung verwenden wir dasselbe Zahlungsmittel, das Sie bei der ursprünglichen Transaktion eingesetzt haben, es sei denn, mit Ihnen wurde ausdrücklich etwas anderes vereinbart. Ihnen entstehen wegen dieser Rückzahlung keine Entgelte."
)

add_heading(document, "Hinweis zu digitalen Inhalten")
add_paragraph(
    document,
    "Mind+ stellt digitale Inhalte bereit. Wenn Sie ausdrücklich verlangen, dass die Bereitstellung vor Ablauf der Widerrufsfrist beginnt, und Sie gleichzeitig bestätigen, dass Sie dadurch Ihr Widerrufsrecht verlieren können, kann das Widerrufsrecht nach den gesetzlichen Bestimmungen mit Beginn der Vertragsausführung erlöschen."
)

add_heading(document, "Muster Widerrufsformular")
add_paragraph(document, "An NEXT MOVE DIGITAL LTD", bold=True, space_after=2)
add_paragraph(document, "2 Cresswell Gardens, F-3", space_after=2)
add_paragraph(document, "SW5 0BJ, London, Vereinigtes Königreich", space_after=2)
add_paragraph(document, "E-Mail: support@mindplus.store", space_after=12)
add_paragraph(
    document,
    "Hiermit widerrufe ich den von mir abgeschlossenen Vertrag über die Bereitstellung des Mind+ Zugangs.",
    space_after=14,
)
add_paragraph(document, "Bestellt am: __________________________________________________________", space_after=12)
add_paragraph(document, "Name des Verbrauchers: _______________________________________________", space_after=12)
add_paragraph(document, "Anschrift des Verbrauchers: __________________________________________", space_after=12)
add_paragraph(document, "___________________________________________________________________", space_after=20)
add_paragraph(document, "Unterschrift des Verbrauchers bei Mitteilung auf Papier: __________________", space_after=20)
add_paragraph(document, "Ort, Datum: ________________________________________________________", space_after=0)

document.core_properties.title = "Widerrufsrecht Mind+"
document.core_properties.author = "NEXT MOVE DIGITAL LTD"
document.core_properties.subject = "Widerrufsrecht und Muster Widerrufsformular"
document.save(OUTPUT)
print(OUTPUT)
