---
description: "atrion API kai_configure (POST /op/kai.configure): Ändert die Konfiguration von Kai."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_configure

`POST /api/atrion/v1/op/kai.configure`

Ändert die Konfiguration von Kai. Was fehlt, bleibt, wie es ist. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_configure` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `kai.configure` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `access` | string: `user`, `admin` |  | Wer fragen darf. |
| `accounting` | boolean |  | Kai liest Rechnungen, Zahlungen, offene Posten und Salden. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` oder null |  | Wessen kantonale Regeln dann gelten; null: das ganze Land. |
| `country` | string: `CH` |  | Wessen Recht gilt, wenn eine Frage keine Liegenschaft betrifft. Ein Kanton eines anderen Landes wird entfernt. |
| `documents` | boolean |  | Kai findet und liest Dokumente. |
| `inbox` | boolean |  | Kai liest den Eingang und die Nachrichten auf den Datensätzen. |
| `mcp` | boolean |  | Kai antwortet auch über MCP. |
| `model` | string |  | Das Chat-Modell, mit dem Kai antwortet, von einem Provider, der erreichbar ist und Personendaten erhalten darf. |
| `provider` | uuid |  | Provider des Modells; nur nötig, wenn mehrere ein Modell dieses Namens anbieten. |
| `records` | boolean |  | Kai schlägt Daten in atrion nach, mit den Rechten der Person, die fragt. |
| `sorting` | boolean |  | Das Modell sortiert die gefundenen Stellen; das ist ein Aufruf mehr beim Provider pro Frage. |
| `web` | boolean |  | Kai sucht im Internet, wenn das eigene Wissen nicht reicht. |
