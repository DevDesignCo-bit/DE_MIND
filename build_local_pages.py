from html import escape
from pathlib import Path


ROOT = Path(__file__).parent
NAV = """
      <footer>
        <nav class="footer-links" aria-label="Hilfe und rechtliche Hinweise">
          <a href="kontakt.html">Kontakt</a>
          <a href="agb.html">AGB</a>
          <a href="impressum.html">Impressum</a>
          <a href="faq.html">FAQ</a>
          <a href="datenschutz.html">Datenschutzrichtlinie</a>
        </nav>
      </footer>"""

STYLE = """
    <style>
      :root { --ink: #f7f8f8; --muted: #d1d9dc; --bg-start: #10242c; --bg-end: #2e4c58; --accent: #55b7cb; }
      * { box-sizing: border-box; }
      html { min-width: 280px; background: var(--bg-start); }
      body { margin: 0; color: var(--ink); background: var(--bg-start); font-family: Futura, "Futura PT", "Century Gothic", "Trebuchet MS", sans-serif; }
      .page { width: min(100%, 414px); min-height: 100svh; margin: 0 auto; background: radial-gradient(circle at 87% 12%, rgb(74 109 121 / .54), transparent 45%), linear-gradient(110deg, var(--bg-start), var(--bg-end)); }
      header { display: flex; align-items: center; gap: 12px; padding: max(25px, env(safe-area-inset-top)) 16px 16px; }
      .back { display: grid; width: 24px; height: 24px; place-items: center; border-radius: 50%; color: #29434d; background: #fff; font-size: 25px; font-weight: 700; line-height: 1; text-decoration: none; }
      .page-title { margin: 0; color: #fff; font-size: clamp(20px, 5.8vw, 24px); font-weight: 700; line-height: 1.08; }
      .desktop-menu { display: none; }
      main { padding: 12px 16px 31px; }
      main > h1 { display: none; }
      h1 { margin: 0 0 25px; color: #fff; font-size: clamp(22px, 6vw, 27px); font-weight: 700; line-height: 1.08; }
      h2 { margin: 28px 0 10px; color: #fff; font-size: 15px; font-weight: 700; line-height: 1.25; }
      h3 { margin: 23px 0 8px; color: #fff; font-size: 14px; font-weight: 700; line-height: 1.3; }
      p, li { margin: 0 0 13px; color: var(--muted); font-size: 12px; line-height: 1.45; }
      .lead { font-size: 13px; color: #fff; }
      .faq-item { padding: 18px 0; border-top: 1px solid rgb(255 255 255 / .18); }
      .faq-item h2 { margin: 0 0 7px; font-size: 15px; }
      a { color: #bfeeff; }
      footer { padding: 29px 20px max(23px, env(safe-area-inset-bottom)); }
      .footer-links { display: grid; grid-template-columns: repeat(3, max-content); justify-content: center; gap: 17px clamp(26px, 8vw, 38px); }
      .footer-links a { color: #fff; font-size: 12px; text-decoration: underline; text-underline-offset: 3px; }
      .footer-links a:nth-child(4) { grid-column: 1 / 2; justify-self: center; }
      .footer-links a:nth-child(5) { grid-column: 2 / 4; justify-self: center; }
      a:hover, a:focus-visible { color: var(--accent); }
      @media (min-width: 415px) and (max-width: 767px) { .page { box-shadow: 0 0 28px rgb(0 0 0 / .24); } }
      .desktop-heading { display: none; }
      @media (min-width: 768px) {
        .page { width: 100%; min-height: 100svh; }
        header { display: block; width: min(100% - 80px, 1034px); margin: 0 auto; padding: 20px 0 0; }
        .back, .page-title { display: none; }
        .desktop-menu { display: block; width: 100%; }
        .desktop-menu img { display: block; width: 100%; height: auto; }
        .desktop-heading { display: flex; align-items: center; gap: 20px; width: min(100% - 80px, 1018px); margin: 80px auto 43px; }
        .desktop-heading .back { display: block; flex: 0 0 29px; width: 29px; height: 41px; background: none; }
        .desktop-heading .back img { display: block; width: 29px; height: 41px; }
        .desktop-heading h1 { margin: 0; color: #fff; font-size: 43px; font-weight: 500; line-height: 1; }
        main { width: min(100% - 80px, 1018px); min-height: 600px; margin: 0 auto; padding: 47px 94px 38px; border-radius: 15px 15px 0 0; color: #17232c; background: #f5f6f7; }
        main > h1 { display: none; }
        h2 { margin-top: 31px; color: #50b9d2; font-size: 18px; font-weight: 500; }
        h3 { color: #50b9d2; font-size: 17px; font-weight: 500; }
        p, li { max-width: none; color: #17232c; font-size: 15px; line-height: 1.38; }
        .lead { color: #17232c; font-size: 16px; }
        main a { color: #2baec8; }
        footer { width: min(100% - 80px, 1018px); margin: 0 auto; padding: 24px 20px 34px; border-radius: 0 0 15px 15px; background: #f5f6f7; }
        .footer-links a { color: #4d5960; }
      }
    </style>"""


