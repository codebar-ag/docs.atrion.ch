---
description: "Die Integrität des atrion-Audits prüfen: Tagesanker ansehen und eine Prüfung der Hash-Kette und der Zeitstempel starten."
---

# Integrität prüfen

Nachweisen, dass das Audit-Protokoll seit seiner Aufzeichnung nicht verändert wurde.

## Wer darf das

Personen mit dem Recht **Audit: Lesend**. Eine Prüfung starten dürfen Personen mit **Audit: Administrieren**. Das Konto der Administration hat beide Rechte von Anfang an.

## Schritte

1. Öffne **Audit › Integrität › Tagesanker**. Für jeden Tag steht ein Anker mit der Zahl der Einträge, dem Zeitstempeldienst und dem Status: **Bestätigt** mit Zeitstempel, **Offen**, solange er fehlt, **Fehler**, wenn er 24 Stunden nach dem Ende des Tages noch fehlt. atrion versucht es dann einmal am Tag wieder. Ohne Zeitstempeldienst bleibt der Anker **Offen**. Der erste Anker entsteht in der Nacht nach der Installation.

    ![Öffne Audit › Integrität › Tagesanker](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Öffne **Integrität › Integrität prüfen**, wähle den Zeitraum und die Tabellen und klicke **Prüfung starten**. Die Prüfung läuft im Hintergrund. Das Ergebnis findest du unter **Integrität › Prüfungen**: **OK** oder **Abweichung**, mit den Einzelheiten im Reiter **Befunde**. **Prüfbericht drucken** erstellt den Bericht als PDF.

    ![Öffne Integrität › Integrität prüfen, wähle den Zeitraum und die Tabellen und klicke Prüfung starten](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255160137?dnt=1&title=0&byline=0&portrait=0" title="Video: Integrität prüfen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- atrion prüft die Integrität zusätzlich automatisch: jede Woche die letzten Tage und ein Stück der älteren, jeden Monat den ganzen Vormonat. So kommt jeder Tag mindestens zweimal im Jahr an die Reihe.
- Jeder Eintrag ist mit dem vorherigen verkettet, und jeder Tagesanker mit dem Anker davor. Wird ein Eintrag nachträglich geändert, entfernt oder eingeschoben, meldet die Prüfung eine **Abweichung**, und im Protokoll steht ein kritisches Ereignis.
- Einen unabhängigen Zeitstempel gibt es, wenn unter [Audit einstellen](audit-einstellungen.md) ein Zeitstempeldienst eingetragen ist und dein Hosting-Partner dessen Zertifikat auf dem Server hinterlegt hat. Es zählt nur ein Zeitstempel dieses Dienstes, der höchstens 24 Stunden nach dem Ende des Tages entstanden ist.
- Die Befunde **Einträge verspätet protokolliert** und **Anfrage fehlt** sind Hinweise. Sie zählen nicht als Abweichung.
- Eine Prüfung mit dem Status **Abgebrochen** beweist nichts. Starte sie neu.
- Für einen Nachweis gegenüber Dritten kann dein Hosting-Partner das Protokoll auch ohne Odoo prüfen, mit dem Programm `verify_external.py` des Audits.
