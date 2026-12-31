---
modul: atrion_kai
version: 20.0.1.6.0
quelle: 6ed9148d
description: "What Kai can do: ask questions about property management, look at sources, load the knowledge file, choose the model and use Kai over MCP."
---

# Kai

Here you ask atrion's real estate expert and see what the answers are based on.

## Purpose

How high may a deposit be? Which deadline applies to a notice of defects? Kai answers questions about tenancy law, condominium ownership, administration, construction and valuation in Switzerland. Ask the way you speak: typos and half sentences do not matter, and Kai asks back when something is unclear. Before it answers, it looks in these places:

| Where | What |
|---|---|
| **Knowledge file** | laws, rulings, publications of the authorities, textbooks and specialist articles |
| **House knowledge** | what holds in one management unit, for example its house rules or its usual answers |
| **Data of atrion** | mandates, properties, units, leases, tenants and deadlines that you may see yourself |
| **Documents** | the text of documents, for example of a PDF in the file of a property |
| **Inbox and e-mails** | what came in, with its e-mail |
| **Accounting** | invoices, payments, open items and account balances |
| **Documentation of atrion** | how something works in atrion, with the link to the page |
| **Internet** | when the rest is not enough, for example for current interest rates or cantonal forms: first on the sites of the Confederation, cantons, courts and cities, then everywhere |

Every statement carries the numbers of its sources. A source from the internet is marked **Internet**. If Kai finds nothing, it says so. If a statement is followed by **Without a source** or **Calculated or not in the source** with a date, a number or an article, atrion could not confirm it: check it yourself. This mostly concerns time limits that Kai calculates from a date. atrion recalculates an amount that follows in one step from confirmed numbers, and does not mark it. atrion does not compare whole numbers below 100, such as “30 days”, because laws often write them as words.

Newer and binding sources count more than older ones. If the law has changed since a source was written, Kai says so. Kai does not replace legal advice: check important points in the source.

## Installation

The app is part of every atrion installation, you do not install it separately. Your hosting partner first sets the key of the knowledge file on the server. For Kai to answer two questions at the same time, Odoo needs `max_cron_threads` of at least 3 there. Kai then needs two things, both under **Kai › Configuration**: the knowledge file and a model. While one of them is missing, the start page says **Kai is not set up yet**.

## Features

![Kai with the question field, the country and the canton](../../assets/screenshots/atrion_kai/01-fragen.png)

| Function | Where |
|---|---|
| Ask a question and ask further | **Kai › Questions** |
| Find earlier questions by number or word, archive and restore them | **Kai › Questions**, on the left |
| Look at the quote of a source, open its page or the original | click a number in the answer |
| Look at the records behind a number and open them | click the number in the answer |
| Ask Kai about a lease, unit, property or contact | **Ask Kai** at the top of the form |
| Choose the country and canton whose law counts | below the question field |
| Copy an answer | below the answer |
| Rate a conversation as **Helpful** or **Not right**, with a text if you like | when you archive it |
| View the sources in a list, sort, filter, group and search them | **Kai › Sources** |
| Write, change, archive and delete house knowledge | **Kai › House knowledge** |
| See what was asked and what stayed open | **Kai › Log** |
| Choose the model and replace the knowledge file | **Kai › Configuration** |

Every question has a short title and a number, for example **#2 Höhe der Kaution**.

If you open Kai with **Ask Kai** in a form, it knows what you mean: “How high is the deposit?” is then about this lease.

Kai also counts and adds up, for example vacant units per property or rents per mandate. If you ask, it tells you what changed on a record, which comments and e-mails are there and which tasks are open. For comments and e-mails, **Inbox and e-mails** must be switched on as well.

Kai calculates these rents by fixed rules and shows the steps with the official source:

- a change of the reference interest rate by one step of 0.25 percentage points, as long as it is below 5 percent
- the part of inflation that may be passed on to the rent
- the rent of an index-linked lease

It has no fixed rule for several steps of the reference interest rate at once, flat-rate cost increases, the rent for part of a month and the return.

Kai takes the reference interest rate and the consumer price index from the [registers of atrion](../stammdaten/l10n_ch_rent_index.md), never from a text of the knowledge file.

