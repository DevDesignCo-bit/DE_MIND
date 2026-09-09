from html import escape
from pathlib import Path

from build_local_pages import ROOT, shell


SOURCE = Path(r"C:\Users\playw\.codex\attachments\6c01c493-bf91-47ef-a86b-f61732ce2057\pasted-text.txt")
text = SOURCE.read_text(encoding="utf-8")

# Only company, service and contact references are adapted; the approved wording
# and the original sequence of sections are kept.
text = text.replace("InternetQ GmbH", "Playwing")
text = text.replace("InternetQ", "Playwing")
text = text.replace("Gutenbergring 67 B\n22848 Norderstedt\nDeutschland\nGeschäftsführer:\nMarco Priewe (Vorsitzender), Christoph Küppers\nTel.: (040) 413300-180\nhelp@kanzaroo.com", "2 Cresswell Gardens, F-3\nSW5 0BJ London\nVereinigtes Königreich\nsupport@mindplus.store")
text = text.replace("help@kanzaroo.com", "support@mindplus.store")
text = text.replace("kanzaroo-Plattform", "Mind+ Plattform")
text = text.replace("kanzaroo", "Mind+")
text = text.replace("Kanzaroo", "Mind+")

# The supplied data-protection officer belongs to the original company and is
# removed rather than replaced with an invented contact.
start = text.find("Datenschutzbeauftragte(r)")
end = text.find("1. Datenquellen und Kategorien der Daten")
if start != -1 and end != -1:
    text = text[:start] + text[end:]

headings = {
    "Verantwortliche Stelle",
    "1. Datenquellen und Kategorien der Daten",
    "2. Zwecke der Verarbeitung",
    "3. Rechtsgrundlagen",
    "4. Datenübermittlung / Weitergabe an Dritte",
    "5. Dauer der Speicherung",
    "6. Ihre Rechte als Betroffene(r)",
    "7. Cookies",
    "8. Serverdaten",
    "9. Angaben im Rahmen der Nutzung unserer Dienste",
    "10. Kontaktmöglichkeit",
    "11. Einsatz von Google-Analytics mit Anonymisierungsfunktion",
}
subheadings = {
    "a) Widerrufsrecht, Widerspruchsrecht",
    "b) Auskunftsrecht",
    "c) Recht auf Berichtigung",
    "d) Recht auf Löschung",
    "e) Recht auf Einschränkung der Verarbeitung",
    "f) Recht auf Datenübertragbarkeit",
    "g) Recht auf Beschwerde bei einer Aufsichtsbehörde",
}

body = ['<h1>Datenschutzrichtlinie</h1>']
for line in (item.strip() for item in text.splitlines()):
    if not line:
        continue
    if line in headings:
        body.append(f"<h2>{escape(line)}</h2>")
    elif line in subheadings:
        body.append(f"<h3>{escape(line)}</h3>")
    elif line.startswith("•"):
        body.append(f"<p>{escape(line[1:].strip())}</p>")
    else:
        body.append(f"<p>{escape(line)}</p>")

(ROOT / "datenschutz.html").write_text(
    shell("Datenschutzrichtlinie", "\n  ".join(body)), encoding="utf-8"
)
