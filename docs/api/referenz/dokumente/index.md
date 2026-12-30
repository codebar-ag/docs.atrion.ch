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
[**document_link** `POST /documents/{id}/link` Verknüpft ein Dokument mit weiteren Datensätzen seines Mandats, z. B. die Hausordnung einer Liegenschaft mit einem Objekt.](document_link.md)
[**document_read_again** `POST /documents/{id}/read_again` Liest den Text eines Dokuments neu, innert Minuten im Hintergrund, z. B. nachdem der KI-Provider für Scans ausgefallen war oder das Erkennen von Scans eingeschaltet wurde.](document_read_again.md)
[**document_text** `POST /documents/{id}/text` Liest den Text eines Dokuments, z. B. eines PDF, in Teilen von 8000 Zeichen.](document_text.md)
[**document_unlink** `POST /documents/{id}/unlink` Entfernt Verknüpfungen eines Dokuments.](document_unlink.md)
[**document_generate** `POST /op/document.generate` Erzeugt ein Dokument aus einer freigegebenen Vorlage und legt es sofort als PDF/A ab, mit der Referenz auf der Seite, seiner Art und den Datensätzen, zu denen es gehört.](document_generate.md)
[**document_generate_many** `POST /op/document.generate_many` Erzeugt bis zu 20 Dokumente auf einmal, alle oder keines, z. B. den Mietvertrag einer Wohnung und jenen ihres Parkplatzes.](document_generate_many.md)
[**document_missing** `POST /op/document.missing` Listet die Dokumente, die Datensätze haben sollen (document_target) und die fehlen, abgelaufen sind, bald ablaufen oder angefordert wurden.](document_missing.md)
[**document_request** `POST /op/document.request` Fordert ein fehlendes Dokument per E-Mail bei einem Kontakt an.](document_request.md)
[**document_template_search** `GET /document_templates` Sucht Dokumentvorlagen nach Filter, Freitext und Sortierung.](document_template_search.md)
[**document_template_create** `POST /document_templates` Legt eine Dokumentvorlage an.](document_template_create.md)
[**document_template_read** `GET /document_templates/{id}` Liest eine Dokumentvorlage über die Id, mit allen Feldern, die die API zeigt.](document_template_read.md)
[**document_template_update** `PATCH /document_templates/{id}` Ändert Felder der Dokumentvorlage.](document_template_update.md)
[**document_template_archive** `POST /document_templates/{id}/archive` Archiviert eine Dokumentvorlage.](document_template_archive.md)
[**document_template_delete_mistake** `POST /document_templates/{id}/delete_mistake` Löscht eine irrtümlich erfasste Dokumentvorlage endgültig: nur solange sie nie freigegeben war.](document_template_delete_mistake.md)
[**document_template_new_version** `POST /document_templates/{id}/new_version` Beginnt die nächste Version einer freigegebenen Vorlage mit demselben Text, als Entwurf; Dokumente entstehen weiterhin aus der freigegebenen.](document_template_new_version.md)
[**document_template_preview** `POST /document_templates/{id}/preview` Füllt den Arbeitstext einer Vorlage, auch eines Entwurfs, oder ihre freigegebene Version mit einem Datensatz und gibt das PDF zurück.](document_template_preview.md)
[**document_template_release** `POST /document_templates/{id}/release` Gibt den Arbeitstext einer Vorlage frei: Ab jetzt entstehen Dokumente daraus.](document_template_release.md)
[**document_template_placeholders** `POST /op/document_template.placeholders` Listet die Platzhalter auf, die eine Vorlage für eine Art von Datensatz verwenden darf.](document_template_placeholders.md)
[**document_enclosure_search** `GET /document_enclosures` Sucht Beilagen nach Filter, Freitext und Sortierung.](document_enclosure_search.md)
[**document_enclosure_create** `POST /document_enclosures` Legt eine Beilage an.](document_enclosure_create.md)
[**document_enclosure_read** `GET /document_enclosures/{id}` Liest eine Beilage über die Id, mit allen Feldern, die die API zeigt.](document_enclosure_read.md)
[**document_enclosure_update** `PATCH /document_enclosures/{id}` Ändert Felder der Beilage.](document_enclosure_update.md)
[**document_enclosure_archive** `POST /document_enclosures/{id}/archive` Archiviert eine Beilage.](document_enclosure_archive.md)
[**document_enclosure_delete_mistake** `POST /document_enclosures/{id}/delete_mistake` Löscht eine irrtümlich erfasste Beilage endgültig: nur solange keine Vorlage sie hat.](document_enclosure_delete_mistake.md)
[**document_target_search** `GET /document_targets` Sucht benötigte Dokumente nach Filter, Freitext und Sortierung.](document_target_search.md)
[**document_target_create** `POST /document_targets` Legt ein benötigtes Dokument an.](document_target_create.md)
[**document_target_read** `GET /document_targets/{id}` Liest ein benötigtes Dokument über die Id, mit allen Feldern, die die API zeigt.](document_target_read.md)
[**document_target_update** `PATCH /document_targets/{id}` Ändert Felder des benötigten Dokuments.](document_target_update.md)
[**document_target_archive** `POST /document_targets/{id}/archive` Archiviert ein benötigtes Dokument.](document_target_archive.md)
[**document_target_delete** `POST /document_targets/{id}/delete` Löscht ein verlangtes Dokument endgültig von der Liste; vorhandene Dokumente bleiben.](document_target_delete.md)
</div>
