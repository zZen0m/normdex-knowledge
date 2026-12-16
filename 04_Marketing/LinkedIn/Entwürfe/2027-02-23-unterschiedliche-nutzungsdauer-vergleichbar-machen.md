# LinkedIn-Post: Unterschiedliche Nutzungsdauer vergleichbar machen

**Thema-Nr.:** 10 aus [[00 Themenplan]]
**Zieltermin laut Plan:** Di, 23.02.2027 (davor 09.02.2027, ursprünglich 01.12.2026)
**Status:** Text und Grafik fertig, in LinkedIn eingeplant (Stand 13.12.2026), Normaussage am 13.12.2026 gegen den Normtext geprüft

## Posttext

Wenn eine Anlage 15 Jahre hält und die andere 20, vergleicht man zwei verschiedene Zeiträume, sobald man die Gesamtkosten jeweils über die eigene Nutzungsdauer rechnet.

Die kürzer laufende Anlage sieht dabei oft günstiger aus, weil schlicht weniger Jahre in der Summe stecken.

Für einen fairen Vergleich rechnest du deshalb alle Varianten über denselben Betrachtungszeitraum und die Nutzungsdauer der einzelnen Anlage bestimmt dann nur noch, was innerhalb dieses Zeitraums passiert.

Bei 20 Jahren Betrachtungszeitraum braucht die erste Anlage nach 15 Jahren eine Ersatzinvestition. Weil diese Ersatzanlage am Ende der Rechnung erst fünf Jahre alt ist und noch zehn Jahre vor sich hätte, setzt du für sie anteilig einen Restwert an.

Die ÖNORM M 7140 schreibt beides ausdrücklich vor, die Wiederbeschaffung jedes Bauteils, dessen Nutzungsdauer kürzer ist als der Betrachtungszeitraum, und den anteiligen Restwert, wenn die Nutzungsdauer über das Ende hinausreicht.

Fehlt die Ersatzinvestition, verschwindet die kürzere Nutzungsdauer einfach aus der Rechnung. Fehlt der Restwert, bezahlt die Variante für zehn Anlagenjahre, die gar nicht mehr im Betrachtungszeitraum liegen.

Beides passiert leicht, wenn jede Variante in einer eigenen Tabelle entsteht und erst am Ende alles nebeneinandergestellt wird. In Normdex legst du je Bauteil die Nutzungsdauer fest und die Berechnung setzt Ersatzinvestitionen und Restwert für den gewählten Betrachtungszeitraum selbst an.

Wie du die Rahmenbedingungen von Anfang an für alle Varianten gleich festlegst, beschreiben wir im Praxisleitfaden zur ÖNORM M 7140. Du bekommst ihn kostenlos über unseren Newsletter unter normdex.at/newsletter

#normdex #ÖNORM #Wirtschaftlichkeitsberechnung #Gebäudetechnik #Planungsbüro

## Hinweise zur Veröffentlichung

- Posttext am 11.12.2026 nach [[Schreibstil]] überarbeitet (keine Doppelpunkte im Fließtext, % statt Prozent, Wir-Form im CTA, formelhafte Gegensätze und zuspitzende Einzeiler entfernt).
- Posttext am 11.12.2026 nach der Satzbau-Regel in [[Schreibstil]] überarbeitet (zerhackte Satzpaare zu Satzgefügen verbunden, nachgeschobene Einzeiler aufgelöst).
- Faktenbasis: Praxisleitfaden Punkt 3 (Betrachtungszeitraum passend zur Nutzungsdauer), Punkt 4 (Restwert anteilig) und Punkt 6 (gleicher Betrachtungszeitraum für alle Varianten), [[Wirtschaftlichkeitsrechner]] (Eingabefelder Lebensdauer, Restwert, Ersatzinvestition).
- **Normaussage geprüft am 13.12.2026:** ÖNORM M 7140:2021-01, Abschnitt 6.6.2.1 verlangt, die Wiederbeschaffungskosten aller Bauteile einzubeziehen, deren Nutzungsdauer kürzer als der Betrachtungszeitraum ist. Reicht die Nutzungsdauer eines (wiederbeschafften) Bauteils über den Betrachtungszeitraum hinaus, ist dessen Restwert anzusetzen (6.6.2.1 und 6.6.4.2, Barwerte nach 7.3.3 und 7.3.6). Der Text schreibt das deshalb jetzt ausdrücklich der Norm zu (neuer Absatz „Die ÖNORM M 7140 schreibt beides ausdrücklich vor …“).
- **Normdex-Satz geprüft am 13.12.2026:** In `normdex-app/apps/api/app/routers/economics.py` erzeugt die Berechnung Ersatzinvestitionen aus der Nutzungsdauer (Standard-Policy „lifecycle“) und setzt den Restwert am Ende des Betrachtungszeitraums selbst an (`residual_nominal_at_horizon`). Der Beispielbericht bestätigt das rechnerisch (System 1: Wiederbeschaffung 44 067,91 €, Restwert 23 127,24 €).
- Am 13.12.2026 „Lebensdauer“ im Text durchgehend durch „Nutzungsdauer“ ersetzt (Begriff der Norm und der Grafik).
- Rechenbeispiel Restwert: Ersatzanlage im Jahr 15 mit 15 Jahren Nutzungsdauer, am Ende von Jahr 20 fünf Jahre genutzt, zehn Jahre Restlaufzeit, also Restwert 10/15 der Ersatzinvestition (linear, schematisch).
- Bewusst keine Technologie zugeordnet (nicht "Wärmepumpe 15 Jahre"), um keine Lebensdauer-Diskussion über konkrete Systeme auszulösen.
- Link als Klartext ohne https://.

## Begleitgrafik

Erstellt: [[2027-02-23-unterschiedliche-nutzungsdauer-vergleichbar-machen-banner.png]] (1200 x 627 px). Erstellt im HTML-Stil (siehe [[01 Schreib- und Designvorgaben LinkedIn]], Abschnitt "HTML-Vorlage"), Quelle `Design-Vorlagen/HTML/2027-02-23-unterschiedliche-nutzungsdauer-vergleichbar-machen.html`. Helle Stilvorlage, links Kleinzeile und Headline, rechts eine Inhaltskarte, unten rechts das Normdex-Logo. Schrift Inter.

- Kleinzeile "Unterschiedliche Nutzungsdauer", Headline "Beide Varianten über 20 Jahre gerechnet." ("20 Jahre" in Pink, Version 2 vom 13.12.2026). Die alte Headline "15 Jahre Anlage, 20 Jahre Rechnung." war eine Reihe aus zwei Fragmenten und klang nach Spruch.
- Karte "Gleicher Betrachtungszeitraum" (schematisch): Zeitachse 0 bis 25 Jahre, gestrichelte Linie bei Jahr 20. Anlage A: Investition bis Jahr 15, pinke Ersatzinvestition bis Jahr 20, schraffierter Restwert-Überhang darüber hinaus. Anlage B: eine Investition über 20 Jahre.

## Verwandte Dokumente

- [[00 Themenplan]]
- [[01 Schreib- und Designvorgaben LinkedIn]]
- [[2026-10-06-restwert-am-ende-der-betrachtungsperiode]]
- [[Wirtschaftlichkeitsrechner]]
