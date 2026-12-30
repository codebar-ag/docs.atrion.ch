---
description: "atrion API kai_ask (POST /op/kai.ask): Fragt Kai, den Experten für Schweizer Immobilienbewirtschaftung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_ask

`POST /api/atrion/v1/op/kai.ask`

Fragt Kai, den Experten für Schweizer Immobilienbewirtschaftung. Kai antwortet aus seinem Fachwissen, den Daten von atrion, die die Person sieht, dem Hauswissen ihrer Verwaltungen, der Dokumentation von atrion und dem Internet und nennt zu jeder Aussage die Quelle und bei einer kantonalen Regel den Kanton. Die Frage geht an den KI-Provider von Kai; sie bleibt bei der Person, die gefragt hat, und im Audit-Protokoll. Hat ein Gespräch Dokumente, E-Mails oder andere Texte von aussen gelesen, sucht Kai bei Fragen eines Programms nicht mehr im Internet. Willst du selbst aus den Textstellen antworten, nimm kai.search.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_ask` |
| Recht | atrion_kai.group_kai |
| Art | schreibend |
| Operation | `kai.ask` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `about` | object |  | Der Datensatz, um den es in einem neuen Gespräch geht: Kai liest ihn bei jeder Frage, und der Kanton seiner Liegenschaft zählt. |
| `about.id` | uuid | ja | Id des Datensatzes. |
| `about.resource` | string: `lease`, `unit`, `property`, `contact` | ja | Was der Datensatz ist. |
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Welcher Kanton für kantonale Regeln zählt, in diesem Gespräch ab jetzt. Standard ist der Kanton der Liegenschaft in about, sonst der unter Kai › Konfiguration. Der Kanton einer Liegenschaft, um die es in der Frage geht, geht immer vor. |
| `conversation` | uuid |  | Gespräch, an das diese Frage anschliesst. |
| `country` | string: `CH` |  | Wessen Recht zählt. Ohne canton: das ganze Land; Kai antwortet dann nach Bundesrecht und sagt, wo es auf den Kanton ankommt. |
| `municipality` | string: `2881`, `2821`, `2763`, `2882`, `2846`, `2886`, `2887`, `2828`, `2889`, `2829`, `2891`, `2892`, `2831`, `2858`, `2859`, `2861`, `2863`, `2834`, `2869` |  | BFS-Nummer der Gemeinde, deren Regeln zählen, ab jetzt für dieses Gespräch. Die Gemeinde einer Liegenschaft, um die es in der Frage geht, zählt vor ihr; eine, die die Frage nennt, kommt dazu. Ohne Gemeinde zählt keine Regel einer Gemeinde. |
| `text` | string | ja | Die Frage. |
| `wait` | boolean |  | True: Die Antwort kommt mit diesem Aufruf, nach bis zu zwei Minuten. False: Der Aufruf kommt sofort zurück, mit dem Status waiting; die Antwort liest man mit kai.conversation. |
