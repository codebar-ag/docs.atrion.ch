---
description: "atrion API lease_terminate (POST /leases/{id}/terminate): Kündigt einen aktiven Mietvertrag mit den angegebenen verknüpften Verträgen, alle oder keinen: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_terminate

`POST /api/atrion/v1/leases/{id}/terminate`

Kündigt einen aktiven Mietvertrag mit den angegebenen verknüpften Verträgen, alle oder keinen: Mietpartei und Belegung des Objekts enden an date_end. Ein Mietvertrag im Entwurf, dessen date_end in der Vergangenheit liegt, wird in einem Schritt aktiviert und gekündigt: Er belegt das Objekt nur von date_start bis date_end und lässt sich darum auch erfassen, wenn das Objekt seither wieder vermietet ist; was lease.activate verlangt, ist auch hier nötig. Wer gekündigt hat, Eingangstag, amtliches Formular und Zustimmung dürfen nur unbekannt sein oder fehlen, wenn date_end in der Vergangenheit liegt, mit einer Begründung. Zu verknüpften Verträgen, die allein weiterlaufen, siehe termination_hint in der Antwort. Rückgängig mit lease.withdraw_termination.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_terminate` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.terminate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag des Mietvertrags. |
| `date_received` | date |  | Tag des Eingangs; bei einer einvernehmlichen Auflösung der Tag der Vereinbarung. |
| `date_received_partner` | date |  | Familienwohnung, durch die Vermieterschaft gekündigt: Tag des Eingangs bei Ehegattin, Ehegatte, Partnerin oder Partner (Art. 266n OR). |
| `date_sent` | date |  | Tag des Versands; die Kündigungsfrist zählt ab ihm, solange date_received offen ist. |
| `justification` | string |  | Warum der Vertrag an einem anderen Tag als einem ordentlichen endet oder warum Angaben einer vergangenen Kündigung nicht bekannt sind; dann Pflicht. |
| `kind` | string: `ordinary`, `extraordinary`, `early_return` |  | Art der Kündigung. |
| `linked_leases` | Liste von uuid |  | Verknüpfte Verträge, die am gleichen Tag enden; ohne Angabe keine. lease.termination_proposal nennt sie. |
| `official_form` | string: `yes`, `no`, `unknown` |  | Ob die Vermieterschaft das amtliche Formular des Kantons verwendet hat (Wohnungen, Geschäftsräume und was damit verknüpft ist). no wird abgelehnt, die Kündigung wäre nichtig. |
| `partner_consent` | string: `yes`, `no`, `unknown` |  | Familienwohnung, durch die Mietpartei gekündigt: ob Ehegattin, Ehegatte, Partnerin oder Partner zustimmt. no wird abgelehnt. |
| `reason` | Wert: Id oder Code (`relocation`, `dwelling_too_small`, `dwelling_too_large`, `rent_too_high`, `home_purchase`, `separation`, `care_home`, `death`, `defects`, `business_closed`, `own_use`, `renovation`, `sale`, `payment_default`, `breach_of_duty`, `important_reason`, `bankruptcy`, `other`, `unknown`) | ja | Grund: Id oder Code von atrion.master.lease.termination.reason. |
| `terminated_by` | string: `tenant`, `landlord`, `mutual`, `unknown` | ja | Wer kündigt. unknown nur, wenn der Vertrag schon beendet ist. |