def shell(title, body):
    return f"""<!doctype html>
<html lang="de">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="theme-color" content="#ffffff" />
    <title>Mind+ | {escape(title)}</title>{STYLE}
  </head>
  <body>
    <div class="page">
      <header>
        <a class="back" href="index.html" aria-label="Zurück zur Startseite">‹</a>
        <h1 class="page-title">{title}</h1>
        <a class="desktop-menu" href="index.html" aria-label="Mind+ Startseite"><img src="menu-desktop.png" alt="Mind+ Menü" /></a>
      </header>
      <div class="desktop-heading"><a class="back" href="index.html" aria-label="Zurück zur Startseite"><img src="back-small.png" alt="" /></a><h1>{title}</h1></div>
      <main>{body}</main>{NAV}
    </div>
  </body>
</html>
"""


def create_page(title, target_name, body):
    (ROOT / target_name).write_text(shell(title, body), encoding="utf-8")


create_page("Allgemeine Geschäftsbedingungen", "agb.html", """
  <h1>Allgemeine Geschäftsbedingungen</h1>
  <p class="lead">Diese Allgemeinen Geschäftsbedingungen gelten für die Bestellung und Nutzung des mobilen Dienstes Mind+ von Playwing Design SAS.</p>
  <h2>1. Geltungsbereich und Vertragspartner</h2>
  <p>Mind+ ist ein mobiler Dienst mit kognitiven Spielen und Übungen. Vertragspartner für den angebotenen Dienst ist Playwing Design SAS, 14 Bis Rue Daru, 75008 Paris, Frankreich. Diese Bedingungen gelten für alle Bestellungen über die Mind+ Bestellseite.</p>
  <p>Die Nutzung ist nur zulässig, wenn Sie Inhaber des verwendeten Mobilfunkanschlusses beziehungsweise der Prepaid-Karte sind oder mit Zustimmung des Anschlussinhabers handeln.</p>
  <h2>2. Leistungsbeschreibung</h2>
  <p>Mind+ stellt für einen Zeitraum von 30 Tagen Zugang zu den verfügbaren kognitiven Spielen und Übungen bereit. Die Inhalte dienen der Unterhaltung und dem spielerischen Training. Sie ersetzen keine medizinische, therapeutische oder fachliche Beratung.</p>
  <p>Der Umfang der verfügbaren Inhalte kann sich aus technischen, rechtlichen oder betrieblichen Gründen ändern. Eine bestimmte Anzahl von Spielen oder eine ununterbrochene Verfügbarkeit einzelner Inhalte wird nicht zugesagt.</p>
  <h2>3. Bestellung und Vertragsschluss</h2>
  <p>Sie bestellen den Dienst, indem Sie „1F“ an die Nummer 46645 senden und den angezeigten Bestellvorgang bestätigen. Vor der Bestätigung werden Preis und wesentliche Informationen zum Dienst angezeigt.</p>
  <p>Der Vertrag kommt zustande, sobald die Bestellung bestätigt wurde. Nach erfolgreicher Bestellung erhalten Sie Zugang zu den verfügbaren Mind+ Inhalten.</p>
  <h2>4. Preis und Abrechnung über die Mobilfunkrechnung</h2>
  <p>Der Preis für den Zugang beträgt einmalig 10,00 € einschließlich Mehrwertsteuer. Der Zahlungsbetrag wird Ihrem Mobilfunkanschluss belastet und über Ihre Mobilfunkrechnung abgerechnet. Bei Prepaid-Karten wird der Betrag vom vorhandenen Guthaben abgebucht.</p>
  <p>Auf Ihrer Mobilfunkrechnung kann der Betrag unter der Bezeichnung des jeweiligen Abrechnungs- oder Zahlungsdienstleisters erscheinen. Etwaige Einwendungen gegen Positionen auf Ihrer Mobilfunkrechnung sind innerhalb der mit Ihrem Mobilfunkanbieter vereinbarten Frist an diesen zu richten.</p>
  <p>Je nach Mobilfunktarif können für die Datenverbindung zusätzliche Kosten Ihres Mobilfunkanbieters entstehen. Diese Kosten sind nicht im Preis von Mind+ enthalten.</p>
  <h2>5. Einmaliger Kauf ohne Abonnement</h2>
  <p>Mind+ ist ein einmaliger Kauf. Es gibt kein Abonnement, keine automatische Verlängerung und keine wiederkehrenden Gebühren. Nach Ablauf des Zugangszeitraums erfolgt keine weitere Belastung Ihrer Mobilfunkrechnung, sofern Sie keine neue Bestellung auslösen.</p>
  <h2>6. Technische Voraussetzungen</h2>
  <p>Für die Nutzung benötigen Sie ein kompatibles Mobilgerät, eine aktive SIM-Karte und eine Internetverbindung. Die Erreichbarkeit der verwendeten Mobilfunknummer kann für den Bestell- und Abrechnungsvorgang erforderlich sein.</p>
  <p>Darstellung und Funktionsumfang können je nach Gerät, Browser, Betriebssystem, Netzabdeckung und persönlichen Einstellungen abweichen. Der Dienst ist nur in den Ländern verfügbar, für die die jeweilige Bestellseite angeboten wird.</p>
  <h2>7. Pflichten der Nutzer</h2>
  <p>Bitte prüfen Sie die verwendete Mobilfunknummer vor der Bestätigung sorgfältig. Der Anschlussinhaber ist dafür verantwortlich, dass Dritte den Dienst nicht ohne seine Zustimmung über seinen Anschluss bestellen.</p>
  <p>Bei Verlust, Diebstahl oder Missbrauch des Mobilgeräts oder der SIM-Karte wenden Sie sich unverzüglich an Ihren Mobilfunkanbieter, um den Anschluss oder die Karte sperren zu lassen. Eine missbräuchliche oder rechtswidrige Nutzung des Dienstes ist untersagt.</p>
  <h2>8. Verfügbarkeit und Änderungen</h2>
  <p>Wir bemühen uns um eine hohe Verfügbarkeit des Dienstes. Wartungsarbeiten, Störungen bei Telekommunikationsnetzen, höhere Gewalt oder notwendige Sicherheitsmaßnahmen können jedoch zu vorübergehenden Einschränkungen führen.</p>
  <p>Playwing kann den Dienst weiterentwickeln und Inhalte oder technische Funktionen anpassen, soweit dies für die Nutzer zumutbar ist und die vereinbarte Kernleistung nicht wesentlich beeinträchtigt wird.</p>
  <h2>9. Haftung</h2>
  <p>Für Schäden haften wir unbeschränkt bei Vorsatz, grober Fahrlässigkeit sowie bei Verletzung von Leben, Körper oder Gesundheit. Im Übrigen haften wir bei einfacher Fahrlässigkeit nur bei Verletzung wesentlicher Vertragspflichten und nur auf den vorhersehbaren, vertragstypischen Schaden. Gesetzliche Ansprüche bleiben unberührt.</p>
  <h2>10. Datenschutz</h2>
  <p>Informationen zur Verarbeitung personenbezogener Daten finden Sie in unserer <a href="datenschutz.html">Datenschutzrichtlinie</a>. Daten, die für Bestellung, Abrechnung, Support, Betrugsprävention und den technischen Betrieb erforderlich sind, werden nur im Rahmen der geltenden Datenschutzvorschriften verarbeitet.</p>
  <h2>11. Kontakt und Beschwerden</h2>
  <p>Bei Fragen zur Bestellung, zum Zugang oder zur Abrechnung erreichen Sie den Support unter <a href="mailto:support@mindplus.store">support@mindplus.store</a>. Bitte geben Sie, soweit vorhanden, die verwendete Mobilfunknummer und Transaktionsdaten an, damit wir Ihr Anliegen prüfen können.</p>
  <h2>12. Änderungen dieser Bedingungen</h2>
  <p>Diese Bedingungen können angepasst werden, wenn dies aufgrund geänderter Rechtslage, Sicherheitsanforderungen oder einer Weiterentwicklung des Dienstes erforderlich ist. Für eine bereits abgeschlossene einmalige Bestellung gilt die zum Zeitpunkt der Bestellung bereitgestellte Fassung.</p>
  <h2>13. Widerrufsrecht</h2>
  <p>Informationen zu Ihrem gesetzlichen Widerrufsrecht sowie ein Muster Widerrufsformular stehen als Dokument zum Herunterladen bereit.</p>
  <p class="lead"><a href="Widerrufsrecht-Mindplus.docx" download>Widerrufsrecht herunterladen</a></p>
""")

