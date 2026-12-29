---
modul: atrion_settings
version: 20.0.1.0.0
quelle: 65ef1558
description: "Die Einstellungen von atrion: eine Liste mit Standardwert, Wert für die ganze Instanz und, wo vorgesehen, einem eigenen Wert je Mandat."
---

# Einstellungen

Die fachlichen Einstellungen von atrion stehen in einer Liste, zum Beispiel die Nummernvergabe und der Link zur Datenschutzerklärung.

## Zweck

Jede Einstellung hat einen Namen, eine Beschreibung und einen Wert. Der Wert gilt für die ganze Instanz. Bei einigen Einstellungen darf ein Mandat einen eigenen Wert haben. Es gilt immer der erste, den es gibt:

1. der eigene Wert des Mandats,
2. der Wert der Instanz,
3. der Standardwert.

Technische Einstellungen von Odoo und Zugangsdaten stehen nicht hier.

## Installation

Die Einstellungen kommen mit [atrion](atrion.md), du installierst sie nicht einzeln. Jede App bringt ihre eigenen Einstellungen mit; installierst du eine App, stehen sie in der Liste. Der Hosting-Partner kann beim Einrichten erste Werte mitgeben (`ATRION_SETTINGS`). Nummern der Nummernvergabe und Werte, die schon gesetzt sind, ändert er damit nicht.

## Funktionen

| Funktion | Wo |
|---|---|
| Einstellungen ansehen und suchen, auch nach Beschreibung oder Schlüssel | **Verwaltung › Einstellungen** |
| Nur Einstellungen mit eigenem Wert zeigen | Filter **Wert gesetzt** |
| Nur Einstellungen zeigen, die ein Mandat selbst festlegen darf | Filter **Eigener Wert pro Mandat** |
| Wert ändern | Einstellung öffnen, Feld **Wert** |
| Zurück zum Standardwert | Feld **Wert** leeren und speichern, oder Knopf **Auf Standardwert zurücksetzen** |
| Einem Mandat einen eigenen Wert geben | Knopf **Wert für ein Mandat**, Mandat und Wert wählen, **Übernehmen** |
| Eigene Werte der Mandate ansehen und wegnehmen | Reiter **Mandate**, Knopf **Entfernen** |

![Liste der Einstellungen](../../assets/screenshots/atrion_settings/01-liste.png)

![Eine Einstellung mit eigenen Werten von Mandaten](../../assets/screenshots/atrion_settings/02-einstellung.png)

![Dialog Wert für ein Mandat](../../assets/screenshots/atrion_settings/03-wert-fuer-ein-mandat.png)

Zahlen darfst du schreiben wie gewohnt, zum Beispiel 1'500 oder 2,5. Passt ein Wert nicht zur Art der Einstellung oder liegt er ausserhalb der Grenzen, sagt atrion, was nicht stimmt, und speichert nicht.

Nimmst du einem Mandat den eigenen Wert weg, gilt dort wieder der Wert der Instanz.

Angebundene Programme und KI-Assistenten tun dasselbe über REST und MCP: `setting_search`, `setting_read`, `setting_update` und `setting_reset`. Mit `mandate` betreffen `setting_update` und `setting_reset` den eigenen Wert dieses Mandats. Alle Felder stehen in der [API-Referenz](../../api/referenz/einstellungen/index.md) und bei den [MCP-Werkzeugen](../../mcp/werkzeuge/einstellungen.md).

## Einstellungen

| Kategorie | Einstellung | Bedeutung | Standardwert | Eigener Wert pro Mandat |
|---|---|---|---|---|
| Nummernvergabe | **Nächste Verwaltungsnummer** | Nummer der nächsten neuen Verwaltung, wenn du keine angibst | keiner, beginnt bei 1 | nein |
| Nummernvergabe | **Nächste Mandatsnummer** | Nummer des nächsten neuen Mandats, wenn du keine angibst | keiner, beginnt bei 1001 | nein |
| Nummernvergabe | **Nächste Liegenschaftsnummer** | Nummer der nächsten neuen Liegenschaft | keiner, beginnt bei 1 | nein |
| Datenschutz | **Datenschutzerklärung** | Link, den die [Auskunft über eine Person](../administration/datenschutz/auskunft-erteilen.md) nennt. Der eigene Link eines Mandats steht bei seinem Rechtsträger. | keiner | ja |
| Datenschutz | **Anonymisieren** | Ob sich ein [Kontakt anonymisieren](../administration/datenschutz/kontakt-anonymisieren.md) lässt. Das kann nicht rückgängig gemacht werden. | Nein | nein |
| Dokumente | **Scans und Fotos erkennen** | Ob atrion auch den Text abgelegter Scans und Fotos erkennt, damit die Suche sie findet. Der [Eingang](eingang/atrion_inbox.md) erkennt ihn immer. | Nein | nein |
| Dokumente | **Grösste Datei in MB** | Grössere Dateien nimmt atrion nicht an, weder von Personen noch von Programmen. Das gilt auch für Dateien, die du einer Nachricht oder einem Datensatz im Chatter anhängst. | 50 | nein |
| KI | **Zuschlag auf KI-Kosten in Prozent** | Zuschlag, den atrion bei einem neuen [Preis](../administration/ki/ki-kosten.md) vorschlägt, 0 bis 1000 | 0 | nein |
| KI | **Tage, die Anfrage und Antwort aufbewahrt werden** | Wie lange der Token-Verbrauch Frage und Antwort behält, wenn ein Programm es verlangt; danach bleiben nur die Zahlen | 30 | nein |
| KI | **Token-Verbrauch: nur Zahlen** | Ob atrion Frage und Antwort nie speichert, auch wenn ein Programm es verlangt | Nein | nein |

Die Nummern zählen von selbst weiter, und vergebene Nummern überspringt atrion. Weil sie keinen Standardwert haben, kannst du das Feld nicht leeren: atrion verlangt dann die nächste Nummer.

## Rechte

Nur **atrion Administrator** sieht den Menüpunkt und ändert Einstellungen; Administratorrechte in Odoo allein genügen nicht. Dasselbe gilt für REST und MCP. Jede Änderung steht im [Audit](../administration/audit/audit_trail.md), mit dem Mandat, wenn es um seinen eigenen Wert geht.
