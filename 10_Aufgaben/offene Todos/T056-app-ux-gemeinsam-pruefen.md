# T056 · Normdex-App gemeinsam am PC prüfen

**Bereich:** App / UX-Review  
**Status:** in Arbeit\
**Datum:** 2026-12-05

## Ziel

Den aktuellen App-Stand gemeinsam am PC durchgehen. Pro Punkt die Beobachtung prüfen und festhalten, ob wir ihn umsetzen, zurückstellen oder verwerfen.

## Prüfpunkte in Gesprächsreihenfolge

1. **Formularlayout am Laptop.** Denselben Berechnungsabschnitt am Laptop und am großen Bildschirm öffnen. Prüfen, wann Eingabefelder und Beschriftungen durch die dritte Spalte gequetscht werden. Besprochene Idee: Die Spaltenzahl an der verfügbaren Formularbreite ausrichten und erst bei ausreichend Platz auf drei Spalten wechseln. Siehe [[T052-wirtschaftlichkeit-layout-skalierung]].
2. **Live-Auswertung auf schmaleren Fenstern.** Die manuelle Einklappfunktion besteht bereits und merkt sich die Einstellung. Im gelesenen Deployment-Code ist die Auswertung unter 1280 CSS-Pixeln ausgeblendet. Gemeinsam prüfen, wie sich der Übergang anfühlt und ob die vorhandene eingeklappte Ansicht auf schmaleren Fenstern erreichbar bleiben soll. Siehe [[T052-wirtschaftlichkeit-layout-skalierung]].
3. **Schriftwirkung am Laptop.** Der Browser-Zoom steht auf beiden Geräten bei 100 Prozent. Beim gleichen Feld die berechnete Schriftgröße und die Systemskalierung vergleichen. Auch Pixeldichte und Sitzabstand können die wahrgenommene Größe beeinflussen. Eine Änderung der App-Typografie erst nach diesem Vergleich beurteilen.
4. **Rahmenbedingungen und Bearbeiten.** Prüfen, ob der Ansichtsmodus mit ausgegrauten Feldern verständlich ist, wie man in den Bearbeitungsmodus gelangt und warum die Seitennavigation beim Bearbeiten gesperrt ist. Sichtbare Optionen zum Speichern oder Verwerfen und eine klarere Schrittführung besprechen. Bei leeren Feldern prüfen, ob der tatsächlich verwendete Standardwert und seine Herkunft erkennbar sind. Siehe [[T053-wirtschaftlichkeit-bedienzustaende]] und für übergreifende UI-Konsistenz [[T054-wirtschaftlichkeit-designsystem]].
5. **Erster Zugang für Planungsbüros.** Den Weg von „Kostenlos testen“ über die Firmenregistrierung bis zur ersten Berechnung prüfen. Als Idee ein vorausgefülltes Beispielprojekt besprechen, in dem Interessenten vor der Registrierung etwa den Energiepreis ändern, die Auswirkung sehen und den Beispielbericht öffnen können. Die Reichweitenanalyse bleibt die erste Aufgabe für die Kundengewinnung. Die bestehende Landingpage-Struktur und der besprochene Textvorschlag sind in [[T055-reichweite-planungsbueros-analysieren]] festgehalten.

## Abschluss

Für jeden Punkt die Beobachtung und die gemeinsame Entscheidung festhalten. Beschlossene Änderungen anschließend in den verlinkten Aufgaben ergänzen oder separat erfassen. Dieses To-do dient der Besprechung.

## Planung vom 16.12.2026

Die Reihenfolge ist geklärt. Zuerst T052, dann T057, danach T034. Der Vergleich am Laptop und großen Bildschirm steht noch aus. Die Bedienung der Rahmenbedingungen und Systeme ist lokal überarbeitet. Siehe [[Normdex Fahrplan für Berechnungen und Lizenzen]].

## Ergänzung vom 16.12.2026

Das interaktive Beispielprojekt aus Punkt 5 ist als eigene Aufgabe [[T061-interaktives-beispielprojekt]] aufgenommen. Der konkrete Einstieg bleibt zu prüfen.

## Gemeinsame Prüfung am 16.12.2026

