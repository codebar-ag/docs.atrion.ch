---
description: "atrion API kai_search (POST /op/kai.search): Findet Textstellen zur Schweizer Immobilienbewirtschaftung im Fachwissen von Kai: Gesetze, Urteile, Behörden, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_search

`POST /api/atrion/v1/op/kai.search`

Findet Textstellen zur Schweizer Immobilienbewirtschaftung im Fachwissen von Kai: Gesetze, Urteile, Behörden, Lehrbücher und Artikel zu Miete, Stockwerkeigentum, Verwaltung, Bau und Bewertung. Jede Textstelle hat ein kurzes Zitat und ihre Quelle: Zu allem, was daraus stammt, gehören Amt oder Autor, Titel und Datum, mit dem Link. standing sagt, ob es noch gilt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_search` |
| Recht | atrion_kai.group_kai |
| Art | lesend |
| Operation | `kai.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `canton` | string: `AG`, `AI`, `AR`, `BE`, `BL`, `BS`, `FR`, `GE`, `GL`, `GR`, `JU`, `LU`, `NE`, `NW`, `OW`, `SG`, `SH`, `SO`, `SZ`, `TG`, `TI`, `UR`, `VD`, `VS`, `ZG`, `ZH` |  | Die Regeln aller anderen Kantone weglassen. Ohne country und canton nennt jede Textstelle ihren Kanton. |
| `country` | string: `CH` |  | Wessen Recht zählt. Ohne canton: das ganze Land, also keine kantonalen Regeln ausser denen der Kantone, die der Text nennt oder vergleicht. |
| `history` | boolean |  | Auch was früher galt, für eine Frage zur Vergangenheit oder zu einer Änderung; die heutige Regel kommt mit. Ohne Angabe entscheiden die Wörter des Textes. |
| `limit` | integer |  | Höchste Anzahl Textstellen. |
| `municipality` | string: `2881`, `2821`, `2763`, `2882`, `2846`, `2886`, `2887`, `2828`, `2889`, `2829`, `2891`, `2892`, `2831`, `2858`, `2859`, `2861`, `2863`, `2834`, `2869` |  | BFS-Nummer der Gemeinde, deren Regeln zählen. Ohne Angabe nur die einer Gemeinde, die der Text nennt; die Regel einer anderen Gemeinde wird nie gefunden. |
| `text` | string | ja | Frage oder Wörter, in jeder Sprache. Deutsche Begriffe des Gesetzes und der Artikel finden am meisten: «Mietzinsherabsetzung Mangel OR 259d». |