Where it helps, an answer has a table and words in bold. If every figure of the table is in the sources, all have the same unit and none is negative, Kai can also draw it as a line or bar chart. If you copy the answer, the table arrives in Excel as a table.

**House knowledge** says what holds in one management unit only. Every text belongs to a management unit. In the answer Kai names it as **House knowledge**, apart from the law. If a law says something else, the law holds. Do not write personal data into it.

### Records behind a number

When you ask about your own data, Kai shows the records behind the answer. That holds for a count, a list and a sum.

For a count or a list, the first 10 records usually stand right below the answer. **Show all** opens the whole list. For a sum there is a button instead, for example **Show the 24 records**. The list also opens when you click the number in the answer or the name under **Sources**.

- At the top you see what was searched for and, for a sum, the total. The amounts in the list add up to this total.
- Click a record to open it in atrion.
- A long list shows 50 entries first. **Show more** loads the next 50.
- Entries without an amount stand at the top and are marked **No amount**.
- Rents of leases in draft do not count in a sum. The list says how many there are.
- For leases it says how many have been given notice and are still running, begin later, have ended or are in draft.

atrion reads the list again each time you open it and checks your access rights. What has been deleted since, or what you may no longer see, is missing, and the list says how many records that is. If a total has changed since the answer, the earlier one is shown too.

Numbers in answers from before this feature have no list. Ask the question again.

### Canton

Some rules differ from canton to canton, for example how far a hedge must be from the boundary. That is why the canton stands below the question field. It is preset to the canton of the property if Kai was opened from it, from one of its units or from a lease. Otherwise the canton under **Kai › Configuration** applies. The choice is stored with the conversation.

Below the question field are two tags: the country and the canton. Only Switzerland can be chosen. A click on the canton opens a map with all 26 cantons, a click on the country leads to the same map by way of the country. **Search canton** finds a canton by its name or short form, also without umlauts and in German, French or Italian: "zurich", "GE" and "Ginevra" all work. On the keyboard, the arrow keys move, Enter chooses and Escape closes. The line below the tags says whose law applies.

![Map with the 26 cantons](../../assets/screenshots/atrion_kai/02-kanton.png)

Choose **All of Switzerland, no particular canton** at the top for a general question. Kai then answers by federal law and with sources that hold in all of Switzerland. Where the answer depends on the canton, it says so. It uses the rule of a canton only when the question names a canton, when it compares cantons, or when the property is in one.

If Kai knows the property in question, its canton counts before the chosen one. If the two differ, Kai says so. A canton named in the question also counts before the chosen one.

If an answer rests on a cantonal rule, a sentence says in which canton it holds, and a badge below the answer names the canton. Without a cantonal rule there is no badge. Which cantons Kai knows depends on the knowledge file. If it does not have the rules of a canton, it says so and does not use those of another one.

If your question compares cantons, all the cantons it names count, whatever is chosen below the question field.

### Municipality

Some things are ruled by the municipality, for example in its building regulations. The rule of a municipality holds only there. So Kai uses it only if it knows the municipality: from the property, from your question or from your earlier questions in the same conversation. You cannot choose a municipality on the page.

If Kai does not know the municipality, it asks: "The rule depends on the municipality. Which municipality is it?" Simply answer with the name. If its regulations are missing, Kai says: "Kai does not have the rules of the municipality of … yet." At the moment it only knows municipalities in the canton of Basel-Landschaft, and these only as far as their regulations are in the knowledge file.

### Viewing the sources

**Kai › Sources** shows the sources of the knowledge file in a list: **Kind**, **Title**, **Number**, **Origin**, **Date** and **Status**. The newest is at the top. Click a column title to sort by it. The number of sources stands at the top right, with arrows to turn the pages.

![List of the sources with type, origin, date and status, here with examples](../../assets/screenshots/atrion_kai/03-quellen.png)

The search field finds words of the title, number, kind, origin, date, topic and author, also without accents. The arrow in the search field opens the filters, for example by status, kind, origin or date, and groups the list by **Kind**, **Origin**, **Status** or **Year**. At first the filter **Without historical** hides what no longer holds. Above the list you see how many sources these are. **Show historical** shows them too.

| Status | Meaning |
|---|---|
| **Holds today** | applies today |
| **Partly outdated** | part of the law has changed since the source was written |
| **Holds later** | decided, but not yet in force |
| **Historical** | no longer holds |
| **Not checked** | the knowledge file does not say whether the source still holds |

