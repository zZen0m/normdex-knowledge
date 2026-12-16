# T062 · Berechnungsstände optional sichern

**Bereich:** App / Berichte  
**Status:** offen  
**Datum:** 2026-12-16

## Ziel

Ein Büro kann einen abgegebenen Bericht auch nach Änderungen am Projekt nachvollziehen. Pro Berechnungstyp bleibt es bei einem laufenden Arbeitsstand.

## Akzeptanzkriterien

- [ ] Vorschlag für die Bedienung ist „Stand sichern“ mit optionalem Namen, etwa „Einreichung“. Ohne Sicherung ist der normale Ablauf unverändert.
- [ ] Ein gesicherter Stand enthält Eingaben, Ergebnisse, Systemreihenfolge, verwendete Faktoren und Quellen, Rechenkernversion sowie die für den Bericht verwendeten Stammdaten und Einstellungen.
- [ ] Änderungen an Projekt oder Faktoren und die Bereinigung temporärer Läufe lassen gesicherte Stände unverändert. Ein Test vergleicht den früheren Bericht nach einer Neuberechnung mit dem gesicherten Stand.
- [ ] Das Öffnen eines früheren Stands überschreibt den aktuellen Arbeitsstand nicht.

## Notizen / Fortschritt

Mit [[T059-projekt-mehrere-berechnungstypen]] abstimmen. Optional ist die Sicherung durch den Nutzer. Ob zusätzlich die ursprüngliche PDF-Datei archiviert wird, bleibt offen.

[[Normdex Fahrplan für Berechnungen und Lizenzen]]
