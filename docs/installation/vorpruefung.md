---
description: "Schritt 1 der atrion-Einrichtung: die Vorprüfung öffnen und sehen, ob Odoo, Module, Datenbank, PDF und Sprachen bereit sind."
---

# Vorprüfung

Prüfen, ob die Odoo-Datenbank alles hat, was atrion braucht, bevor du atrion installierst.

## Voraussetzungen

Die App **atrion Pre-check** ist installiert (unter **Apps** nach *atrion Pre-check* suchen). Du bist als Administration angemeldet.

## Schritte

1. Öffne auf der Startseite die App **Vorprüfung** (dunkles Symbol).

    ![Öffne auf der Startseite die App Vorprüfung (dunkles Symbol)](../assets/screenshots/vorpruefung/01-startseite.png)

2. Der Bericht zeigt je Bereich (Odoo, Module, Python, Datenbank, PDF, Lokalisierung und Sicherheit), wie viele Prüfungen in Ordnung sind. Nach einer Änderung klickst du **Erneut prüfen**.

    ![Der Bericht zeigt je Bereich (Odoo, Module, Python, Datenbank, PDF, Lokalisierung und Sicherheit), wie viele Prüfungen i](../assets/screenshots/vorpruefung/02-bericht.png)

## Ergebnis

Steht oben «Diese Instanz ist bereit für atrion.», sind alle Punkte grün und du kannst die fehlenden Module und danach atrion installieren.

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255160182?dnt=1&title=0&byline=0&portrait=0" title="Video: Vorprüfung" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Ein gelber oder roter Bereich zeigt aufgeklappt, was fehlt und wer es erledigt. Einige Punkte kann nur dein Hosting-Partner beheben.
- Fehlende Module installiert die Vorprüfung in der richtigen Reihenfolge, zuerst das Audit, damit jede weitere Installation protokolliert ist.
- atrion selbst installiert sich erst, wenn kein Punkt mehr rot ist.
- Kann ein Bereich nicht geprüft werden, zum Beispiel weil ein Recht fehlt, zeigt er einen Fehler mit dem Grund. Die Vorprüfung macht trotzdem mit den übrigen Bereichen weiter.
- Direkt nach der Installation meldet die Vorprüfung eine Warnung, bis Postleitzahlen, Gemeinden und Bankenstamm zum ersten Mal geladen sind. Das geschieht von selbst kurz danach; mehr unter [Ortschaften und Gemeinden](../benutzer/stammdaten/l10n_ch_locality.md) und [Bankenstamm](../benutzer/stammdaten/l10n_ch_bank_master.md).
