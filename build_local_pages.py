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
  <h2>1. Vertragsbeziehungen und Haftung</h2>
  <p>Mind+ ist ein mobiler Dienst mit kognitiven Spielen und Übungen. Playwing bietet Mind+ als Anbieter des Dienstes an. Durch die Nutzung von Mind+ kommt ein Vertragsverhältnis über den Mind+ Zugang zwischen Ihnen und Playwing zustande.</p>
  <p>Playwing behält sich vor, den Dienst weiterzuentwickeln, technische Funktionen anzupassen oder einzelne Inhalte zu ändern, soweit dies für die Nutzer zumutbar ist. Eine ununterbrochene und fehlerfreie Verfügbarkeit kann insbesondere bei Wartungsarbeiten, Netzstörungen oder höherer Gewalt nicht gewährleistet werden. Gesetzliche unabdingbare Haftungsansprüche bleiben unberührt.</p>
  <p>Der Zahlungsbetrag wird über Ihren Mobilfunkanbieter oder einen im Bestellvorgang eingesetzten Zahlungsdienstleister abgerechnet. Diese Unternehmen ermöglichen die technische Abwicklung der Zahlung und werden dadurch nicht Vertragspartner für den Mind+ Zugang. Für Ihren Mobilfunkvertrag gelten ergänzend die Bedingungen Ihres Mobilfunkanbieters.</p>
  <p>Playwing haftet nicht für eine missbräuchliche Nutzung Ihres Mobiltelefons oder Ihrer SIM-Karte durch Dritte, sofern Playwing den Missbrauch nicht zu vertreten hat.</p>
  <h2>2. Zahlbetrag und Kosten</h2>
  <p>Der zu zahlende Betrag für den Mind+ Zugang beträgt einmalig 10,00 € einschließlich Mehrwertsteuer. Es handelt sich um einen einmaligen Kauf ohne Abonnement, automatische Verlängerung oder wiederkehrende Gebühren.</p>
  <p>Wenn im Rahmen der Bestellung das Senden einer SMS erforderlich ist, können hierfür zusätzliche Gebühren Ihres Mobilfunkanbieters anfallen. Bei der Nutzung über das mobile Internet können außerdem Kosten für die Datenverbindung entstehen. Diese Kosten sind nicht im Preis von Mind+ enthalten.</p>
  <h2>3. Sperrung</h2>
  <p>Soweit Tatsachen bekannt werden, die auf eine missbräuchliche, rechtswidrige oder sicherheitsgefährdende Nutzung von Mind+ schließen lassen, behält sich Playwing das Recht vor, betroffene Nutzer für die weitere Nutzung des Dienstes unverzüglich zu sperren und, soweit erforderlich, den zuständigen Mobilfunkanbieter oder andere betroffene Dritte zu informieren.</p>
  <p>Playwing gibt personenbezogene Daten ohne Ihre Zustimmung nicht weiter, es sei denn, es besteht eine gesetzliche, behördliche oder gerichtliche Pflicht hierzu oder die Weitergabe ist zur Vertragsdurchführung erforderlich.</p>
  <h2>4. Allgemeine Hinweise für die Nutzung</h2>
  <p>Durch die Verwendung unterschiedlicher mobiler Internet-Browser sowie aufgrund individueller Geräte- und Softwareeinstellungen kann es bei der Darstellung der Inhalte zu Abweichungen kommen.</p>
  <p>Mind+ ist nur in den Ländern verfügbar, für die die jeweilige Bestellseite angeboten wird. Eine Nutzung aus anderen Ländern ist nicht vorgesehen. Playwing übernimmt keine Haftung dafür, dass die Nutzung von Mind+ in jedem Land geeignet, möglich oder rechtlich zulässig ist.</p>
  <p>Sie bleiben dafür verantwortlich, dass die Abrechnung über Ihren Mobilfunkanschluss bei Fälligkeit möglich ist. Die Nutzung kann durch individuelle Verfügungsrahmen, Sperren oder Tarifbeschränkungen Ihres Mobilfunkanbieters eingeschränkt oder ausgeschlossen sein. Sollte eine bestätigte Zahlung nicht erfolgreich abgerechnet werden können, bleiben Sie zur Zahlung des erworbenen Mind+ Zugangs verpflichtet.</p>
  <h2>5. Besondere Hinweise für die Nutzung</h2>
  <p>Für die Nutzung von Mind+ und die Bestellung per SMS muss Ihr Mobiltelefon beziehungsweise Ihre SIM-Karte erreichbar sein. Der Bestellvorgang startet durch das Senden von „1F“ an die Nummer 46645 und die anschließende Bestätigung nach den angezeigten Anweisungen.</p>
  <p>Mit Durchführung des Bestellvorgangs erklären Sie sich damit einverstanden, dass der bestätigte Zahlungsbetrag über Ihren Mobilfunkanbieter eingezogen wird. Der Mobilfunkanbieter stellt Ihnen den Betrag zusammen mit den sonstigen Beträgen aus der Nutzung Ihres Mobiltelefons oder Ihrer SIM-Karte in Rechnung. Der Betrag kann auf der Mobilfunkrechnung unter der Bezeichnung eines Zahlungs- oder Abrechnungsdienstleisters erscheinen. Einwendungen gegen Rechnungspositionen müssen innerhalb der mit Ihrem Mobilfunkanbieter vereinbarten Frist erfolgen. Anliegen zum Mind+ Zugang sind direkt mit Playwing zu klären.</p>
  <p>Bitte geben Sie die verwendete Mobilfunknummer sorgfältig ein und überprüfen Sie vor der Bestätigung deren Korrektheit. Als Anschlussinhaber sind Sie dafür verantwortlich, dass keine andere Person Mind+ über Ihr Mobiltelefon oder Ihre SIM-Karte ohne Ihr Einverständnis nutzt. Stellen Sie den Verlust oder die missbräuchliche Verwendung Ihres Mobiltelefons oder Ihrer SIM-Karte fest, veranlassen Sie zu Ihrer Sicherheit unverzüglich eine Sperrung bei Ihrem Mobilfunkanbieter.</p>
  <p>Sie dürfen Mind+ nur nutzen, wenn Sie Inhaber des entsprechenden Mobilfunkvertrags oder unbeschränkt geschäftsfähiger Inhaber der jeweiligen Prepaid-Karte sind oder mit Zustimmung einer solchen Person handeln. Jede missbräuchliche Nutzung ist untersagt und kann strafbar sein.</p>
  <h2>6. Datenschutz</h2>
  <p>Der Schutz Ihrer personenbezogenen Daten ist Playwing wichtig. Playwing behandelt die im Rahmen von Mind+ anvertrauten Daten entsprechend den geltenden Datenschutzbestimmungen vertraulich.</p>
  <p>Weitere Informationen über die Verarbeitung Ihrer personenbezogenen Daten finden Sie in der <a href="datenschutz.html">Datenschutzrichtlinie</a>.</p>
  <h2>7. Sonstiges</h2>
  <p>Mind+ und diese Allgemeinen Geschäftsbedingungen unterliegen einer ständigen Weiterentwicklung und können daher künftig angepasst oder ergänzt werden. Für eine bereits abgeschlossene Bestellung gilt die zum Zeitpunkt der Bestellung bereitgestellte Fassung dieser Bedingungen.</p>
  <h2>8. Widerrufsrecht für Deutschland</h2>
  <p>Soweit es sich nicht um Verträge zur Nutzung einer einzelnen von Ihnen hergestellten Telefon-, Internet- oder Telefaxverbindung handelt, steht Ihnen ein Widerrufsrecht nach folgenden Maßgaben zu.</p>
  <h3>Widerrufsrecht</h3>
  <p>Sie haben das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen. Die Widerrufsfrist beträgt vierzehn Tage ab dem Tag des Vertragsabschlusses. Um Ihr Widerrufsrecht auszuüben, müssen Sie uns, Playwing, 2 Cresswell Gardens, F-3, SW5 0BJ, London, Vereinigtes Königreich, E-Mail: <a href="mailto:support@mindplus.store">support@mindplus.store</a>, mittels einer eindeutigen Erklärung, zum Beispiel mit einem per Post versandten Brief oder einer E-Mail, über Ihren Entschluss informieren, diesen Vertrag zu widerrufen. Sie können dafür das untenstehende Muster Widerrufsformular verwenden; dies ist jedoch nicht vorgeschrieben. Zur Wahrung der Widerrufsfrist reicht es aus, dass Sie die Mitteilung über die Ausübung des Widerrufsrechts vor Ablauf der Widerrufsfrist absenden.</p>
  <h3>Folgen des Widerrufs</h3>
  <p>Wenn Sie diesen Vertrag widerrufen, erstatten wir Ihnen alle Zahlungen, die wir von Ihnen erhalten haben, einschließlich der Lieferkosten, soweit solche angefallen sind, unverzüglich und spätestens binnen vierzehn Tagen ab dem Tag, an dem die Mitteilung über Ihren Widerruf bei uns eingegangen ist. Für diese Rückzahlung verwenden wir dasselbe Zahlungsmittel, das Sie bei der ursprünglichen Transaktion eingesetzt haben, es sei denn, mit Ihnen wurde ausdrücklich etwas anderes vereinbart. Ihnen entstehen wegen dieser Rückzahlung keine Entgelte.</p>
  <h3>Muster Widerrufsformular</h3>
  <p>An<br />Playwing<br />2 Cresswell Gardens, F-3<br />SW5 0BJ, London, Vereinigtes Königreich<br />E-Mail: <a href="mailto:support@mindplus.store">support@mindplus.store</a></p>
  <p>Hiermit widerrufe ich den von mir abgeschlossenen Vertrag über die Bereitstellung des Mind+ Zugangs.</p>
  <p>Bestellt am: ________________________________________________<br />Name des Verbrauchers: _______________________________________<br />Anschrift des Verbrauchers: ____________________________________<br />_____________________________________________________________<br /><br />Unterschrift des Verbrauchers bei Mitteilung auf Papier: __________________<br /><br />Ort, Datum: _________________________________________________</p>
  <p class="lead"><a href="Widerrufsrecht-Mindplus.docx" download>Widerrufsrecht als Dokument herunterladen</a></p>