create_page("Datenschutzrichtlinie", "datenschutz.html", """
  <h1>Datenschutzrichtlinie</h1>
  <p class="lead">Der Schutz Ihrer personenbezogenen Daten ist Mind+ wichtig. Diese Datenschutzrichtlinie erläutert, welche Daten wir bei der Bestellung und Nutzung des Dienstes verarbeiten.</p>
  <h2>1. Verantwortlicher</h2>
  <p>Verantwortlicher für die Verarbeitung personenbezogener Daten im Zusammenhang mit Mind+ ist Playwing Design SAS, 14 Bis Rue Daru, 75008 Paris, Frankreich. Bei Fragen zum Datenschutz erreichen Sie uns unter <a href="mailto:support@mindplus.store">support@mindplus.store</a>.</p>
  <h2>2. Datenquellen und Datenkategorien</h2>
  <p>Wir verarbeiten Daten, die bei der Bestellung, Nutzung oder Kontaktaufnahme anfallen. Dazu können insbesondere die verwendete Mobilfunknummer, Transaktions- und Abrechnungsdaten, die von Ihnen übermittelten Kontaktdaten, Geräte- und Browserinformationen, IP-Adresse sowie technische Protokolldaten gehören.</p>
  <h2>3. Zwecke der Verarbeitung</h2>
  <p>Wir verwenden diese Daten, um den Dienst bereitzustellen, Bestellungen zu bestätigen, die Abrechnung über den Mobilfunkanschluss zu ermöglichen, Supportanfragen zu bearbeiten, Missbrauch zu verhindern sowie die Sicherheit und Funktionsfähigkeit unserer Systeme zu gewährleisten.</p>
  <h2>4. Rechtsgrundlagen</h2>
  <p>Die Verarbeitung zur Durchführung Ihrer Bestellung und Bereitstellung des Dienstes erfolgt auf Grundlage von Art. 6 Abs. 1 Buchstabe b DSGVO. Soweit eine gesetzliche Aufbewahrungs- oder Auskunftspflicht besteht, verarbeiten wir Daten auf Grundlage von Art. 6 Abs. 1 Buchstabe c DSGVO. Für die technische Sicherheit, Fehleranalyse und Missbrauchsprävention stützen wir uns auf unser berechtigtes Interesse nach Art. 6 Abs. 1 Buchstabe f DSGVO.</p>
  <h2>5. Empfänger und Dienstleister</h2>
  <p>Eine Weitergabe kann an Mobilfunkanbieter, Abrechnungsdienstleister und technische Dienstleister erfolgen, wenn dies für Bestellung, Zahlung über die Mobilfunkrechnung, Bereitstellung des Dienstes oder die Erfüllung gesetzlicher Pflichten erforderlich ist. Dienstleister verarbeiten Daten nur im erforderlichen Umfang und nach unseren Vorgaben.</p>
  <h2>6. Speicherdauer</h2>
  <p>Personenbezogene Daten werden nur so lange gespeichert, wie dies für die genannten Zwecke erforderlich ist oder gesetzliche Aufbewahrungspflichten bestehen. Technische Protokolldaten werden grundsätzlich nach Wegfall des Sicherheits- und Betriebszwecks gelöscht oder anonymisiert.</p>
  <h2>7. Ihre Rechte</h2>
  <p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit nach Maßgabe der DSGVO. Sie können einer Verarbeitung, die auf berechtigten Interessen beruht, aus Gründen Ihrer besonderen Situation widersprechen. Eine erteilte Einwilligung können Sie jederzeit mit Wirkung für die Zukunft widerrufen.</p>
  <p>Zur Ausübung Ihrer Rechte schreiben Sie an <a href="mailto:support@mindplus.store">support@mindplus.store</a>. Sie haben außerdem das Recht, sich bei einer Datenschutzaufsichtsbehörde zu beschweren.</p>
  <h2>8. Cookies und Serverdaten</h2>
  <p>Wir können technisch notwendige Cookies und vergleichbare Technologien einsetzen, damit die Bestellseite und der Dienst funktionieren. Beim Aufruf der Website werden außerdem technische Serverdaten wie Browsertyp, Betriebssystem, Zeitpunkt des Zugriffs, aufgerufene Seite und IP-Adresse verarbeitet. Diese Verarbeitung dient dem sicheren technischen Betrieb.</p>
  <h2>9. Kontaktaufnahme</h2>
  <p>Wenn Sie uns per E-Mail kontaktieren, verarbeiten wir die von Ihnen übermittelten Daten zur Bearbeitung Ihrer Anfrage. Die Daten werden gelöscht, sobald die Anfrage abschließend bearbeitet ist, sofern keine gesetzliche Aufbewahrungspflicht entgegensteht.</p>
""")

