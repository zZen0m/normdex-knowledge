# T052 · Wirtschaftlichkeitsberechnung: Layout und Skalierungsverhalten

**Phase:** App / Wirtschaftlichkeitsberechnung / Darstellung  
**Priorität:** P2 · UX-Verbesserung / Responsive  
**Status:** erledigt  
**Abgeschlossen:** 2026-12-16  
**Datum:** 2026-08-08

## Ziel

Die Eingabekarten der Wirtschaftlichkeitsberechnung sollen sich an der Breite ihrer **eigenen Spalte** ausrichten statt am Viewport. Damit verschwindet das Zusammenschieben der Felder auf normalen Laptop-Breiten, und der Layout-Sprung bei 1280 px entfällt.

## Kontext

Auf einem 1585-px-Bildschirm ist das Feld „Anzahl Dezimalstellen" derzeit **107 px breit**. Die Rechnung:

```
1585 Viewport − 64 App-Rail − 48 px-6-Padding      = 1473
1473 − 220 Sidebar − 320 KPI-Panel − 48 (2× gap-6) =  885 Mittelspalte
885 → xl:grid-cols-3 + gap-6                       =  279 pro Karte
279 → p-6                                          =  231 Karteninhalt
231 → md:grid-cols-2 + gap-4                       =  107 pro Feld
```

Ursache ist keine Stilfrage, sondern eine falsche Bezugsgröße: Tailwind-Breakpoints messen den Viewport, die Karten sitzen aber in einer Spalte, deren Breite davon entkoppelt ist. `xl:grid-cols-3` (`FrameworkSection.tsx:129`) feuert bei 1280 px Viewport — dort hat die Mittelspalte nur rund 600 px. Die Karten erfahren nie, wie eng sie tatsächlich stehen.

Zweiter Effekt: Das KPI-Panel ist `hidden xl:block` (`EconomicsForm.tsx:2704`). Einen Pixel unter 1280 px verschwindet es ersatzlos, wodurch die Mittelspalte von 666 px auf 995 px springt — die Seite wird beim Schmalerziehen an dieser Stelle sprunghaft *besser*. Der eingeklappte 4-rem-Zustand des Panels ist bereits gebaut (`LiveKpiPanel.tsx:50-80`), wird aber nie automatisch ausgelöst.

Zur Datenlage: Für `app.normdex.at` existieren keine Nutzungszahlen. Plausible trackt ausschließlich die Landingpage `normdex.at`; `apps/frontend/index.html` enthält kein Tracking-Script, und die dortige CSP würde `analytics.normdex.at` ohnehin blockieren. Eine eigene Instrumentierung wurde bewusst verworfen. Das ist vertretbar, weil Container Queries stufenlos arbeiten und deshalb keinen konkreten px-Schwellwert benötigen.

## Ursprünglicher Umsetzungsvorschlag

- **Container Queries einführen**
  - `@tailwindcss/container-queries` installieren (Tailwind 3.3.5 braucht das Plugin; ab Tailwind 4 nativ) und in `tailwind.config.ts` registrieren.
  - Die Mittelspalte in `EconomicsForm.tsx:1483` als `@container` markieren.
  - In `FrameworkSection.tsx:129` `lg:/xl:`-Präfixe durch Container-Varianten ersetzen. Richtwerte: 3 Karten ab ~1100 px Spaltenbreite, 2 ab ~700 px, darunter gestapelt.
  - Ebenso die kartierten Innenraster (`:152`, `:178`, `:255`) auf Container-Varianten umstellen — sie leiden am selben Fehler.
- **Kartenraster asymmetrisch nach Inhaltsbedarf**
  - Zwölfspaltiges Raster statt gleicher Drittel. „Finanzen" hat die kürzesten Beschriftungen (Währung, USt-Satz) und darf schmal bleiben; „Allgemeines" (600-Zeichen-Textfeld) und „Preisentwicklungsraten" (sehr lange Feldnamen wie „Standardpreisentwicklungsrate für haustechnische Anlagenteile") bekommen mehr Breite.
  - Damit entfällt auch der leere Boden der Allgemeines-Karte, den `flex-1` + `h-full` derzeit erzeugt.
- **KPI-Panel progressiv verdichten statt ausblenden**
  - `hidden xl:block` entfernen. Bei knappem Platz klappt das Panel automatisch auf die vorhandene 4-rem-Leiste ein, statt zu verschwinden.
  - **Manuelle Entscheidung gewinnt:** `LIVE_PREVIEW_COLLAPSED_STORAGE_KEY` muss drei Zustände unterscheiden — Schlüssel nicht vorhanden = nie angefasst, hier greift die automatische Breitenlogik; Schlüssel gesetzt = Nutzerwunsch, bleibt unangetastet. Derzeit wird nur `"1"`/`"0"` gespeichert (`EconomicsForm.tsx:1440-1448`), der Zustand „nie angefasst" fehlt.
