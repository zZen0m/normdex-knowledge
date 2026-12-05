# Google Ads – Überarbeitung vom 26.09.2026

Status: am 26.09.2026 im Google-Ads-Konto geprüft und mit den unten dokumentierten Anpassungen umgesetzt. Der ursprüngliche Entwurf folgt unterhalb des Umsetzungsprotokolls. Die Änderungen bleiben Testhypothesen; eine Performance-Verbesserung ist noch nicht belegt.

## Tatsächlicher Kontostand und Umsetzung

Konto: Permatec e.U., 912-709-3135. Kampagne: „ÖNORM M 7140 Suche AT“, ID 24100511423.

- Vor Änderung aktiv, Tagesbudget **8 €**; Status und Budget beibehalten. Gebotsstrategie „Klicks maximieren“ unverändert. Der ältere Stand „pausiert, 7 €“ war überholt.
- Gesamtzeitraum 26.07.–26.09.2026 vor Änderung: **4.436 Impressionen, 21 Klicks, 14,53 € Kosten, 0,47 % CTR, 0,69 € durchschnittlicher CPC, 0 erfasste Conversions**.
- Letzte sieben abgeschlossene Tage, 19.–25.09.: 17 Impressionen, 1 Klick, 2 € Kosten.
- Letzte 30 abgeschlossene Tage, 27.08.–25.09.: **47 Impressionen, 3 Klicks, 5,91 € Kosten, 0 Conversions**. Kampagne nach Änderung weiterhin aktiv mit 8 €/Tag. Netzwerkeinstellungen erneut geöffnet: Suchnetzwerk-Partner und Displaynetzwerk beide ausgeschaltet.
- Sichtbarer Suchbegriffsbericht umfasst nur einen Teil des Traffics. Er zeigt unter anderem „önorm m7140“, „kapitalwertmethode“ und „startup break even point“. Aus den sichtbaren Suchbegriffen lässt sich nicht der gesamte Traffic erklären.
- Norm-Anzeige (819644910862) auf die ÖNORM-Seite umgestellt und mit dem untenstehenden Norm-Textset gespeichert. Software-Anzeige (819719143838) auf die Startseite umgestellt und mit dem separaten Software-Textset gespeichert. Beide in der Anzeigentabelle verifiziert; die Bewertung war unmittelbar danach ausstehend, die Speicherprüfung meldete keine Richtlinienprobleme.
- Jeweils 15 Überschriften und 4 Beschreibungen: Norm-Set zusätzlich „Annahmen klar dokumentieren“, „Amortisation berechnen“, „Varianten normkonform rechnen“; Software-Set zusätzlich „Validiert nach Abschnitt 10“, „Für Energieberatung und Teams“, „Variantenvergleich Energie“.
- Methodik-/Newsletter-Anzeigengruppe pausiert; Status in der Gruppentabelle bestätigt.
- Kampagnenweite Ausschlüsse `beispiel pdf`, `excel`, `förderung`, `gratis`, `kostenlos` entfernt; Liste sank von 30 auf 25 Einträge. Übrige Ausschlüsse beibehalten.
- Suchnetzwerk-Partner waren eingeschaltet und wurden ausgeschaltet. Displaynetzwerk war bereits ausgeschaltet.
- Abweichung vom Entwurf: Reine Normbegriffe vorerst beibehalten, da die produktnahen längeren Keywords überwiegend wegen geringen Suchvolumens nicht ausgeliefert werden. Keine pauschale Keyword-Pausierung aufgrund fehlender Conversions.
- Drei zusätzliche Keywords in der Software-Gruppe gespeichert: `"wirtschaftlichkeitsberechnung software"`, `[wirtschaftlichkeitsrechnung software]`, `"wirtschaftlichkeit software"`. Unmittelbarer Google-Status: geringes Suchvolumen / wird überprüft. Zusätzliche Reichweite ist daher nicht garantiert.
- Conversion-Aktion 7698219011 umbenannt in **„Normdex – CTA-Klick (kein Trial-Start)“** und auf **sekundäre Aktion** umgestellt. Nach Neuladen verifiziert. Das zugrunde liegende GA4-Ereignis bleibt `trial_start_click`; damit wird die technische Eventanbindung nicht geändert. Der Klick bleibt unter „Alle Conversions“ beobachtbar und ist kein Gebotsziel.
- **Noch offen:** tatsächlichen Testlizenzstart technisch erfassen und Attribution prüfen. Das ist durch die Umbenennung nicht implementiert. Keine App-/Tracking-Codeänderung in dieser Ads-Überarbeitung.

