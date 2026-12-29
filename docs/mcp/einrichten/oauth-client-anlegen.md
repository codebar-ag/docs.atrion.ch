---
description: "Einen OAuth-Client in atrion anlegen, damit Apps wie Claude oder ChatGPT sich mit dem eigenen atrion-Login verbinden können."
---

# OAuth-Client anlegen

Einer App erlauben, dass sich Personen mit ihrem eigenen atrion-Login verbinden, zum Beispiel Claude oder ChatGPT.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne **MCP › OAuth-Clients**. Die Liste zeigt alle Apps, die sich verbinden dürfen. Klicke **Neu**.

    ![Öffne MCP › OAuth-Clients](../../assets/screenshots/oauth-client-anlegen/01-liste.png)

2. Gib den **Namen** der App ein, zum Beispiel Claude, wähle eine **Vorlage** oder trage die **Rückleitungsadressen** der App ein, und wähle die **Scopes**. Mit **Mit Geheimnis** erhält die App zusätzlich ein Geheimnis, das atrion einmal anzeigt.

    ![Gib den Namen der App ein, zum Beispiel Claude, wähle eine Vorlage oder trage die Rückleitungsadressen der App](../../assets/screenshots/oauth-client-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255167559?dnt=1&title=0&byline=0&portrait=0" title="Video: OAuth-Client anlegen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Viele KI-Assistenten registrieren sich beim ersten Verbinden selbst. Sie erscheinen dann hier mit der Herkunft **Automatisch**.
- Wer sich verbindet, bestätigt die Verbindung mit dem eigenen Login und arbeitet danach mit den eigenen Rechten.
- Welche Personen verbunden sind, siehst du unter [Verbundene Apps](verbundene-apps.md).
- Das Geheimnis erzeugst du mit **Geheimnis erzeugen**. Das erste kommt ohne Rückfrage; ein neues ersetzt das alte sofort, darum fragt atrion vorher nach. Ein archivierter Client erhält keines: Stelle ihn zuerst wieder her.
