---
description: "atrion API reference: Kai. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Ask Kai and search the knowledge of Swiss real estate management, with sources.

<div class="atrion-karten" markdown>
[**calculate_index_rent** `POST /op/calculate.index_rent` Calculates an index-linked rent for a new consumer price index, which it takes from the register.](calculate_index_rent.md)
[**calculate_inflation** `POST /op/calculate.inflation` Calculates how much a net rent that is not index-linked may rise to make up for inflation: at most 40 percent of the rise of the consumer price index, which it takes from the register.](calculate_inflation.md)
[**calculate_reference_rate** `POST /op/calculate.reference_rate` Calculates how much a net rent may rise or has to fall when the mortgage reference interest rate moved by one step of 0.25 points.](calculate_reference_rate.md)
[**data_list** `POST /op/data.list` The values of one selection list of atrion, e.g. the lease types, vacancy reasons or allocation keys, with their codes and what follows from them.](data_list.md)
[**data_summary** `POST /op/data.summary` Counts records and adds up amounts, in all and by group: vacant units by property, rents by mandate, leases that end by month.](data_summary.md)
[**kai_archive** `POST /op/kai.archive` Archives a conversation with Kai, with or without feedback of the person.](kai_archive.md)
[**kai_ask** `POST /op/kai.ask` Asks Kai, the expert for Swiss real estate management.](kai_ask.md)
[**kai_configuration** `POST /op/kai.configuration` Shows the configuration of Kai: its model, who may ask, whose law counts, what Kai may read, and the state of its knowledge file.](kai_configuration.md)
[**kai_configure** `POST /op/kai.configure` Changes the configuration of Kai.](kai_configure.md)
[**kai_conversation** `POST /op/kai.conversation` Reads one of the person's own conversations with Kai: every question with its answer, its sources, the statements without a source and the canton of the rules.](kai_conversation.md)
[**kai_conversations** `POST /op/kai.conversations` Lists the conversations with Kai of the person who asks, nobody else's.](kai_conversations.md)
[**kai_restore** `POST /op/kai.restore` Takes a conversation with Kai out of the archive.](kai_restore.md)
[**kai_retry** `POST /op/kai.retry` Asks the questions of a conversation that Kai could not answer again, without waiting: read the answer with kai.conversation.](kai_retry.md)
[**kai_search** `POST /op/kai.search` Finds passages about Swiss real estate management in the knowledge of Kai: laws, rulings, authorities, textbooks and articles on tenancy, condominium, administration, construction and valuation.](kai_search.md)
[**kai_source** `POST /op/kai.source` Shows one source of Kai: where it is from, its date, what changed in the law since and short quotes of its passages.](kai_source.md)
[**kai_sources** `POST /op/kai.sources` Lists the sources in the knowledge of Kai with their art, title, number, origin, date and status, the newest first, and how many there are of each kind, topic, art, origin, status and year.](kai_sources.md)
[**record_history** `POST /op/record.history` What changed on a record and when: every field with its value before and after, and events such as an activation.](record_history.md)
[**record_messages** `POST /op/record.messages` The messages and e-mails on a record: what people wrote to or about it; what changed is in record.history.](record_messages.md)
[**record_tasks** `POST /op/record.tasks` Open tasks and reminders of atrion with their due day: with resource and id those of one record, without them the tasks of the person who asks.](record_tasks.md)
</div>
