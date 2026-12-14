---
description: "Änderungen in atrion nachvollziehen: im Audit-Protokoll für jede Änderung Person, Zeit, Datensatz und alten und neuen Wert sehen."
---

# Änderungen nachvollziehen

Für jede Änderung sehen, wer wann welchen Wert wie geändert hat.

## Wer darf das

Personen mit dem Recht **Audit: Lesen**. Das Konto der Administration hat es von Anfang an.

## Schritte

1. Öffne **Audit › Protokolle › Änderungen**. Jede Zeile ist eine Änderung mit Zeit, Person, Datensatz und Art.

    ![Öffne Audit › Protokolle › Änderungen](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Öffne eine Änderung. Im Reiter **Alt/Neu** steht für jedes Feld der alte und der neue Wert. Mit **Datensatz öffnen** springst du zum geänderten Datensatz, mit **Request öffnen** zur Anfrage, in der die Änderung geschah.

    ![Öffne eine Änderung](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255160102?dnt=1&title=0&byline=0&portrait=0" title="Video: Änderungen nachvollziehen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Unter **Protokolle** findest du ausserdem **Requests** (jeder Aufruf), **Ereignisse** (Anmeldungen, Sicherheits- und Geschäftsereignisse), **Sensible Lesezugriffe** und das **Joblog** der geplanten Aktionen.
- Lesezugriffe werden ohne Feldwerte protokolliert. Geheimnisse wie Passwörter speichert das Audit nie.
