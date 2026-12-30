---
description: "Référence de l'API atrion : Kai. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Interroger Kai et chercher dans le savoir sur la gérance immobilière suisse, avec les sources.

<div class="atrion-karten" markdown>
[**calculate_index_rent** `POST /op/calculate.index_rent` Calcule un loyer indexé pour un nouvel indice des prix à la consommation, repris du registre.](calculate_index_rent.md)
[**calculate_inflation** `POST /op/calculate.inflation` Calcule de combien un loyer net non indexé peut augmenter pour compenser le renchérissement : au plus 40 pour cent de la hausse de l'indice des prix à la consommation, repris du registre.](calculate_inflation.md)
[**calculate_reference_rate** `POST /op/calculate.reference_rate` Calcule de combien un loyer net peut augmenter ou doit baisser quand le taux hypothécaire de référence a bougé d'un pas de 0.25 point.](calculate_reference_rate.md)
[**data_list** `POST /op/data.list` Les valeurs d'une liste de choix d'atrion, p. ex. les types de bail, les motifs de vacance ou les clés de répartition, avec leurs codes et ce qui en découle.](data_list.md)
[**data_summary** `POST /op/data.summary` Compte des enregistrements et additionne des montants, au total et par groupe : objets vacants par immeuble, loyers par mandat, baux qui se terminent par mois.](data_summary.md)
[**kai_archive** `POST /op/kai.archive` Archive une conversation avec Kai, avec ou sans avis de la personne.](kai_archive.md)
[**kai_ask** `POST /op/kai.ask` Interroge Kai, l'expert de la gérance immobilière suisse.](kai_ask.md)
[**kai_configuration** `POST /op/kai.configuration` Affiche la configuration de Kai : son modèle, qui peut poser des questions, quel droit s'applique, ce que Kai peut lire et l'état de son fichier de connaissances.](kai_configuration.md)
[**kai_configure** `POST /op/kai.configure` Modifie la configuration de Kai.](kai_configure.md)
[**kai_conversation** `POST /op/kai.conversation` Lit une des propres conversations de la personne avec Kai : chaque question avec sa réponse, ses sources, les affirmations sans source et le canton des règles.](kai_conversation.md)
[**kai_conversations** `POST /op/kai.conversations` Liste les conversations avec Kai de la personne qui demande, jamais celles d'autrui.](kai_conversations.md)
[**kai_restore** `POST /op/kai.restore` Ressort une conversation avec Kai des archives.](kai_restore.md)
[**kai_retry** `POST /op/kai.retry` Pose à nouveau les questions d'une conversation auxquelles Kai n'a pas pu répondre, sans attendre : la réponse se lit avec kai.conversation.](kai_retry.md)
[**kai_search** `POST /op/kai.search` Trouve des passages sur la gérance immobilière suisse dans le savoir de Kai : lois, arrêts, autorités, manuels et articles sur le bail, la propriété par étages, l'administration, la construction et l'évaluation.](kai_search.md)
[**kai_source** `POST /op/kai.source` Montre une source de Kai : son origine, sa date, ce qui a changé dans la loi depuis et de courtes citations de ses passages.](kai_source.md)
[**kai_sources** `POST /op/kai.sources` Liste les sources des connaissances de Kai avec type, titre, numéro, origine, date et statut, les plus récentes d'abord, et leur nombre par catégorie, thème, type, origine, statut et année.](kai_sources.md)
[**record_history** `POST /op/record.history` Ce qui a changé sur un enregistrement et quand : chaque champ avec sa valeur avant et après, et des événements comme une activation.](record_history.md)
[**record_messages** `POST /op/record.messages` Les messages et e-mails d'un enregistrement : ce que des personnes ont écrit à son sujet ; ce qui a changé est dans record.history.](record_messages.md)
[**record_tasks** `POST /op/record.tasks` Tâches ouvertes et rappels d'atrion avec leur échéance : avec resource et id ceux d'un enregistrement, sans eux les tâches de la personne qui demande.](record_tasks.md)
</div>
