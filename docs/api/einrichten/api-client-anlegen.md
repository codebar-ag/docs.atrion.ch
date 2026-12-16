---
description: "Einen API-Client in atrion anlegen: Zugriff, Mandate und Gültigkeit festlegen und einen Schlüssel für REST oder MCP erzeugen."
---

# API-Client anlegen

Einem anderen Programm Zugang zu atrion geben, zum Beispiel einer Buchhaltung oder einem Import.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne die App **API › API-Clients**. Die Liste zeigt alle Programme, die mit atrion verbunden sind. Klicke **Neu**.

    ![Öffne die App API › API-Clients](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Gib dem Client einen **Namen**, einen **Kurznamen** (Kleinbuchstaben, Ziffern und Bindestriche) und beschreibe, wofür er da ist. Wähle den **Zugriff** (**Nur lesen** oder Lesen und Schreiben), welche **Mandate** er sieht oder **Alle Mandate**, und bis wann er **Gültig** ist. Speichere.

    ![Gib dem Client einen Namen, einen Kurznamen (Kleinbuchstaben, Ziffern und Bindestriche) und beschreibe, wofür ](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Klicke **Schlüssel erzeugen** (für REST) oder **MCP-Schlüssel erzeugen** (für KI-Assistenten). Kopiere den Schlüssel sofort und gib ihn sicher weiter: atrion zeigt ihn nur dieses eine Mal.

    ![Klicke Schlüssel erzeugen (für REST) oder MCP-Schlüssel erzeugen (für KI-Assistenten)](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255167524?dnt=1&title=0&byline=0&portrait=0" title="Video: API-Client anlegen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Ein Client ist höchstens ein Jahr gültig. 30 Tage vorher erinnert atrion die verantwortliche Person, danach deaktiviert es den Client und löscht seine Schlüssel.
- Mit **Deaktivieren** sperrst du einen Client sofort, alle Schlüssel werden gelöscht.
- Für die Übernahme aus einem Altsystem legst du einen gewöhnlichen API-Client an. Der Importer darf, was sein Benutzer darf: Gib dem Benutzer des Clients die Rolle **atrion Administrator**, damit er Verwaltungen und Teams anlegen, Importläufe starten und Mandate in ihrem bisherigen Zustand übernehmen kann (bereits beendete Mandate anlegen, aktivieren, kündigen und archivieren). Der Importer prüft dieses Recht vor jedem Lauf.
- Unter **Aufrufe** siehst du jede Anfrage des Clients.
