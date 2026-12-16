# T056 · Normdex-App gemeinsam am PC prüfen

**Bereich:** App / UX-Review  
**Status:** offen  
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

Die Reihenfolge ist geklärt. Zuerst T052, dann T057, danach T034. Der Vergleich am Laptop und großen Bildschirm steht noch aus. Bei den Rahmenbedingungen sind Speichern und Abbrechen im Code vorhanden. Sichtbarkeit beim Scrollen und Verständlichkeit der Navigationssperre prüfen. Siehe [[Normdex Fahrplan für Berechnungen und Lizenzen]].

## Ergänzung vom 16.12.2026

Das interaktive Beispielprojekt aus Punkt 5 ist als eigene Aufgabe [[T061-interaktives-beispielprojekt]] aufgenommen. Der konkrete Einstieg bleibt zu prüfen.
