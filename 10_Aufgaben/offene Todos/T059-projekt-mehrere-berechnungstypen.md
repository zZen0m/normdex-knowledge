# T059 · Mehrere Berechnungstypen pro Projekt

**Bereich:** App / Architektur  
**Status:** offen  
**Datum:** 2026-12-16

## Ziel

Vor Einführung des ersten eigenständigen Zusatzrechners Projektdaten trennen. T057 benötigt dafür keinen eigenen Berechnungstyp.

## Akzeptanzkriterien

- [ ] Pro Projekt und Typ genau einen Arbeitsstand zulassen. Versionierte Ergebnisse und Berichtseinstellungen zuordnen. Bestehende Eingaben samt System-IDs verlustfrei übernehmen und Zahlen mit Referenzfällen vergleichen.
- [ ] Speichern, Laden und Bereinigen typbezogen testen, auch ohne Projekt und mit mehreren Teammitgliedern. Parallelbearbeitung vor Überschreiben schützen.
- [ ] Projektübersicht mit Status, Aktualität und Modulzugriff. Bestehende Links erhalten. Übernahme mit Quelle, Version, Einheit und expliziter Aktualisierung testen.
- [ ] T040 beim Kopieren berücksichtigen. Keine Verweise auf veränderliche Daten des Originals übernehmen.

## Notizen / Fortschritt

Planungsgrundlage vom 16.12.2026 · [[Normdex Fahrplan für Berechnungen und Lizenzen]]

## Ergänzung vom 16.12.2026

Die Sicherung früherer Berechnungsstände ist optional. [[T062-optionale-berechnungsstaende]] beschreibt die Nutzerfunktion. Technische Versionsangaben für Rechenkern und Datenformat bleiben davon unabhängig.
