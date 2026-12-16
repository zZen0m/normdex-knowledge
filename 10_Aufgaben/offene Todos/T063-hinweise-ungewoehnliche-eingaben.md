# T063 · Ungewöhnliche Eingaben direkt kennzeichnen

**Bereich:** App / Eingabe  
**Status:** offen  
**Datum:** 2026-12-16

## Ziel

Fachlich mögliche, aber auffällige Werte direkt am Feld zur Prüfung anbieten. Ein leerer Pflichtwert gehört zur bestehenden Eingabevalidierung.

## Akzeptanzkriterien

- [ ] Bestehende Pflichtfeld- und Fehlerprüfungen sichten. Fehlende oder ungültige Werte lösen keinen zusätzlichen Ausreißerhinweis aus.
- [ ] Nur bei nachvollziehbarer Vergleichsgrundlage einen Hinweis anzeigen. Einheit, Anwendungsfall und Quelle der Vergleichsspanne dokumentieren. Eine Abweichung vom Standard allein reicht nicht aus.
- [ ] Beispieltext am Feld „Ungewöhnlich hoher Wert. Bitte Einheit und Dezimalstelle prüfen.“ Die Begründung ist einsehbar.
- [ ] Ein zulässiger Wert bleibt unverändert. Speichern, Berechnen und Exportieren bleiben möglich. Der Hinweis verschwindet nach Korrektur.
- [ ] Grenzwerte, bewusste Sonderfälle, fehlende Vergleichsdaten und ungültige Eingaben getrennt testen.

## Notizen / Fortschritt

Hinweise optisch von Fehlern und der Kennzeichnung eigener Werte in [[T053-wirtschaftlichkeit-bedienzustaende]] unterscheiden. Geeignete Quellen aus [[T041-referenzwerte-kostenkategorien-systeme]] prüfen.

[[Normdex Fahrplan für Berechnungen und Lizenzen]]
