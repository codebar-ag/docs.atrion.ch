---
description: "Die Integrität des atrion-Audits prüfen: Tagesanker ansehen und eine Prüfung der Hash-Kette und der Zeitstempel starten."
---

# Integrität prüfen

Nachweisen, dass das Audit-Protokoll seit seiner Aufzeichnung nicht verändert wurde.

## Wer darf das

Personen mit dem Recht **Audit: Lesen**. Eine Prüfung starten dürfen Personen mit **Audit: Administrieren**. Das Konto der Administration hat beide Rechte von Anfang an.

## Schritte

1. Öffne **Audit › Integrität › Tagesanker**. Für jeden Tag steht ein Anker mit der Zahl der Einträge, dem Zeitstempeldienst und dem Status. Der erste Anker entsteht in der Nacht nach der Installation.

    ![Öffne Audit › Integrität › Tagesanker](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Öffne **Integrität › Integrität prüfen**, wähle den Zeitraum und die Tabellen und klicke **Prüfung starten**. Das Ergebnis findest du unter **Integrität › Prüfungen**, mit einem Prüfbericht als PDF.

    ![Öffne Integrität › Integrität prüfen, wähle den Zeitraum und die Tabellen und klicke Prüfung starten](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255160137?dnt=1&title=0&byline=0&portrait=0" title="Video: Integrität prüfen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- atrion prüft die Integrität zusätzlich automatisch, wöchentlich und monatlich.
- Jeder Eintrag ist mit dem vorherigen verkettet, und jeder Tag wird mit einem unabhängigen Zeitstempel verankert. Eine nachträgliche Änderung würde die Prüfung rot machen.
