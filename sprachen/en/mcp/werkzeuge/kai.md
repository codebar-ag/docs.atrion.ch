---
description: "atrion MCP tools for Kai: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Ask Kai and search the knowledge of Swiss real estate management, with sources. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `calculate_index_rent` | reading | atrion User | Calculates an index-linked rent for a new consumer price index, which it takes from the register. ([REST](../../api/referenz/kai/calculate_index_rent.md)) |
| `calculate_inflation` | reading | atrion User | Calculates how much a net rent that is not index-linked may rise to make up for inflation: at most 40 percent of the rise of the consumer price index, which it takes from the register. ([REST](../../api/referenz/kai/calculate_inflation.md)) |
| `calculate_reference_rate` | reading | atrion User | Calculates how much a net rent may rise or has to fall when the mortgage reference interest rate moved by one step of 0.25 points. ([REST](../../api/referenz/kai/calculate_reference_rate.md)) |
| `data_list` | reading | atrion User | The values of one selection list of atrion, e.g. the lease types, vacancy reasons or allocation keys, with their codes and what follows from them. ([REST](../../api/referenz/kai/data_list.md)) |
| `data_summary` | reading | atrion User | Counts records and adds up amounts, in all and by group: vacant units by property, rents by mandate, leases that end by month. ([REST](../../api/referenz/kai/data_summary.md)) |
| `kai_archive` | writing | atrion_kai.group_kai | Archives a conversation with Kai, with or without feedback of the person. ([REST](../../api/referenz/kai/kai_archive.md)) |
| `kai_ask` | writing | atrion_kai.group_kai | Asks Kai, the expert for Swiss real estate management. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_configuration` | reading | atrion Administrator | Shows the configuration of Kai: its model, who may ask, whose law counts, what Kai may read, and the state of its knowledge file. ([REST](../../api/referenz/kai/kai_configuration.md)) |
| `kai_configure` | writing | atrion Administrator | Changes the configuration of Kai. ([REST](../../api/referenz/kai/kai_configure.md)) |
| `kai_conversation` | reading | atrion_kai.group_kai | Reads one of the person's own conversations with Kai: every question with its answer, its sources, the statements without a source and the canton of the rules. ([REST](../../api/referenz/kai/kai_conversation.md)) |
| `kai_conversations` | reading | atrion_kai.group_kai | Lists the conversations with Kai of the person who asks, nobody else's. ([REST](../../api/referenz/kai/kai_conversations.md)) |
| `kai_restore` | writing | atrion_kai.group_kai | Takes a conversation with Kai out of the archive. ([REST](../../api/referenz/kai/kai_restore.md)) |
| `kai_retry` | writing | atrion_kai.group_kai | Asks the questions of a conversation that Kai could not answer again, without waiting: read the answer with kai.conversation. ([REST](../../api/referenz/kai/kai_retry.md)) |
| `kai_search` | reading | atrion_kai.group_kai | Finds passages about Swiss real estate management in the knowledge of Kai: laws, rulings, authorities, textbooks and articles on tenancy, condominium, administration, construction and valuation. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | reading | atrion_kai.group_kai | Shows one source of Kai: where it is from, its date, what changed in the law since and short quotes of its passages. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | reading | atrion_kai.group_kai | Lists the sources in the knowledge of Kai with their art, title, number, origin, date and status, the newest first, and how many there are of each kind, topic, art, origin, status and year. ([REST](../../api/referenz/kai/kai_sources.md)) |
| `record_history` | reading | atrion User | What changed on a record and when: every field with its value before and after, and events such as an activation. ([REST](../../api/referenz/kai/record_history.md)) |
| `record_messages` | reading | atrion User | The messages and e-mails on a record: what people wrote to or about it; what changed is in record.history. ([REST](../../api/referenz/kai/record_messages.md)) |
| `record_tasks` | reading | atrion User | Open tasks and reminders of atrion with their due day: with resource and id those of one record, without them the tasks of the person who asks. ([REST](../../api/referenz/kai/record_tasks.md)) |
