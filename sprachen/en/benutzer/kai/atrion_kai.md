---
modul: atrion_kai
version: 20.0.1.0.0
quelle: 0272daf
description: "What KAI can do: ask questions about property management, look at sources, load the knowledge file, choose the model and use KAI over MCP."
---

# KAI

Here you ask atrion's real estate expert and see what the answers are based on.

## Purpose

How high may a deposit be? Which deadline applies to a notice of defects? KAI answers questions about tenancy law, condominium ownership, administration, construction and valuation in Switzerland. It answers only from its **knowledge file**: laws, rulings, publications of the authorities, textbooks and specialist articles. Every statement carries the numbers of its sources. If KAI finds nothing, it says so.

Newer and binding sources count more than older ones. If the law has changed since a source was written, KAI says so. KAI does not replace legal advice: check important points in the source.

## Installation

Search for *atrion KAI* under **Apps** and install it. It depends on `atrion_ai`. Your hosting partner first sets the key of the knowledge file on the server. KAI then needs two things, both under **KAI › Configuration**: the knowledge file and a model.

## Features

| Function | Where |
|---|---|
| Ask a question and ask further | **KAI › Questions** |
| Find earlier questions by number or word, archive and restore them | **KAI › Questions**, on the left |
| Look at the quote of a source, open its page or the original | click a number in the answer |
| Copy an answer or mark it as **Helpful** or **Not right** | below the answer |
| Search all sources, with topic, kind and date | **KAI › Sources** |
| See what was asked and what stayed open | **KAI › Log** |
| Choose the model and replace the knowledge file | **KAI › Configuration** |

Every question has a short title and a number, for example **#2 Höhe der Mietkaution**.

KAI shows short quotes of a source, never the whole document. If it is published on the web, a link leads to the original.

AI assistants such as Claude can ask KAI over [MCP](../../mcp/index.md), with the same sources.

## Settings

| Setting under **KAI › Configuration** | Meaning |
|---|---|
| **Model** | The chat model that writes the answers. You choose from the models of your providers under **AI › Providers** that may receive personal data. |
| **Ask questions** | **Every atrion User** or **Only atrion Administrators** |
| **KAI over MCP** | Whether AI assistants may ask KAI |
| **Replace knowledge.sqlite** | Loads a new knowledge file. It replaces the current one; if atrion cannot read it, the current one stays. |

The knowledge file is encrypted. Without the key on the server it cannot be opened.

## Access rights

Everyone who works in atrion may ask, unless you limit it to the administrators. In KAI you see only your own questions. Only **atrion Administrator** sees the configuration.

The audit logs everything that happens with KAI, so that it keeps getting better: every question and answer with the passages found, questions without an answer, errors, ratings, searches and opened sources. **KAI › Log** shows these entries. Only people who may read the audit see this menu item, and with it the questions of everyone else.

With a question, the question and the passages found go to the chosen provider. As long as no model is chosen, nothing goes out. Leave the names of tenants out of a question if it does not need them.
