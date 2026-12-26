---
description: "atrion API-Referenz: Dokumente und Vorlagen. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Dokumente und Vorlagen

Dokumente ablegen, finden und herunterladen, aus Vorlagen erzeugen und die Vorlagen pflegen.

<div class="atrion-karten" markdown>
[**document_search** `GET /documents` Sucht Dokumente nach Filter, Freitext und Sortierung.](document_search.md)
[**document_create** `POST /documents` Legt ein Dokument an.](document_create.md)
[**document_read** `GET /documents/{id}` Liest ein Dokument über die Id, mit allen Feldern, die die API zeigt.](document_read.md)
[**document_update** `PATCH /documents/{id}` Ändert Felder des Dokuments.](document_update.md)
[**document_add_signed** `POST /documents/{id}/add_signed` Fügt einem erzeugten Dokument den Scan des unterschriebenen Dokuments hinzu, mit derselben Referenz.](document_add_signed.md)
[**document_archive** `POST /documents/{id}/archive` Archiviert ein Dokument.](document_archive.md)
[**document_download** `POST /documents/{id}/download` Gibt die Datei eines Dokuments zurück, die aktuelle Fassung oder die von atrion erzeugte, in Base64.](document_download.md)
[**document_link** `POST /documents/{id}/link` Verknüpft ein Dokument mit weiteren Datensätzen seines Mandats, z. B.](document_link.md)
[**document_unlink** `POST /documents/{id}/unlink` Entfernt Verknüpfungen eines Dokuments.](document_unlink.md)
[**document_generate** `POST /op/document.generate` Erzeugt ein Dokument aus einer freigegebenen Vorlage und legt es sofort als PDF/A ab, mit der Referenz auf der Seite, seiner Art und den Datensätzen, zu denen es gehört.](document_generate.md)
[**document_template_search** `GET /document_templates` Sucht Dokumentvorlagen nach Filter, Freitext und Sortierung.](document_template_search.md)
[**document_template_create** `POST /document_templates` Legt eine Dokumentvorlage an.](document_template_create.md)
[**document_template_read** `GET /document_templates/{id}` Liest eine Dokumentvorlage über die Id, mit allen Feldern, die die API zeigt.](document_template_read.md)
[**document_template_update** `PATCH /document_templates/{id}` Ändert Felder der Dokumentvorlage.](document_template_update.md)
[**document_template_archive** `POST /document_templates/{id}/archive` Archiviert eine Dokumentvorlage.](document_template_archive.md)
[**document_template_preview** `POST /document_templates/{id}/preview` Füllt den Arbeitstext einer Vorlage, auch eines Entwurfs, oder ihre freigegebene Version mit einem Datensatz und gibt das PDF zurück.](document_template_preview.md)
[**document_template_release** `POST /document_templates/{id}/release` Gibt den Arbeitstext einer Vorlage frei: Ab jetzt entstehen Dokumente daraus.](document_template_release.md)
[**document_template_placeholders** `POST /op/document_template.placeholders` Listet die Platzhalter auf, die eine Vorlage für eine Art von Datensatz verwenden darf.](document_template_placeholders.md)
</div>