""")

create_page("Datenschutzrichtlinie", "datenschutz.html", """
  <h1>Datenschutzrichtlinie</h1>
  <p class="lead">Der Schutz Ihrer personenbezogenen Daten ist Mind+ wichtig. Diese Datenschutzrichtlinie erläutert, welche Daten wir bei der Bestellung und Nutzung des Dienstes verarbeiten.</p>
  <h2>1. Verantwortlicher</h2>
  <p>Verantwortlicher für die Verarbeitung personenbezogener Daten im Zusammenhang mit Mind+ ist Playwing, 2 Cresswell Gardens, F-3, SW5 0BJ, London, Vereinigtes Königreich. Bei Fragen zum Datenschutz erreichen Sie uns unter <a href="mailto:support@mindplus.store">support@mindplus.store</a>.</p>
  <h2>2. Datenquellen und Datenkategorien</h2>
  <p>Wir verarbeiten Daten, die Sie uns bei der Bestellung, Nutzung oder Kontaktaufnahme mitteilen, sowie Daten, die technisch bei der Nutzung entstehen. Bei einer Bestellung über den Mobilfunkanschluss erhalten wir die für die Durchführung der Bestellung erforderlichen Angaben über den jeweiligen Mobilfunk- oder Abrechnungsweg.</p>
  <p>Je nach Nutzung können dies insbesondere die verwendete Mobilfunknummer, Transaktions- und Abrechnungsdaten, der Bestellzeitpunkt, der Status der Bestellung, Kontaktdaten aus Ihrer Anfrage, Geräte- und Browserinformationen, IP-Adresse sowie technische Protokolldaten sein. Inhalte, die Sie im Rahmen des Dienstes aufrufen, können verarbeitet werden, soweit dies zur Bereitstellung und Verbesserung der Funktion erforderlich ist.</p>
  <h2>3. Zwecke der Verarbeitung</h2>
  <p>Wir verarbeiten Ihre Daten, um den Mind+ Zugang bereitzustellen, Bestellungen zu bestätigen, die Abrechnung über den Mobilfunkanschluss zu ermöglichen, den Zugang technisch zu verwalten und Supportanfragen zu bearbeiten.</p>
  <p>Darüber hinaus verarbeiten wir Daten zur Verhinderung von Missbrauch, zur Fehleranalyse, zur Gewährleistung der IT-Sicherheit, zur Durchsetzung unserer Bedingungen sowie zur Erfüllung gesetzlicher Aufbewahrungs-, Auskunfts- und Nachweispflichten.</p>
  <h2>4. Rechtsgrundlagen</h2>
  <p>Die Verarbeitung zur Durchführung Ihrer Bestellung und Bereitstellung des Dienstes erfolgt auf Grundlage von Art. 6 Abs. 1 Buchstabe b DSGVO. Dies gilt auch für Maßnahmen, die vor Abschluss eines Vertrags erforderlich sind.</p>
  <p>Soweit eine gesetzliche Aufbewahrungs-, Auskunfts- oder Nachweispflicht besteht, verarbeiten wir Daten auf Grundlage von Art. 6 Abs. 1 Buchstabe c DSGVO. Für die technische Sicherheit, Fehleranalyse, Betrugsprävention und Verteidigung von Rechtsansprüchen stützen wir uns auf unser berechtigtes Interesse nach Art. 6 Abs. 1 Buchstabe f DSGVO.</p>
  <p>Wenn für einzelne Funktionen eine Einwilligung erforderlich ist, verarbeiten wir die betreffenden Daten erst nach Ihrer Einwilligung auf Grundlage von Art. 6 Abs. 1 Buchstabe a DSGVO. Sie können eine Einwilligung jederzeit mit Wirkung für die Zukunft widerrufen.</p>
  <h2>5. Empfänger und Dienstleister</h2>
  <p>Eine Weitergabe kann an Mobilfunkanbieter, Abrechnungsdienstleister und technische Dienstleister erfolgen, wenn dies für Bestellung, Zahlung über die Mobilfunkrechnung, Bereitstellung des Dienstes oder die Erfüllung gesetzlicher Pflichten erforderlich ist. Dienstleister verarbeiten Daten nur im erforderlichen Umfang und nach unseren Vorgaben.</p>
  <p>Innerhalb unseres Unternehmens erhalten nur die Stellen Zugriff auf Ihre Daten, die diese zur Durchführung der Bestellung, für technischen Betrieb, Support, Sicherheit oder rechtliche Pflichten benötigen. Wir können Daten außerdem an Behörden oder Dritte weitergeben, wenn wir hierzu gesetzlich verpflichtet sind oder dies zur Geltendmachung, Ausübung oder Verteidigung von Rechtsansprüchen erforderlich ist.</p>
  <h2>6. Übermittlungen in Drittländer</h2>
  <p>Soweit wir für einzelne technische Leistungen Dienstleister außerhalb des Europäischen Wirtschaftsraums einsetzen, erfolgt eine Übermittlung personenbezogener Daten nur unter Beachtung der Voraussetzungen der DSGVO, insbesondere auf Grundlage eines Angemessenheitsbeschlusses oder geeigneter Garantien.</p>
  <h2>7. Speicherdauer</h2>
  <p>Personenbezogene Daten werden nur so lange gespeichert, wie dies für die genannten Zwecke erforderlich ist oder gesetzliche Aufbewahrungspflichten bestehen. Nach Wegfall des jeweiligen Zwecks werden Daten gelöscht oder anonymisiert, sofern keine gesetzliche Verpflichtung oder ein berechtigtes Interesse an einer längeren Speicherung entgegensteht.</p>
  <p>Technische Protokolldaten werden grundsätzlich nach Wegfall des Sicherheits- und Betriebszwecks gelöscht oder anonymisiert. Daten aus Supportanfragen werden gelöscht, sobald die Anfrage abschließend bearbeitet ist, sofern keine Aufbewahrungspflicht besteht.</p>
  <h2>8. Ihre Rechte</h2>
  <h3>Auskunft und Berichtigung</h3>
  <p>Sie können Auskunft darüber verlangen, ob wir personenbezogene Daten über Sie verarbeiten. Sie haben außerdem das Recht, unrichtige Daten berichtigen und unvollständige Daten ergänzen zu lassen.</p>
  <h3>Löschung und Einschränkung</h3>
  <p>Sie können unter den gesetzlichen Voraussetzungen die Löschung Ihrer Daten oder die Einschränkung ihrer Verarbeitung verlangen. Ein Löschungsanspruch kann ausgeschlossen sein, soweit die Verarbeitung zur Erfüllung einer rechtlichen Verpflichtung oder zur Geltendmachung, Ausübung oder Verteidigung von Rechtsansprüchen erforderlich ist.</p>
  <h3>Widerspruch und Datenübertragbarkeit</h3>
  <p>Sie können einer Verarbeitung, die auf berechtigten Interessen beruht, aus Gründen Ihrer besonderen Situation widersprechen. Soweit die gesetzlichen Voraussetzungen vorliegen, können Sie die Bereitstellung Ihrer Daten in einem strukturierten, gängigen und maschinenlesbaren Format verlangen.</p>
  <h3>Beschwerderecht</h3>
  <p>Zur Ausübung Ihrer Rechte schreiben Sie an <a href="mailto:support@mindplus.store">support@mindplus.store</a>. Sie haben außerdem das Recht, sich bei einer Datenschutzaufsichtsbehörde zu beschweren, insbesondere in dem Mitgliedstaat Ihres Aufenthaltsorts, Ihres Arbeitsplatzes oder des Orts des mutmaßlichen Verstoßes.</p>
  <h2>9. Cookies und ähnliche Technologien</h2>
  <p>Wir können technisch notwendige Cookies und vergleichbare Technologien einsetzen, damit die Bestellseite und der Dienst funktionieren. Cookies sind kleine Dateien, die Ihr Browser auf Ihrem Gerät speichert. Sie können Cookies über die Einstellungen Ihres Browsers verwalten oder löschen. Bitte beachten Sie, dass einzelne Funktionen ohne technisch notwendige Cookies möglicherweise nicht verfügbar sind.</p>
  <h2>10. Serverdaten und technische Sicherheit</h2>
  <p>Beim Aufruf der Bestellseite werden technische Serverdaten verarbeitet. Dazu gehören insbesondere Browsertyp und Browserversion, Betriebssystem, aufgerufene Seite, Datum und Uhrzeit des Zugriffs, Referrer URL und IP-Adresse. Die Verarbeitung dient der Auslieferung der Website, der Fehleranalyse sowie der Sicherheit unserer informationstechnischen Systeme.</p>
  <h2>11. Kontaktaufnahme</h2>
  <p>Wenn Sie uns per E-Mail kontaktieren, verarbeiten wir die von Ihnen übermittelten Daten zur Bearbeitung Ihrer Anfrage. Es erfolgt keine Weitergabe zu anderen Zwecken. Die Daten werden gelöscht, sobald die Kommunikation mit Ihnen beendet ist, sofern keine gesetzlichen Aufbewahrungspflichten entgegenstehen.</p>
  <h2>12. Änderungen dieser Datenschutzrichtlinie</h2>
  <p>Wir können diese Datenschutzrichtlinie anpassen, wenn dies aufgrund geänderter gesetzlicher Anforderungen, neuer Funktionen oder geänderter Verarbeitungen erforderlich ist. Die jeweils aktuelle Fassung ist auf dieser Bestellseite verfügbar.</p>
