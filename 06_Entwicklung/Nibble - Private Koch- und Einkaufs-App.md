# Nibble – private Koch- und Einkaufs-App

Stand: 29. November 2026.

Nibble ist eine eigenständige private Anwendung für Andreas und seine Partnerin. Sie verwendet die vorhandene VPS-/Traefik-Infrastruktur, ist aber von Normdex-Code, Datenbanken, Sitzungen und Secrets getrennt.

- Adresse: `https://nibble.a-gruber.at`
- Privates Repository: `https://github.com/zZen0m/nibble`
- Entwicklungscheckout dieser Einrichtung: `/home/deploy/Documents/Codex/2026-11-29/files-mentioned-by-the-user-kochapp/work/nibble`
- Produktionscheckout: `/opt/repos/nibble`, Branch `main`
- Stack-Konfiguration: `/opt/stacks/nibble/.env`, Modus 600
- `.env` im Produktionscheckout ist ein ignorierter Symlink zur Stack-Konfiguration.
- Stack-Name: `nibble`
- Eigene Volumes: `nibble_database`, `nibble_media`
- Eigenes internes Netzwerk: `nibble_internal`; nur der Webcontainer liegt zusätzlich in `proxy`.
- Traefik: Router `nibble`, Host `nibble.a-gruber.at`, EntryPoint `websecure`, Zertifikatsresolver `le`.
- Web/API/Datenbank haben in Produktion keine veröffentlichten Hostports. Das Routing erfolgt über Traefik zum Webcontainer.

## Funktionen / Abgrenzung

Zwei individuelle Konten, gemeinsame Rezepte mit strukturierten Zutaten und Mengen, Bilder und optionale manuelle Nährwerte, Wochenplan mit mehrtägigen Kochvorgängen, gemeinsame Echtzeit-Einkaufslisten. Einkauf wird erst nach Zutatenprüfung bestätigt. Rezept- und Planänderungen verändern bereits übernommene Einkaufszutaten nicht. Installierbare PWA mit Nunito und Creme-/Terrakotta-Design. Kein öffentlicher Registrierungsweg.

Die erste Version benötigt Internet. Offline-Modus, Mealie-/Excel-Import, KI-Linkimport, iCal, Alexa, MyFitnessPal und native Apps sind zurückgestellt. Mealie bleibt unverändert bestehen.

## Erstzugang

Zwei einmalige Einladungen liegen nach der Einrichtung ausschließlich in `/opt/stacks/nibble/invitations.txt` (Modus 600), gelten sieben Tage und werden nach Verwendung ungültig. Nutzer setzen darüber selbst ihren Benutzernamen und ihr Passwort. Keine Einladungslinks, Passwörter oder Tokens ins Vault oder Git übernehmen. Nach Einrichtung beider Konten kann die Datei gelöscht werden.

## Betrieb

Im Produktionscheckout:

```sh
./deploy/compose.sh ps
./deploy/compose.sh logs --tail 100 api
./deploy/compose.sh exec -T backup /bin/sh /backup.sh
```

Versionsverwaltung: Entwicklungsstand auf `develop`, getesteter Stand auf `dev-server`, freigegebener Stand auf `main`. Produktionscheckout sauber halten. `deploy/update.sh` erstellt eine Sicherung, zieht `main`, baut Images, stoppt API/Web für die Migration und startet den Stack mit Healthchecks. Datenbankmigrationen sind mit Alembic versioniert.

Ein API-Prozess verteilt Änderungen über SSE. Für mehrere API-Prozesse wäre ein gemeinsamer Event-Broker erforderlich. Die App lädt nach Wiederverbindung, bei Rückkehr in den Vordergrund und zusätzlich alle 30 Sekunden nach. Revisionsprüfungen verhindern stilles Überschreiben gleichzeitiger Bearbeitungen.

## Sicherung

Eigener Backupcontainer mit PostgreSQL-Tools. Täglich PostgreSQL-Dump im Custom-Format und Bildarchiv nach `/opt/stacks/nibble/backups`. Vollständige Sicherungen besitzen eine `complete`-Datei; Aufbewahrung 14 Tage. Verzeichnis gehört UID/GID 70 aus `postgres:16-alpine`, Modus 700. Nach einem Fehler erneuter Versuch nach fünf Minuten.

Die Sicherung ist derzeit lokal auf demselben VPS. Externe Sicherung ist noch offen. Bestehende Normdex-SharePoint-Zugangsdaten wurden nicht übernommen. Konfigurationssecrets und Einladungsklartexte müssen separat sicher verwahrt werden.

### Bildspeicher: Initialisierung durch Backup verhindern

Das Bildvolume muss im Backup-Service mit `volume.nocopy: true` eingebunden sein. Das PostgreSQL-Alpine-Image enthält bereits ein `/media`-Verzeichnis mit Root-Berechtigungen und Unterordnern. Ohne diese Option kann Docker diesen Inhalt beim ersten Backup-Start in das noch leere Nibble-Volume kopieren; die API mit UID 10001 kann dann keine Bilder speichern. Dies wurde beim ersten Rezeptimport erkannt und korrigiert.

Für eine bereits betroffene Installation nach einer Sicherung: `docker exec --user 0 nibble-api-1 chown 10001:10001 /data/media`. Den Backup-Service mit der korrigierten Konfiguration neu erstellen. Die API unterscheidet nun ungültige Bilddateien (422) von Schreibfehlern im Bildspeicher (503). Regressionstests prüfen den Start des Backup-Containers vor der API an einem eigenen temporären Volume sowie erfolgreiche/ungültige Uploads und einen simulierten Speicherausfall. Mealie wurde dabei ausschließlich gelesen; die bestehenden Konten bleiben unverändert.

## Prüfung

Getrenntes Compose-Projekt `nibble-test`, eigene Datenbank/Volumes und eigene Testkonten. API-Integration sowie vier Chromium-Browsertests für mobile und Desktopbreiten, zwei Sitzungen, Echtzeitliste, Rezeptanlage mit Foto, Planung, Zutatenprüfung, Portionsprüfung und Rückgängig bestanden. Dump in eine separate Testdatenbank wiederhergestellt; Bilder entpackt und byteweise mit Originalen verglichen. Abhängigkeiten geprüft, keine bekannten Schwachstellen zum Zeitpunkt der Abnahme. Physische Android-/iPhone-Geräte noch nicht geprüft.

Die vollständigen Produktregeln, Prüfergebnisse und Betriebsanleitung liegen im Nibble-Repository unter `docs/` und `README.md`.