create_page("Widerrufsrecht", "widerrufsrecht.html", """
  <h1>Widerrufsrecht</h1>
  <p class="lead">Die Widerrufsbelehrung und das Muster Widerrufsformular stehen als herunterladbares Dokument zur Verfügung.</p>
  <p><a href="Widerrufsrecht-Mindplus.docx" download>Widerrufsrecht herunterladen</a></p>
""")

(ROOT / "kontakt.html").write_text(shell("Kontakt", """
  <h1>Kontakt</h1>
  <p class="lead">Bei Fragen zum Mindplus-Service hilft Ihnen unser Support gerne weiter.</p>
  <h2>E-Mail</h2>
  <p><a href="mailto:support@mindplus.store">support@mindplus.store</a></p>
  <h2>Service</h2>
  <p>Bitte geben Sie bei Ihrer Anfrage die verwendete Mobilfunknummer und, soweit vorhanden, die Transaktionsdaten an.</p>
"""), encoding="utf-8")

(ROOT / "impressum.html").write_text(shell("Impressum", """
  <h1>Impressum</h1>
  <h2>Diensteanbieter</h2>
  <p>Playwing Design SAS<br />14 Bis Rue Daru<br />75008 Paris<br />Frankreich</p>
  <h2>Kontakt</h2>
  <p>E-Mail: <a href="mailto:support@mindplus.store">support@mindplus.store</a></p>
  <h2>Umsatzsteuer-ID</h2>
  <p>FR92 834919896</p>
"""), encoding="utf-8")

(ROOT / "faq.html").write_text(shell("Häufige Fragen", """
  <h1>Häufige Fragen</h1>
  <section class="faq-item"><h2>Wie bestelle ich den Service?</h2><p>Senden Sie „1F“ an die Nummer 46645 und folgen Sie den Anweisungen auf Ihrem Mobiltelefon.</p></section>
  <section class="faq-item"><h2>Wie viel kostet der Service?</h2><p>Der Zugang kostet einmalig 10,00 € inklusive Mehrwertsteuer. Zusätzliche Kosten für die Nutzung des mobilen Internets sind nicht enthalten.</p></section>
  <section class="faq-item"><h2>Wie wird die Zahlung abgerechnet?</h2><p>Der Zahlungsbetrag wird über Ihre Mobilfunkrechnung abgerechnet.</p></section>
  <section class="faq-item"><h2>Handelt es sich um ein Abonnement?</h2><p>Nein. Es handelt sich um einen einmaligen Kauf ohne Abonnement.</p></section>
  <section class="faq-item"><h2>Wie erreiche ich den Support?</h2><p>Schreiben Sie an <a href="mailto:support@mindplus.store">support@mindplus.store</a>.</p></section>
"""), encoding="utf-8")