- **Unter 1024 px**
  - Arbeitsannahme: lesbar und bedienbar, kein Feinschliff. Kein Touch-Optimierungsaufwand.
  - Linke Navigation wird zum kompakten Schrittwähler oben statt zum vollbreiten Block über dem Inhalt.
  - KPI-Panel über Schaltfläche als Overlay erreichbar.

## Geklärte Fragen

- [x] Ab welcher Spaltenbreite genau soll von 3 auf 2 Karten gewechselt werden? Richtwerte oben sind aus dem Inhalt abgeleitet, nicht gemessen — am realen Aufbau nachjustieren.
- [x] Soll die 220-px-Navigation bei knappem Platz ebenfalls auf eine Icon-Leiste schrumpfen, oder bleibt sie bis 1024 px in voller Breite?

## Akzeptanzkriterien

- [x] Kein Eingabefeld der Rahmenbedingungen ist bei 1366 px Viewport schmaler als 180 px.
- [x] Beim stufenlosen Schmalerziehen von 1920 auf 1024 px gibt es keine Stelle, an der das Layout durch Wegfall eines Elements breiter wird.
- [x] Das KPI-Panel bleibt zwischen 1024 und 1280 px erreichbar (mindestens als eingeklappte Leiste).
- [x] Wer das Panel manuell aufklappt, behält es aufgeklappt, auch wenn die Breite darunter fällt.
- [x] Beschriftungen der Preisentwicklungsraten brechen bei 1585 px auf höchstens zwei Zeilen um.
- [x] Unter 1024 px ist die Seite ohne horizontales Scrollen bedienbar.
- [x] Keine Änderung an Berechnungslogik oder gespeicherten Daten.

## Planung vom 16.12.2026

Erste Priorität vor [[T057-emissionen-wirtschaftlichkeit]]. Formularbreite und erreichbare Live-Auswertung gemeinsam prüfen. Die Bedienzustände aus T053 bleiben ein separates Arbeitspaket. Siehe [[Normdex Fahrplan für Berechnungen und Lizenzen]].

## Abschluss am 16.12.2026

Gemeinsam in [[T056-app-ux-gemeinsam-pruefen]] entschieden und lokal auf develop umgesetzt. Im selben Projekt hatte eine Verbreiterung des Chrome-Fensters von 1280 auf 1284 px das Formular von etwa 683 auf 343 px verkleinert.

- Native CSS-Container-Queries steuern die Karten ohne zusätzliches Tailwind-Plugin. Ab 700 px Formularbreite stehen zwei Karten nebeneinander, ab 1140 px drei im Verhältnis 4 zu 3 zu 5. „Finanzen“ teilt seine Felder erst ab 424 px Innenbreite in zwei Spalten. Auch ÖNORM-Hinweise und Sensitivitätsanalyse reagieren auf den verfügbaren Platz.
- In der Berechnung klappt die Hauptnavigation unter 1856 CSS-Pixeln auf 72 px ein. Die Berechnungsnavigation bleibt bis einschließlich 1024 px vollständig sichtbar. Unter 1568 px wird die Vorschau zur 64 px breiten Leiste. Flexible Außenabstände gleichen die automatische Umstellung aus. Eine manuelle Vorschauwahl bleibt gespeichert und hat Vorrang.
- Unter 1024 px stehen Schrittwähler und Vorschau-Dialog zur Verfügung. Beim Wechsel zurück zur Desktopansicht gilt wieder die gespeicherte Wahl.
- Frontend-Build und alle 57 Tests erfolgreich, darunter vier neue Regressionstests. Berechnungslogik, Projektdaten und Datenbankschema blieben bei T052 unverändert.

### Browserprüfung mit Beispieldaten

Die Rahmenbedingungen wurden bei 20 Breiten von 320 bis 2560 CSS-Pixeln mit simuliertem Platz für Hauptnavigation und Scrollleiste geprüft. Kein horizontaler Seitenüberlauf. Die Messwerte beziehen sich auf die automatische Einstellung.

| Fensterbreite | Beobachtung |
| --- | --- |
| 768 px | Schrittwähler und Vorschau-Dialog bedienbar |
| 1024 bis 1280 px | Vorschau als Leiste erreichbar |
| 1280 / 1284 px | Formular 813 / 817 px breit, jeweils zwei Karten oben |
| 1366 px | Schmalstes Eingabefeld 180 px, USt-Modus vollständig lesbar |
| 1567 / 1568 px | Formular jeweils 845 px breit |
| 1585 px | Preisraten-Beschriftungen maximal zweizeilig |
| 1855 / 1856 px | Formular jeweils 917 px breit |
| 2560 px | Drei Karten nebeneinander |

Manuell geöffnete Vorschau bei 1024 px und nach erneutem Laden bei 1280 px geprüft. Der physische Laptopvergleich der Schriftwirkung bleibt bei T056, Punkt 3.
