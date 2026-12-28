---
description: "Fehler conflict der REST-API von atrion, HTTP 409: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Konflikt

Die Anfrage widerspricht einem Datensatz, den es schon gibt.

HTTP-Status **409**, `type` endet auf `conflict`.

## Ursache

- Ein Datensatz mit derselben Importkennung (`import_source` und `import_internal_key`) ist schon da.
- Ein Wert, den es nur einmal geben darf, ist schon vergeben.

## Was du tun kannst

- Lies den bestehenden Datensatz und entscheide, ob du ihn ändern willst. `detail` sagt, worum es geht.
- Wiederhole die Anfrage nicht unverändert.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
