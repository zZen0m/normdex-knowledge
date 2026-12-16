# Repo-Audit - Landingpage - 2026-12-09

## 1. Geprüfter Stand

- Repository: `D:\Normdex\01_repos\normdex-landingpage`
- Branch: `develop`
- Commit: `c673dee`
- Version: `0.0.5`; letzter Tag: `v0.0.5`
- Audit-Datum: 2026-12-09
- Vorheriger Repo-Audit: 2026-06-28; SEO-Spezialbericht vom 2026-07-10 zusätzlich gelesen.
- Speicherort: diese Datei im Vault, Bereich Landingpage.

## 2. Audit-Abdeckung

Statische Prüfung von Startseite, Hero, Berichtsvorschau, Preisbereich, Kontakt und Newsletter, Consent-Komponenten, Routing/Layout, SEO-Komponenten, Sitemap, Nginx- und Build-Konfiguration. Vergleich der lokalen Branches main und develop. Vorbericht-Findings anhand aktueller Quellen und vorhandener Prüfungen erneut eingeordnet.

Validierung: 5 Testdateien mit 26 Tests erfolgreich; ESLint erfolgreich; TypeScript-App-Prüfung erfolgreich. Produktionsbuild und Prerender-Prüfung aller 14 Routen im unmittelbar vorangegangenen Arbeitsschritt auf demselben Commit erfolgreich. Neue PDF und sechs gerenderte Vorschaubilder dort visuell geprüft und bytegleich im Build bestätigt.

Kein Browserlauf für mobile Ansichten, kein Lighthouse, keine Formularübermittlung, kein Checkout, kein VPS- oder Search-Console-Zugriff. Daher kein vollständiger visueller oder produktiver Freigabetest.

## 3. Fortschritt seit letztem Audit

Die acht im Vorbericht vom 2026-06-28 nachträglich als behoben markierten Findings bleiben für ihren damaligen Umfang behoben:

1. Routenspezifische Social-/Canonical-/JSON-LD-Metadaten: zentrale Seo-Komponente und SSG vorhanden; Prerender-Prüfung bestanden.
2. H1 der Funktionsseite: vorhanden, Test vorhanden.
3. SEO-Textlängen: zentrale Metadaten und bestehende Tests erfolgreich. Tatsächliche Suchmaschinen-Snippets nicht geprüft.
4. Du-Ansprache in den dort beanstandeten Marketing-CTAs: weiterhin vorhanden. Die formelle Ansprache in rechtlichen/sonstigen Texten wurde nicht pauschal als Regression gewertet.
5. 404: noindex in NotFound sowie echter Nginx-404-Fallback vorhanden. Live-Antwort nicht geprüft.
6. Sitemap-lastmod: vorhanden; einzelne inzwischen veraltete Daten werden unten als neues Problem erfasst.
7. TypeScript-Strictness: strict und noImplicitAny aktiv; Prüfung bestanden.
8. Automatisierte Tests: vorhanden, inzwischen 26 erfolgreich.

Das historische Hero-Mock-Thema ist durch die Umstellung des öffentlichen Berichts wieder relevant geworden; die konkreten neuen Widersprüche sind unten dokumentiert.

## 4. Confidence

Hoch für belegte Code- und Branch-Differenzen, mittel für die gesamte Release-Bewertung. Mobile Lesbarkeit, Netzwerk-/Trackingverhalten und externe Geschäftsprozesse sind ohne Browser- und Live-Prüfung offen.

## 5. Kurzfazit

Die technische Grundlage ist stabil: Build, SSG, Tests, Lint und Typprüfung bestehen. Der korrigierte Beispielbericht und die Wasserzeichen-Vorschauen sind im Repository vorhanden. Vor der Veröffentlichung lohnen sich vor allem konsistente Beispieldaten, eine klare Darstellung der Testbedingungen und die Reparatur eines Consent-Zustandsfehlers auf der Kontaktseite. Zusätzlich muss der Release die Änderungen beider Branches erhalten. Ein umfassender Umbau der Seitenstruktur ist dafür nicht nötig.

## 6. Wichtigste Findings

1. Hoch: main enthält Änderungen, die develop fehlen; Release-Stand vor Deployment zusammenführen.
2. Mittel: Hero zeigt ein anderes Beispiel als der öffentliche Bericht.
3. Mittel: Kontaktformular reagiert auf erstmalige Cookie-Zustimmung nicht unmittelbar.
4. Mittel: Testphasen-Versprechen ist im Hero/Preiseinstieg allgemeiner als die detaillierten Bedingungen.
5. Niedrig: Änderungsdaten von Startseite und Beispiel-PDF in der Sitemap veraltet.
6. Niedrig: kleinere Vorschaudateien als optionale Performance-Verbesserung.

## 7. Detaillierte Findings je Punkt

### Finding 1 - Abweichender Release-Stand auf main und develop

