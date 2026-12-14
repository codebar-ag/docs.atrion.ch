---
modul: atrion_permissions
version: 20.0.1.0.0
quelle: 2181594
description: "The Permissions app: teams, and which people work for which management unit. atrion Users only see the mandates of their units."
---

# Permissions

Who looks after which mandate, and who sees which mandates: teams and the assignment of people to management units.

## Purpose

A **team** looks after mandates, with a responsible person, a clerk, further members, phone and email. Every mandate names its team. A **management unit** has people who work for it. A person with the **atrion User** role only sees the mandates of the management units they work for; **atrion Administrator** sees all mandates.

| App on the home page | What it contains |
|---|---|
| **Permissions** | Teams, management units with their people, and people with their management units and teams |

## Installation

Search for *Permissions* (technically `atrion_permissions`) under **Apps** and install it. The app needs [atrion](../../verwaltung/atrion.md).

## Features

| Feature | Where |
|---|---|
| [Creating a team](team-anlegen.md) | **Permissions › Teams › New** |
| [People of a management unit](personen-einer-verwaltung.md) | **Permissions › Management units** |
| [Management units and teams of a person](verwaltungen-einer-person.md) | **Permissions › Users** |

Every assignment can be changed from any side: on the person, on the management unit and on the team. You choose the team of a mandate in the mandate, in the **Team** field. Through the [atrion API](../../../api/atrion_api.md) the same works with `team.*`, `atrion_user.*` and the `users` and `teams` fields of a management unit.

## Settings

None of its own.

## Access rights

| Role | May |
|---|---|
| **atrion User** | View teams; only sees the mandates of their own management units |
| **atrion Administrator** | Open the **Permissions** app, create and maintain teams, assign management units and teams to people; sees all mandates |

An atrion Administrator assigns management units and teams to people here, even without the right to change users in the settings. You set the role itself under [Setting access rights](../zugriffsrechte-setzen.md).