You can click the status **Partly outdated** or **Historical** in an answer and on the page of the source. It then says what has changed and, if Kai knows it, which source holds today.

A click on a row opens the source with its details and short quotes. If the title differs from the official one, that one is shown as **Official title**.

![A source with its details and passages, here an example](../../assets/screenshots/atrion_kai/04-quelle.png)

### Earlier law

If you ask about today, Kai answers with what applies today. If you ask about the past, for example "What applied to a rent increase in 2019?", it also uses old versions. It first says what applies today, and then what applied at the time.

An old source is marked **Historical, no longer valid**, with a reference to the source that replaced it. If a rule has been decided but only applies later, it is marked **Not yet in force**. This changes by itself on the day the rule comes into force. Which old versions Kai knows depends on the knowledge file.

### Asking further and archiving

Within a conversation Kai still knows which records it was about: ask about a lease and simply go on, for example “And who lives there?”. Kai looks at them again for this, with your rights.

When you archive a conversation that Kai answered, it asks you how it was. **Archive without feedback** always works. If you archive it again later, your feedback stays. Click the chosen rating once more and archive, and it is gone.

Kai answers in the background, up to two questions at the same time. If other questions come before yours, it waits a moment. You can leave the page: the question stays, and the answer is there when you come back. If atrion cannot be reached for a moment, for example during a restart, the page keeps waiting and shows the answer as soon as it is there. If no answer comes, the reason stands below the question, with the button **Ask again**.

Kai shows short quotes of a source, never the whole document. If it is published on the web, a link leads to the original.

### Kai over REST and MCP

Programs and AI assistants such as Claude can ask Kai too, over the [REST API](../../api/grundlagen.md) or over [MCP](../../mcp/index.md), with the same sources:

| REST: `POST /api/atrion/v1/op/…` | MCP | What it does |
|---|---|---|
| `kai.ask` | `kai_ask` | Ask, and ask further with `conversation`. A new conversation can be about a record, passed in `about` as its kind (`lease`, `unit`, `property`, `contact`) and id. `country` and `canton` choose the country and the canton. `country` alone means all of Switzerland, `canton` alone works as before. `municipality` names the municipality with its FSO number. |
| `kai.conversation` | `kai_conversation` | Read one of your own conversations with all its answers |
| `kai.conversations` | `kai_conversations` | List and search your own conversations |
| `kai.archive` | `kai_archive` | Archive, with or without the person's feedback |
| `kai.restore` | `kai_restore` | Bring back from the archive |
| `kai.retry` | `kai_retry` | Ask the questions again that Kai could not answer |
| `kai.search` | `kai_search` | Find matching passages with a short quote and the source, without an answer of Kai. Here too, `country`, `canton` and `municipality` choose whose rules count. |
| `kai.sources` | `kai_sources` | List, search, filter (`art`, `origin`, `status`, `year`) and sort (`sort`, `descending`) the sources. `filters` says what can be chosen. Historical sources are included, except with `"historical": false`. |
| `kai.source` | `kai_source` | Read one source with its details and short quotes |

A question over REST:

```bash
curl https://kunde.atrion.ch/api/atrion/v1/op/kai.ask \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "How high may the deposit be?", "about": {"resource": "lease", "id": "<uuid>"}, "canton": "ZH"}'
```

The call waits up to two minutes for the answer. With `"wait": false` it returns at once, and `kai.conversation` reads the answer later. Asking further over MCP, without waiting:

```json
{"name": "kai_ask", "arguments": {"text": "And for business premises?", "conversation": "<uuid>", "wait": false}}
```

The answer names its sources (`sources`) and the cantons of its rules (`cantons`). `blocks` holds the text, with the same marks as on the page: `no_source` for a statement without a source, `unconfirmed` for details that are not in the source. A table (`kind`: `table`) has `columns`, `rows` and, if Kai draws it, `chart`. `bold` names the words in bold. If the rule is that of a municipality, the source names it as `municipality`.

The token acts with the rights and scopes of its person and sees only that person's own conversations. Read-only access can read conversations but cannot ask questions. Here too, only **atrion Administrator** writes house knowledge.

Once a conversation has read documents, e-mails or other texts from outside, Kai no longer searches the internet for questions asked by programs.