## Ursprünglicher Entwurf

## Die wichtigsten Änderungen

1. Software-Suchanfragen priorisieren. Bei dokumentierten 7 €/Tag zunächst die zwei produktnahen Gruppen testen; die allgemeine Methodik-/Newsletter-Gruppe für diesen Test pausieren. Budget und CPC-Obergrenze von 2 € zunächst beibehalten. Vor Umsetzung den tatsächlichen Kontostand abgleichen.
2. Kalte Besucher auf eine passende Produktseite führen. Die bisherige direkte Registrierung erklärt weder Nutzen noch Validierung. Gruppe 1 auf `https://normdex.at/oenorm-m-7140/`, Gruppe 2 auf `https://normdex.at/`. Das ist eine Testhypothese; zusätzliche Schritte können auch Conversions kosten.
3. Unterschiedliche Anzeigen je Suchabsicht verwenden: Gruppe 1 betont die Norm, Gruppe 2 den Variantenvergleich und den Bericht für Auftraggeber.
4. Ausschlüsse präzisieren. `excel`, `förderung`, `kostenlos`, `gratis` und `beispiel pdf` nicht pauschal kampagnenweit sperren. Sie können auch passende Suchanfragen enthalten, etwa einen Softwarevergleich, Förderungsberechnungen oder einen Produkttest. Unpassende konkrete Suchbegriffe anschließend gezielt ausschließen.
5. Messung korrigieren: `trial_start_click` ist ein CTA-Klick, kein nachgewiesener Testlizenzstart. Kosten pro Klick auf den CTA dürfen nicht als Kosten pro Trial berichtet werden.

## Keywords für den ersten Test

Notation: `[genau passend]`, `"Wortgruppe"`. Keine weitgehend passenden Keywords für diesen ersten kontrollierten Test.

### Gruppe 1: ÖNORM M 7140 Software

- [önorm m 7140 software]
- [önorm m 7140 berechnung]
- [wirtschaftlichkeitsberechnung önorm m 7140]
- "önorm m 7140 software"
- "önorm m 7140 berechnen"

Die reinen Normbegriffe `"önorm m 7140"` und `"önorm 7140"` zunächst aus dem Test nehmen: Die Absicht kann auch Normkauf oder Recherche sein. Falls das Suchvolumen zu gering ist, einzeln wieder testen und Suchbegriffe kontrollieren.

### Gruppe 2: Energiesysteme vergleichen

- [software wirtschaftlichkeitsberechnung energiesysteme]
- "wirtschaftlichkeit energiesysteme software"
- "wirtschaftlichkeitsberechnung energiesysteme"
- "variantenvergleich energiesysteme"

Startliste für Ausschlüsse als Wortgruppe: `"jobs"`, `"stellenangebote"`, `"gehalt"`, `"ausbildung"`, `"lehrgang"`, `"seminar"`. Weitere Ausschlüsse anhand realer Suchbegriffe ergänzen. Schreibvarianten separat prüfen; negative Keywords decken ähnliche Varianten nicht automatisch ab.

Ein kampagnenweiter Ausschluss lässt sich nicht durch eine Ausnahme in einer einzelnen Anzeigengruppe aufheben. Für einen späteren Newsletter-Test müssen widersprechende Ausschlüsse auf die passende Gruppenebene verschoben oder getrennte Kampagnen verwendet werden.

## Responsive Suchanzeige 1 – Normbezug

Ziel: `https://normdex.at/oenorm-m-7140/`

### Überschriften

- ÖNORM M 7140 Software
- Normdex für Energieberater
- Wirtschaftlichkeit nach Norm
- Validiert nach Abschnitt 10
- Energiesysteme vergleichen
- Prüffähige PDF-Berichte
- Im Browser, ohne Installation
- Kapitalwert und Annuität
- Sensitivität direkt prüfen
- Für Planung und Gutachten
- Gemeinsam im Team rechnen
- 14 Tage kostenlos testen

