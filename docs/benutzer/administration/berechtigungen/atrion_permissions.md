---
modul: atrion_permissions
version: 20.0.1.0.0
quelle: 2181594
description: "Die App Berechtigungen: Teams, und welche Personen für welche Verwaltung arbeiten. atrion User sehen nur die Mandate ihrer Verwaltungen."
---

# Berechtigungen

Wer betreut welches Mandat, und wer sieht welche Mandate: Teams und die Zuordnung von Personen zu Verwaltungen.

## Zweck

Ein **Team** betreut Mandate, mit einer verantwortlichen Person, einer Sachbearbeitung, weiteren Mitgliedern, Telefon und E-Mail. Jedes Mandat nennt sein Team. Eine **Verwaltung** hat Personen, die für sie arbeiten. Eine Person mit der Rolle **atrion User** sieht nur die Mandate der Verwaltungen, für die sie arbeitet; **atrion Administrator** sieht alle Mandate.

| App auf der Startseite | Was darin steht |
|---|---|
| **Berechtigungen** | Teams, Verwaltungen mit ihren Personen und Personen mit ihren Verwaltungen und Teams |

## Installation

Unter **Apps** nach *Berechtigungen* (technisch `atrion_permissions`) suchen und installieren. Die App braucht [atrion](../../verwaltung/atrion.md).

## Funktionen

| Funktion | Wo |
|---|---|
| [Team anlegen](team-anlegen.md) | **Berechtigungen › Teams › Neu** |
| [Personen einer Verwaltung](personen-einer-verwaltung.md) | **Berechtigungen › Verwaltungen** |
| [Verwaltungen und Teams einer Person](verwaltungen-einer-person.md) | **Berechtigungen › Benutzer** |

Jede Zuordnung lässt sich von jeder Seite aus ändern: bei der Person, bei der Verwaltung und beim Team. Das Team eines Mandats wählst du im Mandat im Feld **Team**. Über die [atrion API](../../../api/atrion_api.md) geht dasselbe mit `team.*`, `atrion_user.*` und den Feldern `users` und `teams` einer Verwaltung.

## Einstellungen

Keine eigenen.

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | Teams ansehen; sieht nur die Mandate der eigenen Verwaltungen |
| **atrion Administrator** | die App **Berechtigungen** öffnen, Teams anlegen und pflegen, Personen Verwaltungen und Teams zuweisen; sieht alle Mandate |

Personen weist ein atrion Administrator hier Verwaltungen und Teams zu, auch ohne das Recht, Benutzer in den Einstellungen zu ändern. Die Rolle selbst setzt du unter [Zugriffsrechte setzen](../zugriffsrechte-setzen.md).