- Kategorie: Risk
- Priorität: hoch
- Verifizierungsstatus: statisch verifiziert
- Kontinuität: neu
- Pfade: Git-Historie; `src/components/GoogleAnalytics.tsx`, `src/components/NewsletterForm.tsx`, `src/pages/Pricing.tsx`, `src/pages/OenormM7140.tsx`, SEO-Metadaten.
- Evidenz: `git log develop..main` enthält unter anderem `bbaa208` (GA4-Conversions) und `cb2afe7` (ÖNORM-Inhalte). Ein Dateivergleich bestätigt inhaltliche Unterschiede. Entwickelt wird aktuell auf c673dee.
- Problem/Impact: Ein direkt aus develop gebauter Ersatz für Produktion könnte bereits auf main vorhandene Funktionen und Inhalte zurücknehmen. Das ist ein Release-Risiko, kein bereits nachgewiesener Live-Ausfall.
- Empfehlung: Vor Deployment die main-Änderungen in den Release-Stand integrieren und Konflikte gezielt prüfen. Das Report-Commit erhalten. Noch nichts gemergt oder veröffentlicht.

### Finding 2 - Hero und Bericht zeigen unterschiedliche Rechenbeispiele

- Kategorie: Improvement
- Priorität: mittel
- Verifizierungsstatus: statisch verifiziert
- Kontinuität: neu; historisch verwandtes Mock-Daten-Thema
- Pfade: `src/lib/report-preview-data.ts`, `src/components/HeroAppMock.tsx:65`, öffentliche Beispiel-PDF.
- Evidenz: Hero verwendet Wärmepumpe, Gas und Pellets, Millionenbeträge und 20 Jahre. PDF verwendet Wärmepumpe, Wärmepumpe mit PV und Gas, 30 Jahre und Gesamtkosten von 175.655,01 €, 134.715,66 € und 182.074,93 €.
- Problem/Impact: Zwei unterschiedliche Beispiele sind fachlich möglich, werden aber nicht klar voneinander abgegrenzt. Der vermeintliche Zusammenhang zur Berichtsvorschau erschwert das Nachvollziehen.
- Empfehlung: Hero auf die drei Systeme, Kostengruppen und 30 Jahre des PDFs umstellen, einschließlich Sieger, Achsenskalierung und Ersparnis-Badge. Alternativ ausdrücklich als separates Beispiel kennzeichnen.

### Finding 3 - Kontaktformular bleibt nach erstmaliger Zustimmung gesperrt

- Kategorie: Bug
- Priorität: mittel
- Verifizierungsstatus: statisch verifiziert
- Kontinuität: neu
- Pfade: `src/pages/Contact.tsx:35`, `src/components/CookieConsent.tsx`.
- Evidenz: hasFunctionalConsent wird nur einmal beim Mount aus localStorage gelesen. CookieConsent sendet bei Änderung cookie-consent-updated; Contact hört nicht darauf. Der Formularbaum hängt von hasFunctionalConsent ab.
- Problem/Impact: Wer direkt auf Kontakt landet und dort erstmals alle Cookies akzeptiert, sieht das Formular im bestehenden Komponentenbaum weiterhin nicht, bis ein Neuladen oder erneutes Mounten erfolgt. Potenzielle Anfrageabbrüche. Der Link zur gesonderten Einstellungsseite kann durch Remount funktionieren und ist nicht der beanstandete Ablauf.
- Empfehlung: Consent-Zustand beim selben Ereignis wie Analytics aktualisieren, JSON robust parsen und Verhalten mit einem gezielten Interaktionstest absichern. Formular nicht probeweise an einen echten Empfänger senden.

### Finding 4 - Testbedingungen nicht durchgehend gleich präzise

- Kategorie: Improvement
- Priorität: mittel
- Verifizierungsstatus: statisch verifiziert
- Kontinuität: neu
- Pfade: `src/components/Hero.tsx:98`, `src/components/CTA.tsx`, `src/pages/Pricing.tsx:58`, `src/pages/Pricing.tsx:100`.
- Evidenz: Hero spricht allgemein vom Erstkauf einer Lizenz; Preiseinstieg verspricht 14 Tage kostenlos. Erst Details/FAQ erklären: einzelne Erstlizenz mit Zahlungsmittel, bei mehreren Lizenzen stattdessen 24,50 € Erstbestellungsrabatt auf die Hauptlizenz.
- Problem/Impact: Besucher können einen kostenlosen Teamtest erwarten und erst später die abweichenden Bedingungen verstehen.
- Empfehlung: Direkt am primären CTA kurz „14 Tage kostenlos bei deiner ersten Einzellizenz“ und Zahlungsmittelhinweis nennen; Teamvorteil separat, konsistent erklären. Keine neue Kondition erfinden und kein Rechtsgutachten ableiten.

### Finding 5 - Sitemap-Änderungsdatum passt nicht zum neuen Bericht

- Kategorie: Improvement
- Priorität: niedrig
- Verifizierungsstatus: statisch verifiziert
- Kontinuität: neu
- Pfad: `public/sitemap.xml:5`, `public/sitemap.xml:59`.
- Evidenz: Startseite lastmod 2026-07-10, PDF lastmod 2026-07-24 trotz Report-Update am 2026-12-09.
- Impact: Unpräzises Änderungssignal; kein Beleg für einen konkreten Rankingverlust.
- Empfehlung: Die tatsächlich geänderten URLs auf 2026-12-09 aktualisieren; unveränderte Seiten nicht pauschal neu datieren.

