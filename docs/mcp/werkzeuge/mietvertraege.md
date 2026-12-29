---
description: "MCP-Werkzeuge von atrion für Mietverträge: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mietverträge

Mietverträge erfassen, aktivieren und kündigen, mit Mietpartei, Mietzins, Kaution, Bürgschaft, Mieterspiegel, Fristen und amtlichem Formular. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `lease_activate` | schreibend | atrion User | Aktiviert einen Mietvertrag im Entwurf zusammen mit den verknüpften Verträgen im Entwurf, alle oder keinen. ([REST](../../api/referenz/mietvertraege/lease_activate.md)) |
| `lease_archive` | schreibend | atrion Administrator | Archiviert einen Mietvertrag. ([REST](../../api/referenz/mietvertraege/lease_archive.md)) |
| `lease_capture` | schreibend | atrion User | Erfasst einen Mietvertrag in einem Durchgang: ein Vertrag je Objekt, verknüpft mit dem ersten, mit dem ersten Mietzins, der MWST-Option und den Bürgschaften, der Mietpartei und der Kaution. ([REST](../../api/referenz/mietvertraege/lease_capture.md)) |
| `lease_change_tenant` | schreibend | atrion User | Der aktive Mietvertrag geht ab einem Tag an eine andere Mietpartei über, z. B. nach einer Trennung von einem Paar an eine der beiden Personen. ([REST](../../api/referenz/mietvertraege/lease_change_tenant.md)) |
| `lease_create` | schreibend | atrion User | Legt einen Mietvertrag an. ([REST](../../api/referenz/mietvertraege/lease_create.md)) |
| `lease_deadlines` | lesend | atrion User | Listet die Fristen der aktiven Mietverträge auf: den Tag, auf den gekündigt wurde, das Ende einer Befristung und einer Mindestdauer, die nächste zuerst. ([REST](../../api/referenz/mietvertraege/lease_deadlines.md)) |
| `lease_delete_mistake` | schreibend | atrion Administrator | Löscht einen irrtümlich erfassten Mietvertrag endgültig: nur einen Entwurf, mit dem kein anderer Vertrag verknüpft ist, samt Mietpartei, Mietzinsen, Kaution und Bürgschaften. ([REST](../../api/referenz/mietvertraege/lease_delete_mistake.md)) |
| `lease_file_initial_form` | schreibend | atrion User | Füllt das amtliche Formular für den Anfangsmietzins aus (Art. 270 Abs. 2 OR), das am Tag der Unterzeichnung gilt, und legt es beim Mietvertrag und seiner Mietpartei ab. ([REST](../../api/referenz/mietvertraege/lease_file_initial_form.md)) |
| `lease_hand_over_initial_form` | schreibend | atrion User | Hält den Tag fest, an dem die Mietpartei das amtliche Formular erhielt, spätestens bei der Übernahme des Objekts. ([REST](../../api/referenz/mietvertraege/lease_hand_over_initial_form.md)) |
| `lease_move_out` | schreibend | atrion User | Hält den Auszug aus einem gekündigten Mietvertrag fest: den Tag der Rückgabe und die neue Adresse, gespeichert als Korrespondenzadresse mit ihrem ersten Tag bei den Kontakten der Mietpartei. ([REST](../../api/referenz/mietvertraege/lease_move_out.md)) |
| `lease_preview_initial_form` | lesend | atrion User | Füllt das amtliche Formular für den Anfangsmietzins eines Mietvertrags aus und gibt das PDF zurück oder alles, was fehlt. ([REST](../../api/referenz/mietvertraege/lease_preview_initial_form.md)) |
| `lease_read` | lesend | atrion User | Liest einen Mietvertrag über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/lease_read.md)) |
| `lease_rent_roll` | lesend | atrion User | Der Mieterspiegel an einem Stichtag: jedes Objekt mit Mietpartei, Mietzinsen, Differenz zum Soll-Mietzins und Referenzzinssatz oder warum und seit wann es leer steht, mit den Summen. ([REST](../../api/referenz/mietvertraege/lease_rent_roll.md)) |
| `lease_search` | lesend | atrion User | Sucht Mietverträge nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/lease_search.md)) |
| `lease_take_over_unit` | schreibend | atrion User | Übernimmt Bezeichnung, Nebenräume, Mitbenützung und Notiz des Objekts erneut in einen aktiven Mietvertrag, z. B. nachdem eine falsche Kellernummer am Objekt korrigiert wurde. ([REST](../../api/referenz/mietvertraege/lease_take_over_unit.md)) |
| `lease_terminate` | schreibend | atrion User | Kündigt einen aktiven Mietvertrag mit den angegebenen verknüpften Verträgen, alle oder keinen: Mietpartei und Belegung des Objekts enden an date_end. ([REST](../../api/referenz/mietvertraege/lease_terminate.md)) |
| `lease_termination_proposal` | lesend | atrion User | Was die Kündigung eines Mietvertrags braucht, bevor sie erfasst wird: das nächstmögliche Ende ab dem Eingangstag, Kündigungsfrist, Kündigungstermine und Mindestdauer, was das Gesetz verlangt, und die verknüpften Verträge, die mit ihm enden sollten. ([REST](../../api/referenz/mietvertraege/lease_termination_proposal.md)) |
| `lease_update` | schreibend | atrion User | Ändert Felder des Mietvertrags. ([REST](../../api/referenz/mietvertraege/lease_update.md)) |
| `lease_withdraw_termination` | schreibend | atrion User | Zieht die Kündigung eines noch laufenden Mietvertrags zurück: Vertrag, Mietpartei und Belegung des Objekts laufen weiter wie zuvor. ([REST](../../api/referenz/mietvertraege/lease_withdraw_termination.md)) |
| `lease_tenancy_correct` | schreibend | atrion User | Korrigiert eine falsch erfasste Mietpartei eines Vertrags, mit einem Vermerk, der Pflicht ist, auch in den verknüpften Verträgen. ([REST](../../api/referenz/mietvertraege/lease_tenancy_correct.md)) |
| `lease_tenancy_delete_mistake` | schreibend | atrion Administrator | Löscht eine irrtümlich erfasste Mietpartei eines Vertrags endgültig: nur den letzten Wechsel, die Mietpartei davor bleibt. ([REST](../../api/referenz/mietvertraege/lease_tenancy_delete_mistake.md)) |
| `lease_tenancy_read` | lesend | atrion User | Liest eine Mietpartei eines Mietvertrags über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/lease_tenancy_read.md)) |
| `lease_tenancy_search` | lesend | atrion User | Sucht Mietparteien der Verträge nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/lease_tenancy_search.md)) |
| `rent_correct` | schreibend | atrion User | Korrigiert einen falsch erfassten oder noch provisorischen Mietzins. ([REST](../../api/referenz/mietvertraege/rent_correct.md)) |
| `rent_create` | schreibend | atrion User | Legt einen Mietzins an. ([REST](../../api/referenz/mietvertraege/rent_create.md)) |
| `rent_delete_mistake` | schreibend | atrion Administrator | Löscht einen irrtümlich erfassten Mietzins endgültig: Der Mietzins davor gilt weiter; den ersten Mietzins nur, solange er der einzige eines Vertrags im Entwurf ist. ([REST](../../api/referenz/mietvertraege/rent_delete_mistake.md)) |
| `rent_read` | lesend | atrion User | Liest einen Mietzins über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/rent_read.md)) |
| `rent_search` | lesend | atrion User | Sucht Mietzinse nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/rent_search.md)) |
| `rent_set_definitive` | schreibend | atrion User | Setzt einen provisorischen Mietzins auf definitiv. ([REST](../../api/referenz/mietvertraege/rent_set_definitive.md)) |
| `lease_deposit_create` | schreibend | atrion User | Legt eine Kaution an. ([REST](../../api/referenz/mietvertraege/lease_deposit_create.md)) |
| `lease_deposit_delete_mistake` | schreibend | atrion Administrator | Löscht eine irrtümlich erfasste Kaution endgültig: Nichts verweist auf eine Kaution. ([REST](../../api/referenz/mietvertraege/lease_deposit_delete_mistake.md)) |
| `lease_deposit_pay` | schreibend | atrion User | Trägt ein, dass die Mietpartei die Kaution oder einen Teil davon geleistet hat: eine Zahlung, die Garantie oder die Police. ([REST](../../api/referenz/mietvertraege/lease_deposit_pay.md)) |
| `lease_deposit_read` | lesend | atrion User | Liest eine Kaution über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/lease_deposit_read.md)) |
| `lease_deposit_release` | schreibend | atrion User | Gibt eine Kaution frei. ([REST](../../api/referenz/mietvertraege/lease_deposit_release.md)) |
| `lease_deposit_reopen` | schreibend | atrion User | Nimmt die irrtümlich erfasste Freigabe einer Kaution zurück, mit einem Grund. ([REST](../../api/referenz/mietvertraege/lease_deposit_reopen.md)) |
| `lease_deposit_search` | lesend | atrion User | Sucht Kautionen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/lease_deposit_search.md)) |
| `lease_deposit_update` | schreibend | atrion User | Ändert Felder der Kaution. ([REST](../../api/referenz/mietvertraege/lease_deposit_update.md)) |
| `lease_guarantee_correct` | schreibend | atrion User | Korrigiert Betrag, Daten, Beendigungsgrund oder Notiz einer falsch erfassten Bürgschaft, mit einer Pflichtnotiz. ([REST](../../api/referenz/mietvertraege/lease_guarantee_correct.md)) |
| `lease_guarantee_create` | schreibend | atrion User | Legt eine Bürgschaft eines Mietvertrags an. ([REST](../../api/referenz/mietvertraege/lease_guarantee_create.md)) |
| `lease_guarantee_delete_mistake` | schreibend | atrion Administrator | Löscht eine irrtümlich erfasste Bürgschaft eines Mietvertrags endgültig: Nichts verweist auf eine Bürgschaft. ([REST](../../api/referenz/mietvertraege/lease_guarantee_delete_mistake.md)) |
| `lease_guarantee_end` | schreibend | atrion User | Beendet eine Bürgschaft auf einen Tag, mit einem Grund. ([REST](../../api/referenz/mietvertraege/lease_guarantee_end.md)) |
| `lease_guarantee_read` | lesend | atrion User | Liest eine Bürgschaft eines Mietvertrags über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/lease_guarantee_read.md)) |
| `lease_guarantee_search` | lesend | atrion User | Sucht Bürgschaften nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/lease_guarantee_search.md)) |
| `lease_termination_read` | lesend | atrion User | Liest eine Kündigung eines Mietvertrags über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/lease_termination_read.md)) |
| `lease_termination_search` | lesend | atrion User | Sucht Kündigungen von Mietverträgen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/lease_termination_search.md)) |
| `lease_form_read` | lesend | atrion User | Liest ein kantonales Formular für den Anfangsmietzins über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/lease_form_read.md)) |
| `lease_form_search` | lesend | atrion User | Sucht kantonale Formulare für den Anfangsmietzins nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/lease_form_search.md)) |
| `lease_form_duty_check` | lesend | atrion User | Sagt, ob ein an einem Tag unterzeichneter Mietvertrag dieses Objekts das amtliche Formular für den Anfangsmietzins braucht (Art. 270 Abs. 2 OR), und welches Formular das gültige ist. ([REST](../../api/referenz/mietvertraege/lease_form_duty_check.md)) |
| `lease_form_duty_read` | lesend | atrion User | Liest ein Gebiet mit Formularpflicht für den Anfangsmietzins über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/mietvertraege/lease_form_duty_read.md)) |
| `lease_form_duty_search` | lesend | atrion User | Sucht Gebiete mit Formularpflicht für den Anfangsmietzins nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/mietvertraege/lease_form_duty_search.md)) |
