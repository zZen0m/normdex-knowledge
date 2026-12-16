# Normdex Fahrplan für Berechnungen und Lizenzen

Stand 16.12.2026 · Abgestimmte Produktplanung für österreichische Gebäudetechnikbüros und Energieberatung. Die technische Umsetzung ist ein Vorschlag. Grundlage ist eine statische Prüfung von [normdex-app auf develop](https://github.com/zZen0m/normdex-app/tree/develop). Ein Gerätetest steht aus.

## Produktvision

Normdex soll schrittweise zu einer **modularen Plattform für österreichische Energie- und Gebäudetechnikplanung** wachsen. Büros erfassen Projektdaten einmal, vergleichen Systeme und können Ergebnisse zwischen fachlich zusammengehörigen Rechnern übernehmen.

## Reihenfolge

1. [[T052-wirtschaftlichkeit-layout-skalierung]] · Eingabespalten nach verfügbarer Breite anordnen. Live-Auswertung auch auf kleinen Laptopfenstern erreichbar halten. Mit [[T056-app-ux-gemeinsam-pruefen]] am Gerät prüfen.
2. [[T057-emissionen-wirtschaftlichkeit]] · Emissionen als optionaler Schritt innerhalb der Wirtschaftlichkeitsberechnung. Jede bestehende Wirtschaftlichkeitslizenz umfasst diese Funktion.
3. [[T034-excel-export-wirtschaftlichkeitsbericht]] · Bearbeitbare Daten und Ergebnisse einschließlich optionaler Emissionsauswertung. Dieselben Daten wie im PDF verwenden.

## Weitere bestätigte Verbesserungen

Die Reihenfolge T052 → T057 → T034 bleibt bestehen. Die folgenden Aufgaben haben noch keinen festen Liefertermin.

- [[T061-interaktives-beispielprojekt]] · Energiepreis ändern, Wirkung erkennen und Beispielbericht öffnen.
- [[T040-projekt-duplizieren]] · Wiederkehrende Eingaben durch unabhängige Projektkopien sparen.
- [[T053-wirtschaftlichkeit-bedienzustaende]] und [[T041-referenzwerte-kostenkategorien-systeme]] · Herkunft, Stand und eigene Änderungen bei Vorschlagswerten sichtbar machen.
- [[T062-optionale-berechnungsstaende]] · Auf Wunsch einen Bericht mit seinem Berechnungsstand sichern.
- [[T063-hinweise-ungewoehnliche-eingaben]] · Auffällige Werte direkt am Feld erklären. Zulässige Sonderfälle bleiben möglich.

T054 (gemeinsame Bedienelemente) und T039 (Teamkommentare) bleiben separat offen.

## Emissionen in der Wirtschaftlichkeitsberechnung

Ein Projekt hat eine Wirtschaftlichkeitsberechnung mit mehreren Systemen. Der Schritt **Emissionen** übernimmt alle Systeme und die Laufzeit. System 1 ist immer die Referenz. Die Auswertung ergänzt die ÖNORM-M-7140-Ergebnisse als getrennt gekennzeichnete Zusatzanalyse. Kein eigenständiger CO₂-Rechner und keine vollständige Unternehmensbilanz.

### Eingabe und Darstellung

- Je System eine Zeile pro Energieträger mit Jahresmenge, Einheit, Emissionsfaktor, Quelle und Bezugsjahr. Für mehrere Energieträger weitere Zeilen hinzufügen. Keine Ableitung der Mengen allein aus Kosten. Jahresmengen und Faktoren bleiben über die Laufzeit konstant. Diesen Hinweis in App und Bericht zeigen.
- Energiebezogener Scope 1 umfasst eigene Brennstoffverbrennung. Scope 2 umfasst die Erzeugung eingekaufter Energie wie Strom und Fernwärme. Vorketten, Kältemittelverluste, Herstellung und Entsorgung bleiben außen vor. Keine automatische Emissionsgutschrift für Einspeisung.
- Vorschlag für die Faktorauswahl nach fachlicher Prüfung ist ein österreichischer Standardwert mit dokumentierter lokaler Alternative. Direkte und vorgelagerte Werte auseinanderhalten. Quelle, Einheit und angewandten Wert mit dem Ergebnis speichern. Änderungen am Katalog dürfen ältere Berichte nicht stillschweigend verändern.
- Ergebnis je System mit Scope 1, Scope 2, Summe pro Jahr und über die Laufzeit, Einsparung gegenüber System 1 und Kosten je vermiedener Tonne. Optionales PDF-Kapitel mit Annahmen und Quellen. Fehlende Mengen ausdrücklich markieren. Die reine Wirtschaftlichkeitsrechnung bleibt nutzbar.

### Rechenregel und Kontrollfall

Bei Mengen in kWh/Jahr und Faktoren in kg CO₂e/kWh die Produkte je System summieren und durch 1.000 teilen. Das ergibt Tonnen CO₂e pro Jahr. Vor einem Vergleich gleichen Versorgungsumfang sicherstellen.

- Vermiedene Tonnen = (Jahresemissionen System 1 − Jahresemissionen Alternative) × Laufzeit in Jahren.
- Mehrkosten in heutigen Euro = Kostenbarwert Alternative − Kostenbarwert System 1. Kosten positiv und Erlöse kostenmindernd berücksichtigen. Keine zweite Abzinsung.
- Nur bei positiver Einsparung die Mehrkosten durch die vermiedenen Tonnen teilen. Bei negativen Mehrkosten die Ersparnis je Tonne ausweisen. Bei Gleichstand oder Mehremissionen den Grund anstelle eines Quotienten anzeigen.

Beispiel mit fiktiven Daten über 20 Jahre

| System | Kostenbarwert | t CO₂e/Jahr | t CO₂e gesamt | Vermiedene t | Ergebnis |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 · Referenz | 100.000 € | 10 | 200 | – | Referenz |
| 2 | 112.000 € | 6 | 120 | 80 | 150 €/t Mehrkosten |
| 3 | 96.000 € | 6 | 120 | 80 | 50 €/t Ersparnis |
| 4 | 97.000 € | 11 | 220 | −20 | 20 t mehr |

Fachliche Grundlagen sind die [österreichischen Emissionsfaktoren des Umweltbundesamts, REP-0989](https://www.umweltbundesamt.at/fileadmin/site/publikationen/rep0989.pdf) und die [Abgrenzung der Energievorketten gemäß GHG Protocol](https://ghgprotocol.org/sites/default/files/2023-03/Scope3_Calculation_Guidance_0%5B1%5D.pdf#page=39). Die konkrete Faktorenauswahl je Energieträger bleibt fachlich zu validieren.

## Spätere eigenständige Rechner

[[T058-bedarf-weitere-rechner]] · Beide Favoriten bleiben bis zur Bedarfsprüfung offen.

| Kandidat | Eingaben | Nutzen für das bestehende Projekt |
| --- | --- | --- |
| Wärmepumpen und Heizsysteme | Wärmebedarf, Jahresarbeitszahl, Zusatzheizung | Jahresstrombedarf für Stromkosten und Emissionen. Eine eingegebene Jahresarbeitszahl ist eine Annahme der Vorplanung. |
| PV und Eigenverbrauch | Erzeugungszeitreihe, Verbrauchsprofil, später Speicher | Zeitgleich genutzter Strom, Netzbezug und Einspeisung für Kosten und Erlöse. [PVGIS](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-6/using-pvgis_en) als mögliche Erzeugungsquelle prüfen. |

Weitere Ideen für spätere Gespräche sind Heizlast zur Dimensionierung, Spitzenlast und Tarifvergleich sowie veränderliche Emissionsfaktoren. Heizleistung in kW ersetzt keinen Jahresenergiebedarf in kWh. Vor jedem Normnachweis Anwendungsbereich, Ausgabe, Rechte und Referenzfälle prüfen.

## Technischer Vorschlag

[[T059-projekt-mehrere-berechnungstypen]] · Zunächst in der bestehenden App bleiben. Pro Modul Eingabeschema, Validierung, Rechenkern, Ergebnisansicht und Export definieren. Ein gemeinsames Verzeichnis ordnet dem Typ seinen Namen, seine Route und seine Zugriffsrechte zu.

- Heute liegen Eingaben und Berichtseinstellungen am [Projekt](https://github.com/zZen0m/normdex-app/blob/develop/apps/api/app/models.py#L70-L97). Die [Bereinigung](https://github.com/zZen0m/normdex-app/blob/develop/apps/api/app/routers/economics.py#L1037-L1125) entfernt frühere Ergebnisse desselben Nutzers im Projekt ohne Typfilter. Vor dem zweiten Rechner alle Lese-, Schreib- und Löschpfade trennen.
- Für CO₂ genügt ein optionaler Datenbereich der Wirtschaftlichkeit mit stabilen System-IDs. Später je Projekt und Typ genau einen aktuellen Arbeitsstand mit eindeutiger Datenbankregel führen. Berechnungsläufe erhalten Eingaben, Ergebnisse, Schema- und Rechenkernversion. Berichte beziehen sich auf einen bestimmten Lauf. Altdaten als Wirtschaftlichkeit übernehmen und Ergebnisgleichheit vor Umstellung prüfen.
- Den Platzhalter in der [Projektansicht](https://github.com/zZen0m/normdex-app/blob/develop/apps/frontend/src/pages/ProjectDetail.tsx#L536-L583) durch eine Liste mit Typ, Status, letzter Änderung und Öffnen ersetzen. Neue Typen über „Berechnung hinzufügen“ anlegen. Vorhandene Typen direkt öffnen.
- Werte bewusst übernehmen. Beispiel: Strombedarf aus Wärmepumpenrechnung für System 2. Quelle, Stand, Wert und Einheit speichern. Bei Änderungen Differenz anzeigen und Aktualisierung bestätigen lassen. Bestehende Berichte bleiben reproduzierbar.

[[T060-modulrechte-lizenzplaetze]] · Produkte, Modulrechte und gleichzeitige Nutzung getrennt verwalten. Heute sucht [useLicenseLock](https://github.com/zZen0m/normdex-app/blob/develop/apps/frontend/src/hooks/useLicenseLock.ts#L13-L68) nach economics. Die [Abrechnung](https://github.com/zZen0m/normdex-app/blob/develop/apps/api/app/routers/licenses_v2.py) ist auf das bestehende Produkt zugeschnitten.

- economics_basic umfasst Wirtschaftlichkeit und Emissionen. Neue eigenständige Rechner einzeln buchbar machen. Ein Büro kann drei gleichzeitige Wirtschaftsplätze und einen Technikplatz buchen. Ein belegter Technikplatz blockiert keine Wirtschaftsberechnung.
- Rechte und Belegung serverseitig kontrollieren. Für die Abrechnung Organisation, Produkt und Zahlungsintervall unterscheiden. Bestehende Verträge vor Umstellung durch Vergleichstests absichern. Spätere Pakete über Zuordnungen zu Modulrechten abbilden. Preise und Paketumfang bleiben offen.