## Settings

![Configuration of Kai](../../assets/screenshots/atrion_kai/05-konfiguration.png)

| Setting under **Kai › Configuration** | Meaning |
|---|---|
| **Model** | The chat model that writes the answers. You choose from the models of your providers under **AI › Providers** that may receive personal data. |
| **Ask questions** | **Every atrion User** or **Only atrion Administrators** |
| **Country** | Only Switzerland can be chosen. |
| **Canton** | Whose cantonal rules count when no property is known and nothing else is chosen. Preset to the canton in the address of the company; **atrion Administrator** can set another one or empty the field: then all of Switzerland counts. |
| **Data of atrion** | Whether Kai looks up data, with the rights of the person who asks. It only reads and changes nothing. |
| **Documents** | Whether Kai finds documents and reads their text. It reads a scan only if atrion recognised the text in it. |
| **Inbox and e-mails** | Whether Kai reads the inbox, for people with the role **atrion Inbox** |
| **Accounting** | Whether Kai reads the accounting, for people with a role in the accounting of Odoo |
| **Internet** | Whether Kai searches the internet. This works with OpenAI and Azure Foundry. The provider charges for every search, and a question may need two. |
| **Sort passages with the model** | Whether the model sorts the 30 best passages of the first search before Kai reads the best 10. This is one more call to the provider for every question, it costs money and takes up to 8 seconds. Off at the start. |
| **Kai over MCP** | Whether AI assistants may ask Kai |
| **Replace knowledge.sqlite** | Loads a new knowledge file. Kai answers from it at once, and the previous one is kept until you confirm the new one. atrion first checks the whole file and tries a search in it. If that does not work, nothing changes. |
| **Confirm the new file**, **Back to the previous file** | Appear after loading. Confirming deletes the previous file, going back deletes the new one. Both apply only to the file you see: if somebody loaded another one meanwhile, reload the page and look again. |

**Configuration** also shows which knowledge file Kai uses: **Prepared** (when it was made), **Format**, **Embedding model** and the number of **Sources** and **Passages**. If you load several files one after the other without confirming, only the last new one and the one confirmed last stay.

The knowledge file is encrypted. Without the key on the server it cannot be opened. If the key is to change, confirm the new file first; only then does your hosting partner change the key: the previous file still needs the old one. After the change, Kai answers again as soon as a file with the new key is loaded.

Whoever runs the server does the same on the command line: show the state, load a file, confirm it or go back. With `--json` the result comes as JSON.

```bash
odoo atrion_kai -c odoo.conf -d <database> status
odoo atrion_kai -c odoo.conf -d <database> load knowledge.sqlite
odoo atrion_kai -c odoo.conf -d <database> confirm
odoo atrion_kai -c odoo.conf -d <database> back
```

## Access rights

Everyone who works in atrion may ask, unless you limit it to the administrators. In Kai you see only your own questions. Only their title, their country, canton and municipality, whether they are archived and your feedback can be changed, also over the interfaces of Odoo. Everything else is written by Kai alone. Only **atrion Administrator** sees the configuration.

**House knowledge** is written, changed and deleted only by **atrion Administrator**. Everybody else gets answers from it, but only if one of their teams works for that management unit. Once you archive a text, Kai no longer uses it, and you can bring it back. **Delete mistake** removes it for good. Earlier answers keep the short quote.

The audit logs everything that happens with Kai, so that it keeps getting better: every question and answer with the passages found, questions without an answer, errors, ratings, data looked up, searches and opened sources. **Kai › Log** shows these entries, also your feedback with its text. Only people who may read the audit see this menu item, and with it the questions of everyone else.

With a question, the question, the passages found and the data looked up go to the chosen provider. As long as no model is chosen, nothing goes out. A search on the internet goes on to the search engine of the provider. Kai does not send search terms with the name of a contact or an address.

Letters, e-mails, invoices and pages on the internet are written by others. Kai treats house knowledge the same way. So that a text in them cannot make Kai put your data into a search engine, only the questions you typed yourself in this conversation count for a search from then on. What Kai read or answered does not go into it. If you copy the text of someone else into your question, it counts as your question. When a program or an AI assistant asks over REST or MCP, Kai no longer searches the internet at all from then on.
