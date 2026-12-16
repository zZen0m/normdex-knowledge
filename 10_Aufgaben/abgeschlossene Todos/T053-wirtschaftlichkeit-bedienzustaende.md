# T053 · Wirtschaftlichkeitsberechnung: Bedienzustände und Standardwerte

**Phase:** App / Wirtschaftlichkeitsberechnung / Eingabe  
**Priorität:** P2 · UX-Verbesserung  
**Status:** erledigt (lokal)
**Abgeschlossen:** 2026-12-16
**Datum:** 2026-08-08

## Ziel

Das Berechnungsformular soll beim Öffnen nicht mehr wie ein defektes, ausgegrautes Formular wirken, der Bearbeiten-Modus soll keine Sackgasse mehr sein, und Nutzer sollen erkennen können, welche Werte ÖNORM-Standard und welche individuell gesetzt sind.

## Kontext

Beim Betreten der Rahmenbedingungen ist **jedes** Feld `disabled` — Währung, Zinssatz, alle vier Preisentwicklungsraten, Textfeld, Sensitivitätsanalyse. Alle tragen `disabled:opacity-50 disabled:cursor-not-allowed`. Die Seite wirkt dadurch nicht gespeichert, sondern kaputt. Der Einstieg über „Bearbeiten" oben rechts muss erraten werden.

Sobald der Bearbeiten-Modus aktiv ist, wird zusätzlich die **gesamte linke Navigation deaktiviert** (`EconomicsForm.tsx:1478`, `disabled={isEditingGlobal}`). Wer eine Zahl ändert, sitzt fest, bis er speichert oder abbricht — ohne dass die graue Sidebar erklärt, warum.

Die Semantik „leeres Feld = ÖNORM-Standard" ist unsichtbar. `PriceRateInput` kennt keinen Default-Begriff: Beim Leeren wird `onChange(undefined)` gefeuert (`PriceRateInput.tsx:41`). Es gibt einen `placeholder`-Prop, aber `PriceRateField` übergibt ihn nie — ein leeres Feld sieht schlicht vergessen aus. Dazu existiert eine dreistufige Hierarchie (ÖNORM → Projekt → Position), die die Oberfläche an keiner Stelle abbildet.

Der ÖNORM-Infokasten kostet rund 200 px oberhalb der Falz, auf jedem Besuch, inklusive dreizeiligem Kleingedruckten.

Der Ablauf hat **keine Weiter-/Zurück-Navigation**. Das einzige „Zurück" im gesamten Formular sitzt auf einem Fehlerbildschirm (`EconomicsForm.tsx:1326`). Sechs Schritte — Projektdaten, Rahmenbedingungen, Systeme, Ergebnisse, Resümee, Export — ohne jede Vorwärtsbewegung.

## Abgleich mit der Norm — zwei Fehler im Backend