""")

create_page("Widerrufsrecht", "widerrufsrecht.html", """
  <h1>Widerrufsrecht</h1>
  <p class="lead">Die Widerrufsbelehrung und das Muster Widerrufsformular stehen als herunterladbares Dokument zur Verfügung.</p>
  <p><a href="Widerrufsrecht-Mindplus.docx" download>Widerrufsrecht herunterladen</a></p>
""")

(ROOT / "kontakt.html").write_text(shell("Kontakt", """
  <h1>Kontakt</h1>
  <p class="lead">Bei Fragen zu Mind+, Ihrer Bestellung oder der Abrechnung hilft Ihnen unser Support gerne weiter.</p>
  <h2>E-Mail</h2>
  <p><a href="mailto:support@mindplus.store">support@mindplus.store</a></p>
  <h2>Service</h2>
  <p>Bitte geben Sie bei Ihrer Anfrage die verwendete Mobilfunknummer, den Zeitpunkt der Bestellung und, soweit vorhanden, die Transaktionsdaten an. So können wir Ihr Anliegen schneller prüfen.</p>
  <h2>Womit wir helfen können</h2>
  <p>Unser Support hilft bei Fragen zum Zugang, zur Bestellung, zur einmaligen Abrechnung über die Mobilfunkrechnung, zu technischen Problemen und zum Widerrufsrecht. Bitte senden Sie keine vertraulichen Zahlungsdaten per E-Mail.</p>