### Finding 6 - Vorschaubilder optional komprimieren

- Kategorie: Optimization
- Priorität: niedrig
- Verifizierungsstatus: statisch verifiziert
- Kontinuität: neu
- Pfade: `public/report-preview/seite-1.png` bis `seite-6.png`, `src/components/ReportPreview.tsx`.
- Evidenz: PNGs zusammen 1.230.740 Bytes. Probeweise WebP-Konvertierung in Arbeitsspeicher mit Qualität 85 ergibt 484.776 Bytes, rund 61 % weniger. Lazy Loading ist bereits vorhanden.
- Impact: Weniger Übertragung bei Besuch der Berichtsvorschau; keine gemessene Verbesserung der Core Web Vitals behauptet.
- Empfehlung: Responsive WebP-Thumbnails prüfen und Originalauflösung für die Lightbox behalten. Vor Austausch kleine Tabellen und Wasserzeichen visuell kontrollieren.

## 8. Quick Wins

Hero-Beispiel angleichen, Consent-Listener ergänzen, Testbedingungen am CTA präzisieren, lastmod für die zwei geänderten URLs korrigieren. Keine Sektionen ergänzen oder entfernen.

## 9. Strategische Empfehlungen

Einen freigegebenen Beispieldatensatz als gemeinsame Quelle für Hero und Report nutzen. Releases aus einem zusammengeführten, geprüften Branch-Stand erstellen. Einen kurzen Browser-Releasecheck für mobile Navigation, Consent, Formularfreischaltung und Checkout-Weiterleitung etablieren.

## 10. Empfohlene nächste Aktion

Vor Veröffentlichung die vier priorisierten Punkte Release-Abgleich, Hero-Konsistenz, Kontakt-Consent und Testbedingungen beheben.

## 11. Offene Unsicherheiten / Punkte zur manuellen Prüfung

Mobile Layouts bei 360/390 px, horizontales Scrollen und Lesbarkeit der Lightbox; tatsächliche reCAPTCHA-/Kontakt-/Newsletter-Antworten; Checkout mit einer und mehreren Lizenzen; GA4-Konfiguration und Conversion-Deduplizierung nach Zusammenführung; Produktionscache, Redirects und 404-Antworten; aktuelle SEO-Leistung. Keine Live-Formulare oder E-Mails ausgelöst. Keine LP-Dateien in diesem Audit geändert.

## Umsetzungsnachtrag 2026-12-09

Auf Nutzeranweisung in folgender Reihenfolge auf develop umgesetzt und lokal committed:

1. `6b440c1`: main konfliktfrei nach develop integriert. main ist jetzt Vorfahr von develop; GA4- und Inhaltsänderungen sowie der neue Bericht sind erhalten.
2. `f5bf115`: Kontaktformular synchronisiert funktionale Zustimmung und Widerruf unmittelbar, einschließlich Änderungen aus anderem Tab und ungültigem gespeicherten JSON. Drei Regressionstests bestanden. Im lokalen Browser Formularfreigabe nach Zustimmung ohne Neuladen bestätigt; keine Nachricht versendet.
3. `18a4c61`: Hero nutzt Berichtstabelle 3.1 mit 30 Jahren, WP, WP mit PV und Gas sowie passender Skalierung, Sieger und Ersparnis 47.359,27 € gegenüber Gas. Bestehende Datentests auf das aktuelle PDF angepasst.
4. `65386b4`: lastmod für Startseite und Beispiel-PDF aktualisiert. WebP-Kacheln mit 720 px Breite hinzugefügt; hochauflösende PNGs bleiben für Lightbox und Fallback verfügbar. WebP-Dateien zusammen 280.172 Bytes statt 1.230.740 Bytes PNG, rund 77,2 % weniger Übertragung für die Kacheln. Browser bestätigt geladenes WebP und funktionierende PNG-Lightbox.

Die vorgeschlagene Präzisierung der Testangebots-Texte wurde vom Nutzer ausdrücklich ausgeschlossen und nicht umgesetzt. Hero/CTA/Pricing sind bezüglich dieser Texte unverändert gegenüber main.

Verifikation: 29 Tests in 6 Dateien bestanden, TypeScript bestanden, ESLint ohne Fehler (eine aus main übernommene Fast-Refresh-Warnung in GoogleAnalytics), Produktionsbuild und alle 14 Prerender-Prüfungen erfolgreich. Desktop-Hero und mobile Startseite/Berichtsvorschau mit 390 px Browserbreite geprüft; Dokumentbreite entspricht Viewport-Inhaltsbreite, kein horizontaler Überlauf. Funktionale Cookies im temporären Testbrowser erlaubt, Analytics nicht erlaubt. VPS, Checkout und E-Mail-Versand nicht betätigt. Arbeitsverzeichnis nach Commit sauber; nicht gepusht oder deployed.
