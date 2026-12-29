---
description: "atrion API lease_change_tenant (POST /leases/{id}/change_tenant): Der aktive Mietvertrag geht ab einem Tag an eine andere Mietpartei über, z. B. nach einer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_change_tenant

`POST /api/atrion/v1/leases/{id}/change_tenant`

Der aktive Mietvertrag geht ab einem Tag an eine andere Mietpartei über, z. B. nach einer Trennung von einem Paar an eine der beiden Personen. Der Mietvertrag bleibt derselbe. Wer einer Gemeinschaft beitritt oder sie verlässt, ändert die Mitgliedschaften der Partei (membership.create, membership.end), nicht den Mietvertrag.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_change_tenant` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.change_tenant` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date | ja | Erster Tag der neuen Mietpartei; die bisherige bleibt bis zum Tag davor. |
| `linked_leases` | Liste von uuid |  | Verknüpfte Verträge, die auch an die neue Mietpartei übergehen: ihre Ids; Standard alle, die noch laufen. Ein weggelassener behält seine Mietpartei und ist nicht mehr verknüpft. |
| `reason` | string | ja | Warum die Mietpartei wechselt, z. B. Trennung. |
| `tenant` | object | ja | Die neue Mietpartei: genau eines von party (eine bestehende über die Id oder die Daten einer neuen) und contact. |
| `tenant.contact` | object |  | Ein bestehender Kontakt (Id) oder die Daten eines neuen. |
| `tenant.contact.allow_duplicate` | boolean |  | Auch anlegen, wenn ein Kontakt mit demselben Namen besteht. |
| `tenant.contact.city` | string |  | Ort. |
| `tenant.contact.first_name` | string |  | Vorname einer Person. |
| `tenant.contact.gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht einer Person: Id oder Code. |
| `tenant.contact.house_number` | string |  | Hausnummer. |
| `tenant.contact.id` | uuid |  | Id eines bestehenden Kontakts; weglassen, um einen anzulegen. |
| `tenant.contact.is_company` | boolean |  | True für eine Firma. |
| `tenant.contact.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `tenant.contact.last_name` | string |  | Nachname einer Person. |
| `tenant.contact.name` | string |  | Name einer Firma oder der volle Name einer Person. |
| `tenant.contact.street` | string |  | Strasse. |
| `tenant.contact.zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
| `tenant.party` | object |  | Eine bestehende Partei (Id) oder die Daten einer neuen. |
| `tenant.party.allow_duplicate` | boolean |  | Auch anlegen, wenn eine Gemeinschaft mit denselben Mitgliedern besteht. |
| `tenant.party.community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art einer neuen Gemeinschaft: Id oder Code. |
| `tenant.party.contact` | Wert: Id oder Code |  | Für die Art Person oder Firma: der bestehende Kontakt. |
| `tenant.party.date_start` | date oder null |  | Bei der Art Einzelperson oder Firma: der Tag, ab dem sie ihr eigenes Mitglied ist; null, auch der Standard: Niemand weiss es, es gilt für jeden Tag. |
| `tenant.party.id` | uuid |  | Id einer bestehenden Partei; weglassen, um eine anzulegen. |
| `tenant.party.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `tenant.party.members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `tenant.party.name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `tenant.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Art einer neuen Partei: Id oder Code. |