"""), encoding="utf-8")

(ROOT / "impressum.html").write_text(shell("Impressum", """
  <h1>Impressum</h1>
  <h2>Diensteanbieter</h2>
  <p>Playwing<br />2 Cresswell Gardens, F-3<br />SW5 0BJ London<br />Vereinigtes Königreich</p>
  <h2>Kontakt</h2>
  <p>E-Mail: <a href="mailto:support@mindplus.store">support@mindplus.store</a></p>
  <h2>Umsatzsteuer-ID</h2>
  <p>FR92 834919896</p>
"""), encoding="utf-8")

(ROOT / "faq.html").write_text(shell("Häufige Fragen", """
  <h1>Häufige Fragen</h1>
  <section class="faq-item"><h2>Wie bestelle ich den Service?</h2><p>Senden Sie „1F“ an die Nummer 46645 und folgen Sie den Anweisungen auf Ihrem Mobiltelefon.</p></section>
  <section class="faq-item"><h2>Wie viel kostet der Service?</h2><p>Der Zugang kostet einmalig 10,00 € inklusive Mehrwertsteuer. Zusätzliche Kosten für die Nutzung des mobilen Internets sind nicht enthalten.</p></section>
  <section class="faq-item"><h2>Wie wird die Zahlung abgerechnet?</h2><p>Der Zahlungsbetrag wird direkt Ihrer Mobilfunkrechnung belastet. Bei einer Prepaid-Karte wird der Betrag vom verfügbaren Guthaben abgebucht. Die Belastung kann auf Ihrer Rechnung unter der Bezeichnung eines Abrechnungsdienstleisters erscheinen.</p></section>
  <section class="faq-item"><h2>Handelt es sich um ein Abonnement?</h2><p>Nein. Es handelt sich um einen einmaligen Kauf ohne Abonnement, automatische Verlängerung oder wiederkehrende Gebühren.</p></section>
  <section class="faq-item"><h2>Wie lange habe ich Zugriff?</h2><p>Nach erfolgreicher Bestellung erhalten Sie 30 Tage lang Zugang zu den verfügbaren Mind+ Spielen und Übungen. Danach wird keine weitere Zahlung ausgelöst.</p></section>
  <section class="faq-item"><h2>Was passiert, wenn die Bestellung nicht funktioniert?</h2><p>Prüfen Sie, ob Ihre Mobilfunknummer erreichbar ist und bei Prepaid-Karten ausreichend Guthaben vorhanden ist. Auch Sperren oder Tarifbeschränkungen Ihres Mobilfunkanbieters können eine Abrechnung verhindern. Wenden Sie sich bei weiteren Fragen an unseren Support.</p></section>
  <section class="faq-item"><h2>Welche technischen Voraussetzungen gibt es?</h2><p>Sie benötigen ein kompatibles Mobilgerät, eine aktive SIM-Karte und eine Internetverbindung. Der Funktionsumfang kann je nach Gerät, Browser und Netzabdeckung abweichen.</p></section>
  <section class="faq-item"><h2>Wie funktioniert der Widerruf?</h2><p>Informationen zum gesetzlichen Widerrufsrecht und das Muster Widerrufsformular finden Sie in den <a href="agb.html">AGB</a> als herunterladbares Dokument.</p></section>
  <section class="faq-item"><h2>Wie erreiche ich den Support?</h2><p>Schreiben Sie an <a href="mailto:support@mindplus.store">support@mindplus.store</a>.</p></section>
"""), encoding="utf-8")
