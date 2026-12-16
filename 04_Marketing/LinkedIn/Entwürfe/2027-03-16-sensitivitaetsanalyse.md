# LinkedIn-Post: Sensitivitätsanalyse

**Thema-Nr.:** 11 aus [[00 Themenplan]]
**Zieltermin laut Plan:** Di, 16.03.2027 (davor 23.02.2027, ursprünglich 15.12.2026)
**Status:** Text und Grafik fertig (Entwurf)

## Posttext

Eine Berechnung mit 3 % Energiepreissteigerung pro Jahr sagt nichts darüber, was passiert, wenn die Preise schneller oder langsamer steigen, obwohl Auftraggeber genau das oft als Erstes fragen.

Jede Wirtschaftlichkeitsberechnung beruht auf Annahmen über die nächsten zwanzig oder dreißig Jahre, wobei beim Rechnen niemand weiß, wie sich Energiepreise und Zinsen entwickeln oder wie hoch die Investition am Ende tatsächlich ausfällt.

In der Sensitivitätsanalyse veränderst du diese Annahmen eine nach der anderen und schaust, ob die Reihenfolge der Varianten gleich bleibt.

Bleibt die günstigste Variante auch bei deutlich höherer oder niedrigerer Preissteigerung vorne, kannst du die Empfehlung gut vertreten. Kippt die Reihenfolge schon bei kleinen Änderungen, gehört das deutlich sichtbar in den Bericht.

In unserem Beispielbericht für ein Bürogebäude bleibt die Wärmepumpe mit PV in allen Stufen von −40 % bis +40 % vorne, während Wärmepumpe und Gas-Brennwertkessel bei stark gedämpfter Preissteigerung die Plätze zwei und drei tauschen.

In Normdex variiert die Sensitivitätsanalyse die Preisentwicklung der verbrauchsgebundenen Kosten und den Zinssatz in Schritten von 10 % bis jeweils 40 % nach oben und unten, auf Wunsch auch die Investitionskosten, und weist für jede Stufe Gesamtkosten, Annuität und Amortisation aus.

Wie du die Stabilität einer Empfehlung prüfst, beschreiben wir im Praxisleitfaden zur ÖNORM M 7140. Du bekommst ihn kostenlos über unseren Newsletter unter normdex.at/newsletter

#normdex #ÖNORM #Wirtschaftlichkeitsberechnung #Gebäudetechnik #Planungsbüro

## Hinweise zur Veröffentlichung

- Posttext am 11.12.2026 nach [[Schreibstil]] überarbeitet (keine Doppelpunkte im Fließtext, % statt Prozent, Wir-Form im CTA, formelhafte Gegensätze und zuspitzende Einzeiler entfernt).
- Posttext am 11.12.2026 nach der Satzbau-Regel in [[Schreibstil]] überarbeitet (zerhackte Satzpaare zu Satzgefügen verbunden, nachgeschobene Einzeiler aufgelöst).
- Am 13.12.2026 an die tatsächliche Sensitivitätsanalyse in Normdex angepasst. Laut `normdex-app/apps/api/app/routers/economics.py` (`calculate_with_sensitivity`) variiert Normdex die Preisentwicklungsraten aller verbrauchsgebundenen Kosten gemeinsam und den kalkulatorischen Zinssatz, optional die Investitionskosten, jeweils relativ zum angesetzten Wert in Schritten von 10 % von −40 % bis +40 %. Einen einzelnen Strompreis-Parameter und absolute Prozentpunkte gibt es nicht. Die alte Fassung (Strompreis +1/+3/+5/+7 %, Kippen bei 7 %) war deshalb in Normdex nicht nachvollziehbar.
- Gestrichen am 13.12.2026: der Satz zu Banken und Fördergebern (kein Beleg) und der Absatz, nach dem die Sensitivitätsanalyse „Zinssatz, Förderungen, Restwert und Entsorgung gemeinsam“ prüft (Normdex variiert Förderungen, Restwert und Entsorgung nicht, und „gemeinsam“ widersprach „eine nach der anderen“).
- Neu ist das echte Beispiel aus dem Beispielbericht (Tabelle 6.2, Seite 16). Die Wärmepumpe mit PV hat in allen neun Stufen die niedrigste Annuität. Ab −30 % ist der Gas-Brennwertkessel günstiger als die Wärmepumpe ohne PV (−30 %: 8 109,43 € gegen 8 159,76 €, −40 %: 7 771,66 € gegen 7 930,16 €).
- Faktenbasis: Praxisleitfaden Punkt 7 "Prüfe die Stabilität mit einer Sensitivitätsanalyse", der öffentliche Beispielbericht (Kapitel 6), [[Wirtschaftlichkeitsrechner]] und der App-Code (siehe oben).
- Der Zinssatz-Post vom 25.08. hat die Sensitivitätsanalyse schon kurz angerissen. Dieser Post vertieft das, ohne den dortigen Zinssatz-Fokus zu wiederholen (Einstieg hier über den Strompreis).
- Die 3 % im Einstieg sind illustrativ, keine Empfehlung für eine konkrete Annahme.
- Link als Klartext ohne https://.

## Begleitgrafik

Erstellt: [[2027-03-16-sensitivitaetsanalyse-banner.png]] (1200 x 627 px). Erstellt im HTML-Stil (siehe [[01 Schreib- und Designvorgaben LinkedIn]], Abschnitt "HTML-Vorlage"), Quelle `Design-Vorlagen/HTML/2027-03-16-sensitivitaetsanalyse.html`. Helle Stilvorlage, links Kleinzeile und Headline, rechts eine Inhaltskarte, unten rechts das Normdex-Logo. Schrift Inter.

- Version 2 vom 13.12.2026. Kleinzeile "Sensitivitätsanalyse", Headline "Von −40 % bis +40 % bleibt die Empfehlung gleich." ("gleich." in Pink, Schrift 48 px).
- Karte "Annuität je Stufe · Beispielbericht Bürogebäude": Stufen −40, −20, 0 (Annahme), +20, +40 % mit den Annuitäten von WP mit PV (Spalte hervorgehoben), WP und Gas. In der Zeile −40 % sind WP und Gas pink markiert, darunter der Hinweis "Ab −30 % ist Gas günstiger als die Wärmepumpe ohne PV."
- Alle Werte stammen 1:1 aus Tabelle 6.2 des öffentlichen Beispielberichts. Ändert sich der Bericht, muss die Karte nachgezogen werden.
- Version 1 (Strompreis +1/+3/+5/+7 %, Pelletkessel kippt bei 7 %, frei gewählte Werte) wurde verworfen, weil Normdex so nicht rechnet.

## Verwandte Dokumente

- [[00 Themenplan]]
- [[01 Schreib- und Designvorgaben LinkedIn]]
- [[2026-08-25-kalkulationszinssatz]]
- [[Wirtschaftlichkeitsrechner]]
