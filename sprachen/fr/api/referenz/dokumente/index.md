---
description: "Référence de l'API atrion : Documents et modèles. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Documents et modèles

Classer, trouver et télécharger des documents, les générer à partir de modèles et gérer les modèles.

<div class="atrion-karten" markdown>
[**document_search** `GET /documents` Recherche les documents par filtre, texte libre et tri.](document_search.md)
[**document_create** `POST /documents` Crée un document.](document_create.md)
[**document_read** `GET /documents/{id}` Lit un document par son id, avec tous les champs que l'API affiche.](document_read.md)
[**document_update** `PATCH /documents/{id}` Modifie des champs du document.](document_update.md)
[**document_add_signed** `POST /documents/{id}/add_signed` Ajoute à un document généré le scan du document signé, avec la même référence.](document_add_signed.md)
[**document_archive** `POST /documents/{id}/archive` Archive un document.](document_archive.md)
[**document_download** `POST /documents/{id}/download` Renvoie le fichier d'un document, la version actuelle ou celle générée par atrion, en base64.](document_download.md)
[**document_link** `POST /documents/{id}/link` Lie un document à d'autres enregistrements de son mandat, p. ex. le règlement de maison d'un immeuble à un objet.](document_link.md)
[**document_read_again** `POST /documents/{id}/read_again` Relit le texte d'un document, en quelques minutes en arrière-plan, p. ex. après une panne du fournisseur d'IA pour les scans ou l'activation de la reconnaissance des scans.](document_read_again.md)
[**document_text** `POST /documents/{id}/text` Lit le texte d'un document, p. ex. d'un PDF, par parties de 8000 caractères.](document_text.md)
[**document_unlink** `POST /documents/{id}/unlink` Supprime des liens d'un document.](document_unlink.md)
[**document_generate** `POST /op/document.generate` Génère un document à partir d'un modèle validé et le classe aussitôt en PDF/A, avec sa référence sur la page, son type et les enregistrements auxquels il appartient.](document_generate.md)
[**document_generate_many** `POST /op/document.generate_many` Génère jusqu'à 20 documents en une fois, tous ou aucun, p. ex. le bail d'un appartement et celui de sa place de parc.](document_generate_many.md)
[**document_missing** `POST /op/document.missing` Liste les documents que des enregistrements doivent avoir (document_target) et qui manquent, sont échus, arrivent bientôt à échéance ou ont été demandés.](document_missing.md)
[**document_request** `POST /op/document.request` Demande un document manquant à un contact par e-mail.](document_request.md)
[**document_template_search** `GET /document_templates` Recherche les modèles de documents par filtre, texte libre et tri.](document_template_search.md)
[**document_template_create** `POST /document_templates` Crée un modèle de document.](document_template_create.md)
[**document_template_read** `GET /document_templates/{id}` Lit un modèle de document par son id, avec tous les champs que l'API affiche.](document_template_read.md)
[**document_template_update** `PATCH /document_templates/{id}` Modifie des champs du modèle de document.](document_template_update.md)
[**document_template_archive** `POST /document_templates/{id}/archive` Archive un modèle de document.](document_template_archive.md)
[**document_template_delete_mistake** `POST /document_templates/{id}/delete_mistake` Supprime définitivement un modèle de document saisi par erreur : seulement s'il n'a jamais été validé.](document_template_delete_mistake.md)
[**document_template_new_version** `POST /document_templates/{id}/new_version` Commence la version suivante d'un modèle validé avec le même texte, comme brouillon ; les documents viennent toujours de la version validée.](document_template_new_version.md)
[**document_template_preview** `POST /document_templates/{id}/preview` Remplit le texte de travail d'un modèle, aussi d'un brouillon, ou sa version validée avec un enregistrement et renvoie le PDF.](document_template_preview.md)
[**document_template_release** `POST /document_templates/{id}/release` Valide le texte de travail d'un modèle : dès maintenant, les documents en sont créés.](document_template_release.md)
[**document_template_placeholders** `POST /op/document_template.placeholders` Liste les champs qu'un modèle pour un type d'enregistrement peut utiliser.](document_template_placeholders.md)
[**document_enclosure_search** `GET /document_enclosures` Recherche les annexes par filtre, texte libre et tri.](document_enclosure_search.md)
[**document_enclosure_create** `POST /document_enclosures` Crée une annexe.](document_enclosure_create.md)
[**document_enclosure_read** `GET /document_enclosures/{id}` Lit une annexe par son id, avec tous les champs que l'API affiche.](document_enclosure_read.md)
[**document_enclosure_update** `PATCH /document_enclosures/{id}` Modifie des champs de l'annexe.](document_enclosure_update.md)
[**document_enclosure_archive** `POST /document_enclosures/{id}/archive` Archive une annexe.](document_enclosure_archive.md)
[**document_enclosure_delete_mistake** `POST /document_enclosures/{id}/delete_mistake` Supprime définitivement une annexe saisie par erreur : seulement tant qu'aucun modèle ne l'utilise.](document_enclosure_delete_mistake.md)
[**document_target_search** `GET /document_targets` Recherche les documents requis par filtre, texte libre et tri.](document_target_search.md)
[**document_target_create** `POST /document_targets` Crée un document requis.](document_target_create.md)
[**document_target_read** `GET /document_targets/{id}` Lit un document requis par son id, avec tous les champs que l'API affiche.](document_target_read.md)
[**document_target_update** `PATCH /document_targets/{id}` Modifie des champs du document requis.](document_target_update.md)
[**document_target_archive** `POST /document_targets/{id}/archive` Archive un document requis.](document_target_archive.md)
[**document_target_delete** `POST /document_targets/{id}/delete` Supprime définitivement un document requis de la liste ; les documents existants restent.](document_target_delete.md)
</div>
