---
description: "Einen API-Client in atrion anlegen: Zugriff, Mandate und Gültigkeit festlegen und das Client-Geheimnis für OAuth 2.0 erzeugen."
---

# API-Client anlegen

Einem anderen Programm Zugang zu atrion geben, zum Beispiel einer Buchhaltung oder einem Import.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne die App **API › API-Clients**. Die Liste zeigt alle Programme, die mit atrion verbunden sind. Klicke **Neu**.

    ![Öffne die App API › API-Clients](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Gib dem Client einen **Namen**, einen **Kurznamen** (Kleinbuchstaben, Ziffern und Bindestriche) und beschreibe, wofür er da ist. Wähle den **Zugriff** (**Nur lesen** oder Lesen und Schreiben), welche **Mandate** er sieht oder **Alle Mandate**, bis wann er gültig ist (**Client gültig bis**) und unter **OAuth-Scopes**, ob er **REST**, **MCP** oder **REST und MCP** nutzt. Unter **Bearbeitung der Daten in** gibst du den Staat an, in dem das Programm Personendaten bearbeitet, und ausserhalb der Schweiz die **Garantie im Ausland**; beides steht in der [Auskunft](../../benutzer/administration/datenschutz/auskunft-erteilen.md) an eine Person. Speichere.

    ![Gib dem Client einen Namen, einen Kurznamen (Kleinbuchstaben, Ziffern und Bindestriche) und beschreibe, wofür ](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Klicke **Client-Secret erzeugen**. Das Fenster zeigt die **Client-ID** und das **Client-Geheimnis**. Kopiere das Geheimnis sofort und gib es sicher weiter: atrion zeigt es nur dieses eine Mal.

    ![Klicke Client-Secret erzeugen](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255167524?dnt=1&title=0&byline=0&portrait=0" title="Video: API-Client anlegen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Ein Client ist höchstens ein Jahr gültig. 30 Tage vorher erinnert atrion die verantwortliche Person, danach deaktiviert es den Client und löscht seine Tokens.
- Mit **Deaktivieren** sperrst du einen Client sofort, alle Tokens werden gelöscht.
- Das Programm holt sich mit Client-ID und Client-Geheimnis ein Token (OAuth 2.0, Client Credentials), siehe [Grundlagen](../grundlagen.md). Feste API-Schlüssel gibt es nicht mehr.
- Schliesst du das Fenster, ohne das Geheimnis zu kopieren, erzeugst du ein neues: atrion speichert es nie lesbar.
- Ändert jemand einen API-Client, steht das im Audit. Was einen Client kenntlich macht, lässt sich nach dem Anlegen nicht mehr ändern.
- Das erste Client-Geheimnis erzeugst du ohne Rückfrage. Ein neues ersetzt das alte sofort; atrion fragt deshalb vorher nach.
- Änderst du den Zugriff oder die Scopes oder erzeugst du ein neues Geheimnis, enden die laufenden Tokens des Clients. Das Programm holt sich dann ein neues.
- Ein deaktivierter Client erhält kein Client-Geheimnis: Stelle ihn zuerst wieder her.
- Für die Übernahme aus einem Altsystem legst du einen gewöhnlichen API-Client an. Der Importer darf, was sein Benutzer darf: Gib dem Benutzer des Clients die Rolle **atrion Administrator**, damit er Verwaltungen und Teams anlegen, Importläufe starten und Mandate in ihrem bisherigen Zustand übernehmen kann (bereits beendete Mandate anlegen, aktivieren, kündigen und archivieren). Der Importer prüft dieses Recht vor jedem Lauf.
- Im atrion Importer trägst du im Schritt **Ziel** beide Werte ein: Client-ID und Client-Geheimnis.
- Der Knopf **Aufrufe** oben im Client öffnet jede Anfrage des Clients im Audit-Protokoll, siehe [API-Aufrufe nachvollziehen](api-protokolle.md).