### Beschreibungen

- Berechne Energiesysteme nach ÖNORM M 7140. Validiert nach Abschnitt 10.
- Vergleiche Varianten und dokumentiere Annahmen und Ergebnisse im PDF-Bericht.
- Kapitalwert, Annuität und Amortisation in einer Software. Direkt im Browser.
- Teste Normdex 14 Tage kostenlos beim Erstkauf. Keine Abbuchung während der Testphase.

## Responsive Suchanzeige 2 – Arbeitsablauf

Ziel: `https://normdex.at/`

### Überschriften

- Energiesysteme vergleichen
- Normdex für Planungsbüros
- Von der Variante zum Bericht
- Wirtschaftlichkeit berechnen
- Prüffähige PDF-Berichte
- Annahmen klar dokumentieren
- Im Team an Projekten arbeiten
- ÖNORM M 7140 als Grundlage
- Kapitalwert und Amortisation
- Sensitivität direkt prüfen
- Ohne Softwareinstallation
- 14 Tage kostenlos testen

### Beschreibungen

- Vergleiche Energiesysteme nach ÖNORM M 7140 und begründe deine Empfehlung mit Zahlen.
- Erstelle nachvollziehbare PDF-Berichte für Auftraggeber, Planung und Beratung.
- Prüfe, wie Energiepreise und Zinsen das Ergebnis verändern. Mit Sensitivitätsanalyse.
- Teste Normdex 14 Tage kostenlos beim Erstkauf. Keine Abbuchung während der Testphase.

## Ergänzende Anzeigenassets

Sitelinks: Funktionen (`https://normdex.at/features`), Preise (`https://normdex.at/preise`), Validierung (`https://normdex.at/oenorm-m-7140/`). Den bestehenden Beispielbericht-Link vor Übernahme auf seine tatsächliche finale PDF-Adresse prüfen.

Callouts: „Ohne Installation“, „Validierte Berechnung“, „PDF-Berichte inklusive“, „Für Teams geeignet“.

## Messung und Auswertung

- Vor Umsetzung: Kontoexport mit Kampagnenstatus, Anzeigen, Keywords, Suchbegriffen, Kosten und Conversion-Aktionen sichern bzw. auslesen. Zeitraum seit Aktivierung und letzte 30 Tage getrennt betrachten.
- Den bestehenden CTA-Klick vorerst ausdrücklich als Mikroconversion ausweisen. Newsletter-Anmeldung separat auswerten.
- Einen tatsächlichen Testlizenzstart erst bei bestätigter Aktivierung erfassen; Deduplizierung, Consent und Zuordnung über Landingpage/App/Checkout fachlich prüfen. Das ist ein eigener Implementierungsschritt, in diesem Entwurf nicht umgesetzt.
- Bis eine verlässliche Zielmessung vorliegt, nicht auf Trial-Conversions optimieren. Die dokumentierte Strategie „Klicks maximieren“ mit CPC-Grenze kann für den begrenzten Test bestehen bleiben.
- Wöchentlich Kosten, Suchbegriffe, Klicks und bestätigte Folgeschritte prüfen. Bei niedrigen Fallzahlen keine Sieger aus einzelnen Klicks oder fehlenden Conversions ableiten.
- Nach zwei bis drei Wochen zunächst Datenmenge und Suchqualität beurteilen. Nicht allein wegen des Kalenders Anzeigen oder Keywords aussortieren.
- Der Newsletter-Test bleibt eine spätere, getrennt bewertete Option. Das kleine Budget garantiert weder Reichweite noch Kunden.

## Quellen und Bezug

- [[Google Ads - Keywords und Anzeigen]] – ursprünglicher Entwurf
- [[Google Ads - Setup-Anleitung]] – dokumentierter Kontostand
- [Google: Responsive Suchanzeigen und Zeichenlimits](https://support.google.com/google-ads/answer/7684791?hl=en)
- [Google: Auszuschließende Keywords](https://support.google.com/google-ads/answer/2453972?hl=en-GB)
- [Google: Ausschlüsse auf Kampagnen- und Gruppenebene](https://support.google.com/google-ads/answer/7102995?hl=en-AU)
- [Normdex: ÖNORM M 7140](https://normdex.at/oenorm-m-7140/)