Quelle: `03_external/sharepoint-normdex/03_Product-Development/03_Normen/OENORM_M_7140_2021_01_15_de.pdf`, Abschnitt 6.3, Tabelle 4 („Zinssätze und Preisentwicklungsraten – Vorschlagswerte (informativ)").

| Wert | ÖNORM Tabelle 4 | Infokasten (`FrameworkSection.tsx:102-112`) | Backend (`economics.py`) |
|---|---|---|---|
| Kalkulatorischer Zinssatz q | **2,5 %** | 2,5 % ✓ | **5** (`:80`) ✗ |
| Preisentwicklungsrate Energiekosten | 2,7 % | 2,7 % ✓ | 2.7 (`:92`) ✓ |
| Preisentwicklungsrate Personal HKLS | 3,2 % | 3,2 % ✓ | 3.2 (`:93`) ✓ |
| Preisentwicklungsrate haustechnische Anlagenteile | 3,5 % | 3,5 % ✓ | 3.5 (`:94`) ✓ |
| Preisentwicklungsrate Entsorgungskosten | **existiert nicht** | nicht genannt | **3.0** (`:95`) ✗ |

**Fehler 1:** Der Backend-Fallback für den kalkulatorischen Zinssatz ist mit 5 doppelt so hoch wie der Normwert von 2,5. Der Infokasten im Frontend ist korrekt.

**Fehler 2:** Tabelle 4 enthält **keinen** Vorschlagswert für Entsorgungskosten — sie hat genau vier Zeilen. Der Backend-Default `pm_disposal = 3.0` ist frei gesetzt, und die Feldbeschriftung „Standardpreisentwicklungsrate für Entsorgungskosten" suggeriert einen normativen Standard, den es nicht gibt.

**Wortwahl:** Die Norm hält eine normative Festlegung ausdrücklich für „nicht zweckmäßig" und legt daher nur *informative Richtwerte* fest, die verwendet werden dürfen, „wenn keine anderen fundierten Quellen zur Verfügung stehen". Zudem verlangt sie, dass die eingesetzten Werte samt Quelle im Bericht ausgewiesen werden. Der Marker darf deshalb nicht „ÖNORM-Standard" heißen, sondern muss den informativen Charakter transportieren — etwa „Vorschlagswert (informativ)".

**Zusatzfund:** Die Feldbeschreibung „Anzahl der Jahre der Analyse (Standard: 20 Jahre)" (`FrameworkSection.tsx:155`) ist ebenfalls nicht gedeckt. Abschnitt 6.2 legt keinen Betrachtungszeitraum fest, sondern verlangt einen zur Nutzungsdauer passenden und **begründeten** Zeitraum, der im Bericht anzuführen ist.

**Lizenzhinweis am Rande:** Die vorliegende PDF-Kopie trägt im Fußbereich eine Einzelplatz-Lizenz, ausgestellt auf ein anderes Unternehmen. In `00_Allgemein/` liegen separate Normdex-Lizenznachweise (`normdex_oenorm_m7140_basic_hauptlizenz.png`, `..._zusatzlizenz.png`). Ablage im geteilten SharePoint bei Gelegenheit prüfen — nicht Teil dieser Aufgabe.

## Umsetzung

- **Lesemodus statt disabled-Optik**
  - Nicht-bearbeitete Felder in voller Textfarbe darstellen: kein `opacity-50`, kein `cursor-not-allowed`, ruhiger Hintergrund statt Eingaberahmen.
  - Wichtig: **kein globales Suchen-und-Ersetzen.** Manche Elemente sind echt deaktiviert und müssen es bleiben — etwa „+ Parameter", solange die Sensitivitätsanalyse ausgeschaltet ist (`FrameworkSection.tsx:322`). Lesemodus und deaktiviert brauchen zwei klar unterscheidbare Darstellungen.
- **Navigation während des Bearbeitens freigeben**
  - `disabled={isEditingGlobal}` in `EconomicsForm.tsx:1478` entfernen.
  - Beim Sectionwechsel mit ungespeicherten Änderungen Dialog: Speichern / Verwerfen / Bleiben. Der Dirty-Zustand ist über `formState.isDirty` von react-hook-form verfügbar.
- **Normwerte korrigieren** (zuerst, unabhängig von der Darstellung)
  - `discount_rate_pct` in `economics.py:80` von 5 auf 2,5 korrigieren.
  - `pm_disposal` (`:95`) bleibt bei 3,0 und wird als bewusst gesetzter Hauswert gekennzeichnet (z.B. „Annahme Normdex, anpassbar") und im Bericht entsprechend ausgewiesen (entschieden 2026-12-13, siehe offene Fragen). Ein normativer Vorschlagswert existiert dafür nicht.
  - Prüfen, ob bestehende Projekte den fehlerhaften Zinssatz-Fallback tatsächlich angewendet haben. Da das Frontend den Wert immer mitsendet, greift der Fallback vermutlich nie — vor der Änderung verifizieren.
- **Vorschlagswerte sichtbar machen**
  - Eine einzige Quelle für die Werte aus Tabelle 4, aus der Frontend-Anzeige und Backend-Fallback gemeinsam gespeist werden.
  - Leeres Feld zeigt den geltenden Vorschlagswert als Platzhalter.
  - Marker am Feld: **„Vorschlagswert (informativ)"** bzw. „Individuell" — nicht „ÖNORM-Standard", weil die Norm ausdrücklich keine normative Festlegung trifft.
  - Bei abweichendem Wert ein Zurücksetzen-Symbol, das das Feld leert (= zurück auf den Vorschlagswert).
  - Das Entsorgungs-Feld darf keinen Vorschlagswert-Marker bekommen, solange keine Quelle dafür benannt ist.
- **Feldbeschriftungen an die Norm angleichen**
  - „Standard: 20 Jahre" beim Betrachtungszeitraum (`:155`) entfernen oder durch den Normhinweis ersetzen: Zeitraum passend zur Nutzungsdauer wählen und im Bericht begründen (Abschnitt 6.2).
  - „Standardpreisentwicklungsrate für Entsorgungskosten" umbenennen, da kein Standard existiert.
- **ÖNORM-Infokasten einklappbar**
  - Überschrift „Standardwerte gemäß ÖNORM M 7140" bleibt als schmale Zeile sichtbar, standardmäßig geschlossen. Titel auf „Vorschlagswerte" ändern, passend zur Tabellenüberschrift der Norm.
  - Tabelle und der Hinweis zu Großgewerbe/Industrie öffnen sich auf Klick.
  - Quellenangabe ergänzen (ÖNORM M 7140:2021-01, Abschnitt 6.3, Tabelle 4), da die Norm die Nennung der Quelle im Bericht verlangt.
- **Schrittführung und Tabellen**
  - Die linke Schrittnavigation genügt. Die zusätzliche Navigation am Abschnittsende entfällt gemäß T056.
  - Systemreiter, Aktionen und Spaltenüberschriften bleiben beim Scrollen sichtbar.

## Entscheidungen und Umsetzung am 16.12.2026

- Die API definiert die Werte in `app/economic_rates.json`. Für getrennte Docker-Builds enthält das Frontend eine Kopie. Ein Test prüft die Übereinstimmung.
- Explizit gespeicherte Werte gelten auch bei gleichem Zahlenwert als individuell. Zurücksetzen entfernt den Eintrag. Positionen verwenden dann die Projektvorgabe, Projekte den informativen Vorschlag oder die Normdex-Annahme für Entsorgung.
- Das PDF nennt die Quelle geerbter Projektwerte in der Übersicht. Die einzelnen Positionen zeigen den wirksamen Satz. Die Herkunft je Position erscheint im Formular.
- Variante A trennt Ansicht und Bearbeitung. Eine Momentaufnahme für den gesamten Abschnitt ermöglicht das Verwerfen über Systemwechsel hinweg.
- Alle 13 lokal gespeicherten Berechnungen lieferten im Vorher-Nachher-Vergleich identische Ergebnisse. Die sieben Projekte mit Eingaben enthielten explizite Werte für Zins und Entsorgung. Keine Datenmigration.

## Akzeptanzkriterien

- [x] Beim Öffnen der Rahmenbedingungen ist kein Feld ausgegraut; alle Werte sind in voller Textfarbe lesbar.
- [x] Echt deaktivierte Bedienelemente sind optisch klar von schreibgeschützten Feldern unterscheidbar.
- [x] Die linke Navigation ist im Bearbeiten-Modus bedienbar.
- [x] Ein Wechsel mit ungespeicherten Änderungen führt zu einer Rückfrage; nichts geht ungefragt verloren, nichts wird ungefragt gespeichert.
- [x] Der Backend-Fallback für den kalkulatorischen Zinssatz beträgt 2,5 und stimmt damit mit ÖNORM Tabelle 4 überein.
- [x] Ein leeres Preisentwicklungs-Feld zeigt den Vorschlagswert als Platzhalter, und dieser stimmt mit dem tatsächlich angewendeten Backend-Fallback überein.
- [x] Vorschlagswert und individuell gesetzt sind am Feld unterscheidbar; die Beschriftung transportiert den informativen Charakter.
- [x] Keine Feldbeschriftung behauptet einen normativen Standard, den die ÖNORM nicht festlegt (Betrachtungszeitraum, Entsorgungsrate).
- [x] Der Infokasten ist beim Öffnen geschlossen und belegt höchstens eine Zeile.
- [x] Die linke Schrittnavigation bleibt der einzige Schrittwechsel. Systemreiter und Spaltenköpfe bleiben beim Scrollen sichtbar.
- [x] Keine Änderung an Berechnungsergebnissen bestehender Projekte.

Siehe auch: [[T052-wirtschaftlichkeit-layout-skalierung]], [[T054-wirtschaftlichkeit-designsystem]]

## Ergänzung vom 16.12.2026

Bei einem Vorschlagswert die Quelle und ihren Stand zugänglich machen. Eigene Änderungen direkt am Feld kennzeichnen. Beim Zurücksetzen erscheinen wieder Vorschlagswert und Herkunft. Die Kennzeichnung einer Änderung ist unabhängig von [[T063-hinweise-ungewoehnliche-eingaben]].
