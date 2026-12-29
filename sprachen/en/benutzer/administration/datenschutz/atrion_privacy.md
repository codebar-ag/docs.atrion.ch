---
modul: atrion_privacy
version: 20.0.1.0.1
quelle: 4373e9af
description: "The Data protection app of atrion: information about all data of a person, register of requests with deadline, address and birthday list."
---

# Data protection app

Information for data subjects under art. 25 of the Swiss Data Protection Act, plus the address and birthday list.

## Purpose

Every person may find out which data you process about them. The app compiles it at the click of a button, files the information and records when the request arrived and when your answer is due.

## Installation

The app is part of every atrion installation, you do not install it separately. It builds on the [Documents](../../verwaltung/dokumente/atrion_documents.md) app and the [API](../../../api/index.md).

## Features

| Function | Where |
|---|---|
| [Give information](auskunft-erteilen.md) | **Management › Contacts › Data protection** |
| [Anonymise a contact](kontakt-anonymisieren.md) | Request of the kind Erasure |
| [Address and birthday list](adress-und-geburtstagsliste.md) | **Management › Contacts › Address list** and **Birthday list** |

## Settings

Under [**Management › Settings**](../../verwaltung/atrion_settings.md) you enter the link to your **Privacy policy**. It is named in every information. A mandate can have a link of its own: the information then names it beside the legal owner of that mandate.

## Access rights

The information contains everything atrion knows about a person. That is why it has a right of its own, **atrion Data protection: Export**.

| Task | Right |
|---|---|
| Record requests, create and view the information | **atrion Data protection: Export** |
| View the register of requests | **atrion Administrator** |
| Delete a mistake while no information has been created | **atrion Administrator** |
| Create the address list | **atrion User** |
| Create the birthday list | Right to protected personal data |
