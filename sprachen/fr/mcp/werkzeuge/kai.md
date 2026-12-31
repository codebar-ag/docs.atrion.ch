---
description: "Outils MCP d'atrion pour Kai : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Interroger Kai et chercher dans le savoir sur la gérance immobilière suisse, avec les sources. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `calculate_index_rent` | lecture | atrion User | Calcule un loyer indexé pour un nouvel indice des prix à la consommation, repris du registre. ([REST](../../api/referenz/kai/calculate_index_rent.md)) |
| `calculate_inflation` | lecture | atrion User | Calcule de combien un loyer net non indexé peut augmenter pour compenser le renchérissement : au plus 40 pour cent de la hausse de l'indice des prix à la consommation, repris du registre. ([REST](../../api/referenz/kai/calculate_inflation.md)) |
| `calculate_reference_rate` | lecture | atrion User | Calcule de combien un loyer net peut augmenter ou doit baisser quand le taux hypothécaire de référence a bougé d'un pas de 0.25 point. ([REST](../../api/referenz/kai/calculate_reference_rate.md)) |
| `data_list` | lecture | atrion User | Les valeurs d'une liste de choix d'atrion, p. ex. les types de bail, les motifs de vacance ou les clés de répartition, avec leurs codes et ce qui en découle. ([REST](../../api/referenz/kai/data_list.md)) |
| `data_summary` | lecture | atrion User | Compte des enregistrements et additionne des montants, au total et par groupe : objets vacants par immeuble, loyers par mandat, baux qui se terminent par mois. ([REST](../../api/referenz/kai/data_summary.md)) |
| `kai_archive` | écriture | atrion_kai.group_kai | Archive une conversation avec Kai, avec ou sans avis de la personne. ([REST](../../api/referenz/kai/kai_archive.md)) |
| `kai_ask` | écriture | atrion_kai.group_kai | Interroge Kai, l'expert de la gérance immobilière suisse. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_configuration` | lecture | atrion Administrator | Affiche la configuration de Kai : son modèle, qui peut poser des questions, quel droit s'applique, ce que Kai peut lire et l'état de son fichier de connaissances. ([REST](../../api/referenz/kai/kai_configuration.md)) |
| `kai_configure` | écriture | atrion Administrator | Modifie la configuration de Kai. ([REST](../../api/referenz/kai/kai_configure.md)) |
| `kai_conversation` | lecture | atrion_kai.group_kai | Lit une des propres conversations de la personne avec Kai : chaque question avec sa réponse, ses sources, les affirmations sans source et le canton des règles. ([REST](../../api/referenz/kai/kai_conversation.md)) |
| `kai_conversations` | lecture | atrion_kai.group_kai | Liste les conversations avec Kai de la personne qui demande, jamais celles d'autrui. ([REST](../../api/referenz/kai/kai_conversations.md)) |
| `kai_restore` | écriture | atrion_kai.group_kai | Ressort une conversation avec Kai des archives. ([REST](../../api/referenz/kai/kai_restore.md)) |
| `kai_retry` | écriture | atrion_kai.group_kai | Pose à nouveau les questions d'une conversation auxquelles Kai n'a pas pu répondre, sans attendre : la réponse se lit avec kai.conversation. ([REST](../../api/referenz/kai/kai_retry.md)) |
| `kai_search` | lecture | atrion_kai.group_kai | Trouve des passages sur la gérance immobilière suisse dans le savoir de Kai : lois, arrêts, autorités, manuels et articles sur le bail, la propriété par étages, l'administration, la construction et l'évaluation. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | lecture | atrion_kai.group_kai | Montre une source de Kai : son origine, sa date, ce qui a changé dans la loi depuis et de courtes citations de ses passages. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | lecture | atrion_kai.group_kai | Liste les sources des connaissances de Kai avec type, titre, numéro, origine, date et statut, les plus récentes d'abord, et leur nombre par catégorie, thème, type, origine, statut et année. ([REST](../../api/referenz/kai/kai_sources.md)) |
| `record_history` | lecture | atrion User | Ce qui a changé sur un enregistrement et quand : chaque champ avec sa valeur avant et après, et des événements comme une activation. ([REST](../../api/referenz/kai/record_history.md)) |
| `record_messages` | lecture | atrion User | Les messages et e-mails d'un enregistrement : ce que des personnes ont écrit à son sujet ; ce qui a changé est dans record.history. ([REST](../../api/referenz/kai/record_messages.md)) |
| `record_tasks` | lecture | atrion User | Tâches ouvertes et rappels d'atrion avec leur échéance : avec resource et id ceux d'un enregistrement, sans eux les tâches de la personne qui demande. ([REST](../../api/referenz/kai/record_tasks.md)) |
