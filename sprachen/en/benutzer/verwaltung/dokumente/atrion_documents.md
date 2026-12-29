---
modul: atrion_documents
version: 20.0.1.0.1
quelle: 65ef1558
description: "atrion Documents: file the documents of your mandates, find them everywhere and generate PDFs from your own templates."
---

# Documents app

The documents of your mandates in Odoo Documents: filed with document type and reference, visible where you work, and generated from templates.

## Purpose

Contracts, plans, minutes and letters belong to a mandate, a property, a building, a unit or a party. The app files them there, shows them at each of these places and makes documents of your own from templates.

## Installation

The app is part of every atrion installation, you do not install it separately. Every mandate and property has a folder of its own; you do not create any. For the PDF the server needs the program WeasyPrint; your hosting partner sets it up, and the pre-check shows whether it is there.

## Features

| Feature | Where |
|---|---|
| [Add documents](dokumente-hinzufuegen.md) | **Documents** tab in mandate, property, building, unit and party |
| [Find documents](dokumente-finden.md) | **Documents** tab and **Search document** in the top bar |
| [Missing documents](fehlende-dokumente.md) | **Management › Portfolio › Missing documents**, **Overview** and **Documents** tab |
| [Generate a document](dokument-erzeugen.md) | **Generate** button in the **Documents** tab |
| [Document templates](dokumentvorlagen.md) | **Documents** app, **Templates** |
| [Print a lease](../mietvertraege/mietvertrag-drucken.md) | **Print lease** button in the lease |
| [Letterhead](briefkopf.md) | **Management › Mandates › Management units**, **Letterhead** tab |

Connected programs and AI assistants work with the same documents and rights through the [atrion API](../../../api/index.md) and [MCP](../../../mcp/index.md).

## Settings

The document types are under **Master data › Portfolio › Document types**, with their retention period. Next to them, under **Required documents**, you decide which documents a mandate, a property or a unit needs.

Incoming documents are received by the [Inbox](../eingang/atrion_inbox.md) app.

atrion reads the text of every document in the background, so that the [search](dokumente-finden.md) finds it, with a limit for size and time; of very large files a part can be missing. It recognises the text of filed scans and photos only if an atrion Administrator switches on **Recognise scans and photos** under [Settings](../atrion_settings.md). The largest size of a file is set there too.

## Access rights

Whoever sees a mandate sees its documents. Nobody else can reach them, not even through a link; that is why these documents cannot be shared. Documents that belong only to a party are visible to everyone with the atrion User role.

| Task | atrion User | atrion Administrator |
|---|---|---|
| View, add, generate and archive documents | yes | yes |
| Create and change templates | yes | yes |
| See and request missing documents | yes | yes |
| Decide which documents are required | no | yes |
| Release templates, set up the letterhead | no | yes |
