---
modul: atrion_feedback
version: 20.0.1.0.0
quelle: 686f89550f82205ea5e2122d05660f47bec2951f
---

# Atrion Feedback

Lädt das Feedback-Widget von codebar in die Oberfläche, damit angemeldete Personen ein Problem mit Nachricht und markiertem Screenshot melden können.

## Zweck

Rückmeldungen kommen mit Bild und Kontext an: Wer meldet, auf welcher Instanz und Datenbank, dazu Fehler aus der Browser-Konsole und fehlgeschlagene Anfragen.

## Installation

Unter **Apps** nach *Atrion Feedback* suchen und installieren. Hängt an `web` und `base_setup` und funktioniert auf jeder Odoo-20-Datenbank, auch ohne Atrion.

## Funktionen

| Funktion | Wo |
|---|---|
| Rückmeldung senden | Knopf in der Ecke der Oberfläche, nur für angemeldete Personen |

## Einstellungen

**Einstellungen › Allgemeine Einstellungen › Feedback**:

| Feld | Systemparameter | Bedeutung |
|---|---|---|
| Feedback Project Key | `atrion_feedback.project_key` | Schlüssel von codebar; leer schaltet das Widget aus |
| Feedback Endpoint | `atrion_feedback.endpoint` | Standard `https://feedback.codebar.ch` |
| Feedback Instance | `atrion_feedback.instance` | Name der Instanz, wird mit jeder Rückmeldung gesendet |

Das Widget erscheint nur auf Adressen, die codebar für das Projekt freigegeben hat.

## Rechte

Alle angemeldeten Personen sehen das Widget. Die Einstellungen ändert die Administration.

## Technik

| Teil | Inhalt |
|---|---|
| Übergeben werden | Name und E-Mail der Person, Sprache, Instanz und Datenbank |
| Vorlagen | `views/feedback_templates.xml`, `views/res_config_settings_views.xml` |
| Abhängigkeiten | `web`, `base_setup` |
| Übersetzungen | Deutsch, Französisch, Italienisch |