**1 · Formularlayout** – Am großen Monitor bei ausgeklappter Hauptnavigation und 2560 px Fensterbreite stehen drei Karten nebeneinander. Bei halber Breite (1280 px Außenmaß) stehen „Allgemeines“ und „Finanzen“ nebeneinander, die Preisentwicklungsraten darunter. In „Finanzen“ sind die Felder nur rund 130 px breit. „Exklusive (Netto)“ ist abgeschnitten, „Anzahl Dezimalstellen“ bricht um und das Feld sitzt tiefer als „Währung“. Gleicher Abschnitt in zwei unterschiedlichen Projekten. Der Laptopvergleich zur Schriftwirkung bleibt offen.

**2 · Live-Vorschau** – Maximiert sichtbar, bei halber Breite kein sichtbarer Zugang. Laut lokalem Code (develop, 2522456) erscheinen die Vorschau und die dritte Kartenspalte gleichzeitig ab 1280 CSS-Pixeln verfügbarer Browserbreite.

**Direkter Vergleich zu 1 und 2 im selben Projekt** – Von 1280 auf 1284 px Fensteraußenbreite erscheint rechts die 320 px breite Vorschau. Die Formularbreite sinkt von ca. 683 auf 343 px. Die drei Karten sind nun je ca. 98 px breit. Beschriftungen überlagern sich, der Platzhalter im Notizfeld bricht buchstabenweise um und im ÖNORM-Hinweis laufen Werte über den Rand. Breiten aus Bildschirmaufnahmen geschätzt.

**Entscheidung zu 1 und 2 · umsetzen** – Die Dateneingabe hat Vorrang. Zuerst klappt die türkise Hauptnavigation ein, dann die Live-Vorschau. Die Berechnungsschritte bleiben bis 1024 px vollständig sichtbar. Karten und Felder richten sich nach dem jeweils verfügbaren Platz. Lokal umgesetzt und geprüft, siehe Messwerte in [[T052-wirtschaftlichkeit-layout-skalierung]]. Die Punkte 3 und 5 bleiben offen.

**4 · Rahmenbedingungen und Systeme** – Beide Ansichten am großen Monitor geprüft, jeweils ohne Eingaben abgebrochen. Die gespeicherten Werte sind blass. Die Schrittnavigation wird sofort beim Bearbeiten ohne Hinweis gesperrt. Bei den Betriebskosten bleiben Navigation und Vorschau sichtbar, während Systemauswahl, Speichern und Abbrechen aus dem Blick geraten. Die Systemreiter bleiben beim Bearbeiten anwählbar. Laut Code betreffen Speichern und Abbrechen alle Systeme gemeinsam.

Im Beispiel stehen für Energie 2,7 % im Vorschlagskasten, 2,00 % in den Rahmenbedingungen und 5,80 % in einzelnen Positionen. Andere Positionen zeigen nur „Standard“.

**Entscheidung zu 4 · Variante A** – Für [[T053-wirtschaftlichkeit-bedienzustaende]] und [[T054-wirtschaftlichkeit-designsystem]] bleiben Lesen und Bearbeiten getrennt. Gespeicherte Werte gut lesbar darstellen, leere optionale Angaben mit Gedankenstrich. Eingabefelder erst nach „Bearbeiten“ einblenden. Wirksame Werte und Herkunft anzeigen, individuelle Eingaben auf die übergeordnete Vorgabe zurücksetzen können. ÖNORM-Hinweise aufklappbar machen. Vor der Herkunftsanzeige die Abweichungen zwischen Vorschlägen und Rechenlogik prüfen.

Aktionsleiste und Systemreiter beim Scrollen sichtbar halten. Schrittwechsel ohne Änderungen direkt zulassen. Bei Änderungen Speichern und Weitergehen, Verwerfen oder Rückkehr zur Bearbeitung anbieten.

**4 · Lokal umgesetzt am 16.12.2026** – Die linke Navigation reicht aus. Zusätzliche Weiter- und Zurück-Schaltflächen entfallen. Im geöffneten Projekt am großen Bildschirm geprüft, dass die Spaltenüberschriften direkt unter den Systemreitern sichtbar bleiben. Details und Ergebnisvergleich in [[T053-wirtschaftlichkeit-bedienzustaende]].
