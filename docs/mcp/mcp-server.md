---
description: "Der MCP-Server von atrion: KI-Assistenten wie Claude mit atrion verbinden, Anmeldung über OAuth 2.0, Werkzeuge und Sicherheit."
---

# MCP-Server

Über das Model Context Protocol (MCP) arbeitet ein KI-Assistent wie Claude direkt mit atrion: Mandate suchen, Kontakte anlegen, Parteimitglieder zuordnen. Er sieht und darf dabei genau das, was die angemeldete Person darf.

<div class="atrion-karten" markdown>
[**MCP-Werkzeuge** Alle Werkzeuge mit Bereich, Art und Recht.](werkzeuge/index.md)
[**Mit Claude verbinden** atrion als Connector in Claude hinzufügen.](einrichten/claude-verbinden.md)
</div>

## Adresse

Der MCP-Server läuft unter `/atrion/mcp` auf der Adresse deiner Instanz, zum Beispiel `https://kunde.atrion.ch/atrion/mcp`. Er spricht Streamable HTTP ohne Sitzungen: jede Nachricht ist ein JSON-RPC-`POST`. Er versteht genau eine Fassung des Protokolls, `2026-07-28`: Jede Anfrage nennt sie in `params._meta` und in der Kopfzeile `MCP-Protocol-Version`. Einem älteren Client, der mit `initialize` beginnt, antwortet er mit `400` und nennt diese Fassung.

## Anmelden

atrion nimmt nur Tokens seines eigenen OAuth-2.0-Servers an, mit dem Scope `mcp`.

- **Mit Anmeldung einer Person:** Ein Assistent wie Claude meldet sich selbst an. Er findet den Server über `/.well-known/oauth-protected-resource/atrion/mcp`, registriert sich bei Bedarf selbst und schickt die Person zur Anmeldung in atrion. Dort bestätigt sie, wie lange der Zugriff gelten soll. Erteilte Zugriffe stehen unter [Verbundene Apps](einrichten/verbundene-apps.md) und lassen sich dort widerrufen.
- **Eigene Programme ohne Person:** Ein Administrator erzeugt am API-Client ein Client-Geheimnis. Das Programm holt sich damit per Client Credentials ein Token mit Scope `mcp` und schickt es als `Authorization: Bearer <token>`, siehe [Eigenes Programm über MCP verbinden](einrichten/mcp-schluessel.md).

Ohne oder mit falschem Token antwortet der Server mit `401` und einem Hinweis `WWW-Authenticate` auf die Anmeldung.

## Werkzeuge

Jede [Operation der API](../api/referenz/index.md) ist ein Werkzeug mit demselben Namen und denselben Eingabefeldern, zum Beispiel `mandate_search` oder `membership_create`. Nur über REST gibt es wenige: den Sammelaufruf (`batch`), alles, was KI-Provider, ihre Modelle und Verwendungen ändert, und die festen Listen der Stammdaten. `tools/list` zeigt nur, was die Person darf; ein Client «nur lesen» sieht nur lesende Werkzeuge. Schreibende Werkzeuge kennen `dry_run`, um zuerst nur zu prüfen. Wo ein Grund (`reason`) oder eine Notiz (`note`) Pflicht ist, verlangt sie das Werkzeug wie die Weboberfläche, siehe [Schreiben](../api/grundlagen.md#schreiben). Suchen liefern 50 Einträge je Seite mit einem Cursor für die nächste.

## Wissen über atrion

Der MCP-Server bringt diese Dokumentation mit, damit ein Assistent atrion versteht, bevor er handelt: was Mandate, Parteien und Kontakte sind, welche Regeln gelten (zum Beispiel hat jede Partei immer mindestens ein Mitglied) und wer was darf.

- Schon beim Verbinden erhält der Assistent eine Übersicht über Begriffe, Regeln, Rollen und Arbeitsweise.
- Mit den Werkzeugen `docs_search` und `docs_read` sucht und liest er jede Seite dieser Dokumentation, in der Sprache der angemeldeten Person (Deutsch, Englisch, Französisch oder Italienisch).
- Jedes Werkzeug nennt die Seite, die es erklärt.
- Die Seiten stehen auch als MCP-Ressourcen `atrion://docs/<sprache>/<pfad>` bereit.

Die Doku ist in atrion selbst enthalten; der Server braucht dafür keinen Zugang zum Internet.

## Sicherheit

- Anfragen aus dem Browser müssen von einer erlaubten Adresse kommen (Kopfzeile `Origin`). Weitere Adressen trägt der Betrieb kommagetrennt im Systemparameter `atrion_api.mcp_allowed_origins` ein.
- Jeder Werkzeugaufruf steht im Audit-Protokoll, mit Person, Client, Werkzeug und Ergebnis, siehe [MCP-Aufrufe nachvollziehen](einrichten/mcp-protokolle.md).
- Rate-Limits gelten wie bei der REST-API.
