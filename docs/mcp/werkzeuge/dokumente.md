---
description: "MCP-Werkzeuge von atrion für Dokumente und Vorlagen: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Dokumente und Vorlagen

Dokumente ablegen, finden und herunterladen, aus Vorlagen erzeugen und die Vorlagen pflegen. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `document_add_signed` | schreibend | atrion User | Fügt einem erzeugten Dokument den Scan des unterschriebenen Dokuments hinzu, mit derselben Referenz. ([REST](../../api/referenz/dokumente/document_add_signed.md)) |
| `document_archive` | schreibend | atrion User | Archiviert ein Dokument. ([REST](../../api/referenz/dokumente/document_archive.md)) |
| `document_create` | schreibend | atrion User | Legt ein Dokument an. ([REST](../../api/referenz/dokumente/document_create.md)) |
| `document_download` | lesend | atrion User | Gibt die Datei eines Dokuments zurück, die aktuelle Fassung oder die von atrion erzeugte, in Base64. ([REST](../../api/referenz/dokumente/document_download.md)) |
| `document_generate` | schreibend | atrion User | Erzeugt ein Dokument aus einer freigegebenen Vorlage und legt es sofort als PDF/A ab, mit der Referenz auf der Seite, seiner Art und den Datensätzen, zu denen es gehört. ([REST](../../api/referenz/dokumente/document_generate.md)) |
| `document_generate_many` | schreibend | atrion User | Erzeugt bis zu 20 Dokumente auf einmal, alle oder keines, z. B. den Mietvertrag einer Wohnung und jenen ihres Parkplatzes. ([REST](../../api/referenz/dokumente/document_generate_many.md)) |
| `document_link` | schreibend | atrion User | Verknüpft ein Dokument mit weiteren Datensätzen seines Mandats, z. B. die Hausordnung einer Liegenschaft mit einem Objekt. ([REST](../../api/referenz/dokumente/document_link.md)) |
| `document_missing` | lesend | atrion User | Listet die Dokumente, die Datensätze haben sollen (document_target) und die fehlen, abgelaufen sind, bald ablaufen oder angefordert wurden. ([REST](../../api/referenz/dokumente/document_missing.md)) |
| `document_read` | lesend | atrion User | Liest ein Dokument über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/dokumente/document_read.md)) |
| `document_read_again` | schreibend | atrion User | Liest den Text eines Dokuments neu, innert Minuten im Hintergrund, z. B. nachdem der KI-Provider für Scans ausgefallen war oder das Erkennen von Scans eingeschaltet wurde. ([REST](../../api/referenz/dokumente/document_read_again.md)) |
| `document_request` | schreibend | atrion User | Fordert ein fehlendes Dokument per E-Mail bei einem Kontakt an. ([REST](../../api/referenz/dokumente/document_request.md)) |
| `document_search` | lesend | atrion User | Sucht Dokumente nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/dokumente/document_search.md)) |
| `document_text` | lesend | atrion User | Liest den Text eines Dokuments, z. B. eines PDF, in Teilen von 8000 Zeichen. ([REST](../../api/referenz/dokumente/document_text.md)) |
| `document_unlink` | schreibend | atrion User | Entfernt Verknüpfungen eines Dokuments. ([REST](../../api/referenz/dokumente/document_unlink.md)) |
| `document_update` | schreibend | atrion User | Ändert Felder des Dokuments. ([REST](../../api/referenz/dokumente/document_update.md)) |
| `document_template_archive` | schreibend | atrion Administrator | Archiviert eine Dokumentvorlage. ([REST](../../api/referenz/dokumente/document_template_archive.md)) |
| `document_template_create` | schreibend | atrion User | Legt eine Dokumentvorlage an. ([REST](../../api/referenz/dokumente/document_template_create.md)) |
| `document_template_delete_mistake` | schreibend | atrion Administrator | Löscht eine irrtümlich erfasste Dokumentvorlage endgültig: nur solange sie nie freigegeben war. ([REST](../../api/referenz/dokumente/document_template_delete_mistake.md)) |
| `document_template_new_version` | schreibend | atrion User | Beginnt die nächste Version einer freigegebenen Vorlage mit demselben Text, als Entwurf; Dokumente entstehen weiterhin aus der freigegebenen. ([REST](../../api/referenz/dokumente/document_template_new_version.md)) |
| `document_template_placeholders` | lesend | atrion User | Listet die Platzhalter auf, die eine Vorlage für eine Art von Datensatz verwenden darf. ([REST](../../api/referenz/dokumente/document_template_placeholders.md)) |
| `document_template_preview` | lesend | atrion User | Füllt den Arbeitstext einer Vorlage, auch eines Entwurfs, oder ihre freigegebene Version mit einem Datensatz und gibt das PDF zurück. ([REST](../../api/referenz/dokumente/document_template_preview.md)) |
| `document_template_read` | lesend | atrion User | Liest eine Dokumentvorlage über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/dokumente/document_template_read.md)) |
| `document_template_release` | schreibend | atrion Administrator | Gibt den Arbeitstext einer Vorlage frei: Ab jetzt entstehen Dokumente daraus. ([REST](../../api/referenz/dokumente/document_template_release.md)) |
| `document_template_search` | lesend | atrion User | Sucht Dokumentvorlagen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/dokumente/document_template_search.md)) |
| `document_template_update` | schreibend | atrion User | Ändert Felder der Dokumentvorlage. ([REST](../../api/referenz/dokumente/document_template_update.md)) |
| `document_enclosure_archive` | schreibend | atrion Administrator | Archiviert eine Beilage. ([REST](../../api/referenz/dokumente/document_enclosure_archive.md)) |
| `document_enclosure_create` | schreibend | atrion User | Legt eine Beilage an. ([REST](../../api/referenz/dokumente/document_enclosure_create.md)) |
| `document_enclosure_delete_mistake` | schreibend | atrion Administrator | Löscht eine irrtümlich erfasste Beilage endgültig: nur solange keine Vorlage sie hat. ([REST](../../api/referenz/dokumente/document_enclosure_delete_mistake.md)) |
| `document_enclosure_read` | lesend | atrion User | Liest eine Beilage über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/dokumente/document_enclosure_read.md)) |
| `document_enclosure_search` | lesend | atrion User | Sucht Beilagen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/dokumente/document_enclosure_search.md)) |
| `document_enclosure_update` | schreibend | atrion User | Ändert Felder der Beilage. ([REST](../../api/referenz/dokumente/document_enclosure_update.md)) |
| `document_target_archive` | schreibend | atrion Administrator | Archiviert ein benötigtes Dokument. ([REST](../../api/referenz/dokumente/document_target_archive.md)) |
| `document_target_create` | schreibend | atrion Administrator | Legt ein benötigtes Dokument an. ([REST](../../api/referenz/dokumente/document_target_create.md)) |
| `document_target_delete` | schreibend | atrion Administrator | Löscht ein verlangtes Dokument endgültig von der Liste; vorhandene Dokumente bleiben. ([REST](../../api/referenz/dokumente/document_target_delete.md)) |
| `document_target_read` | lesend | atrion User | Liest ein benötigtes Dokument über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/dokumente/document_target_read.md)) |
| `document_target_search` | lesend | atrion User | Sucht benötigte Dokumente nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/dokumente/document_target_search.md)) |
| `document_target_update` | schreibend | atrion Administrator | Ändert Felder des benötigten Dokuments. ([REST](../../api/referenz/dokumente/document_target_update.md)) |
