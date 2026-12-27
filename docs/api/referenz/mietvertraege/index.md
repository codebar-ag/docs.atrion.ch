---
description: "atrion API-Referenz: Mietverträge. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Mietverträge

Mietverträge erfassen, aktivieren und kündigen, mit Mietpartei, Mietzins, Kaution, Bürgschaft, Mieterspiegel, Fristen und amtlichem Formular.

<div class="atrion-karten" markdown>
[**lease_search** `GET /leases` Sucht Mietverträge nach Filter, Freitext und Sortierung.](lease_search.md)
[**lease_create** `POST /leases` Legt einen Mietvertrag an.](lease_create.md)
[**lease_read** `GET /leases/{id}` Liest einen Mietvertrag über die Id, mit allen Feldern, die die API zeigt.](lease_read.md)
[**lease_update** `PATCH /leases/{id}` Ändert Felder des Mietvertrags.](lease_update.md)
[**lease_activate** `POST /leases/{id}/activate` Aktiviert einen Mietvertrag im Entwurf zusammen mit den verknüpften Verträgen im Entwurf, alle oder keinen.](lease_activate.md)
[**lease_archive** `POST /leases/{id}/archive` Archiviert einen Mietvertrag.](lease_archive.md)
[**lease_change_tenant** `POST /leases/{id}/change_tenant` Der aktive Mietvertrag geht ab einem Tag an eine andere Mietpartei über, z. B.](lease_change_tenant.md)
[**lease_file_initial_form** `POST /leases/{id}/file_initial_form` Füllt das amtliche Formular für den Anfangsmietzins aus (Art.](lease_file_initial_form.md)
[**lease_hand_over_initial_form** `POST /leases/{id}/hand_over_initial_form` Hält den Tag fest, an dem die Mietpartei das amtliche Formular erhielt, spätestens bei der Übernahme des Objekts.](lease_hand_over_initial_form.md)
[**lease_move_out** `POST /leases/{id}/move_out` Hält den Auszug aus einem gekündigten Mietvertrag fest: den Tag der Rückgabe und die neue Adresse, gespeichert als Korrespondenzadresse mit ihrem ersten Tag bei den Kontakten der Mietpartei.](lease_move_out.md)
[**lease_preview_initial_form** `POST /leases/{id}/preview_initial_form` Füllt das amtliche Formular für den Anfangsmietzins eines Mietvertrags aus und gibt das PDF zurück oder alles, was fehlt.](lease_preview_initial_form.md)
[**lease_take_over_unit** `POST /leases/{id}/take_over_unit` Übernimmt Bezeichnung, Nebenräume, Mitbenützung und Notiz des Objekts erneut in einen aktiven Mietvertrag, z. B.](lease_take_over_unit.md)
[**lease_terminate** `POST /leases/{id}/terminate` Kündigt einen aktiven Mietvertrag mit den angegebenen verknüpften Verträgen, alle oder keinen: Mietpartei und Belegung des Objekts enden an date_end.](lease_terminate.md)
[**lease_termination_proposal** `POST /leases/{id}/termination_proposal` Was die Kündigung eines Mietvertrags braucht, bevor sie erfasst wird: das nächstmögliche Ende ab dem Eingangstag, Kündigungsfrist, Kündigungstermine und Mindestdauer, was das Gesetz verlangt, und die verknüpften Verträge, die mit ihm enden sollten.](lease_termination_proposal.md)
[**lease_withdraw_termination** `POST /leases/{id}/withdraw_termination` Zieht die Kündigung eines noch laufenden Mietvertrags zurück: Vertrag, Mietpartei und Belegung des Objekts laufen weiter wie zuvor.](lease_withdraw_termination.md)
[**lease_capture** `POST /op/lease.capture` Erfasst einen Mietvertrag in einem Durchgang: ein Vertrag je Objekt, verknüpft mit dem ersten, mit dem ersten Mietzins, der MWST-Option und den Bürgschaften, der Mietpartei und der Kaution.](lease_capture.md)
[**lease_deadlines** `POST /op/lease.deadlines` Listet die Fristen der aktiven Mietverträge auf: den Tag, auf den gekündigt wurde, das Ende einer Befristung und einer Mindestdauer.](lease_deadlines.md)
[**lease_rent_roll** `POST /op/lease.rent_roll` Der Mieterspiegel an einem Stichtag: jedes Objekt mit Mietpartei, Mietzinsen, Differenz zum Soll-Mietzins und Referenzzinssatz oder warum und seit wann es leer steht, mit den Summen.](lease_rent_roll.md)
[**lease_tenancy_search** `GET /lease_tenancies` Sucht Mietparteien der Verträge nach Filter, Freitext und Sortierung.](lease_tenancy_search.md)
[**lease_tenancy_read** `GET /lease_tenancies/{id}` Liest eine Mietpartei eines Mietvertrags über die Id, mit allen Feldern, die die API zeigt.](lease_tenancy_read.md)
[**lease_tenancy_correct** `POST /lease_tenancies/{id}/correct` Korrigiert eine falsch erfasste Mietpartei eines Vertrags, mit einem Vermerk, der Pflicht ist, auch in den verknüpften Verträgen.](lease_tenancy_correct.md)
[**rent_search** `GET /rents` Sucht Mietzinse nach Filter, Freitext und Sortierung.](rent_search.md)
[**rent_create** `POST /rents` Legt einen Mietzins an.](rent_create.md)
[**rent_read** `GET /rents/{id}` Liest einen Mietzins über die Id, mit allen Feldern, die die API zeigt.](rent_read.md)
[**rent_correct** `POST /rents/{id}/correct` Korrigiert einen falsch erfassten oder noch provisorischen Mietzins.](rent_correct.md)
[**rent_set_definitive** `POST /rents/{id}/set_definitive` Setzt einen provisorischen Mietzins auf definitiv.](rent_set_definitive.md)
[**lease_deposit_search** `GET /lease_deposits` Sucht Kautionen nach Filter, Freitext und Sortierung.](lease_deposit_search.md)
[**lease_deposit_create** `POST /lease_deposits` Legt eine Kaution an.](lease_deposit_create.md)
[**lease_deposit_read** `GET /lease_deposits/{id}` Liest eine Kaution über die Id, mit allen Feldern, die die API zeigt.](lease_deposit_read.md)
[**lease_deposit_update** `PATCH /lease_deposits/{id}` Ändert Felder der Kaution.](lease_deposit_update.md)
[**lease_deposit_pay** `POST /lease_deposits/{id}/pay` Trägt ein, dass die Mietpartei die Kaution oder einen Teil davon geleistet hat: eine Zahlung, die Garantie oder die Police.](lease_deposit_pay.md)
[**lease_deposit_release** `POST /lease_deposits/{id}/release` Gibt eine Kaution frei.](lease_deposit_release.md)
[**lease_deposit_reopen** `POST /lease_deposits/{id}/reopen` Nimmt die irrtümlich erfasste Freigabe einer Kaution zurück, mit einem Grund.](lease_deposit_reopen.md)
[**lease_guarantee_search** `GET /lease_guarantees` Sucht Bürgschaften nach Filter, Freitext und Sortierung.](lease_guarantee_search.md)
[**lease_guarantee_create** `POST /lease_guarantees` Legt eine Bürgschaft eines Mietvertrags an.](lease_guarantee_create.md)
[**lease_guarantee_read** `GET /lease_guarantees/{id}` Liest eine Bürgschaft eines Mietvertrags über die Id, mit allen Feldern, die die API zeigt.](lease_guarantee_read.md)
[**lease_guarantee_correct** `POST /lease_guarantees/{id}/correct` Korrigiert Betrag, Daten oder Bemerkung einer falsch erfassten Bürgschaft, mit einem Vermerk, der Pflicht ist.](lease_guarantee_correct.md)
[**lease_guarantee_end** `POST /lease_guarantees/{id}/end` Beendet eine Bürgschaft an einem Tag.](lease_guarantee_end.md)
[**lease_termination_search** `GET /lease_terminations` Sucht Kündigungen von Mietverträgen nach Filter, Freitext und Sortierung.](lease_termination_search.md)
[**lease_termination_read** `GET /lease_terminations/{id}` Liest eine Kündigung eines Mietvertrags über die Id, mit allen Feldern, die die API zeigt.](lease_termination_read.md)
[**lease_form_search** `GET /lease_forms` Sucht kantonale Formulare für den Anfangsmietzins nach Filter, Freitext und Sortierung.](lease_form_search.md)
[**lease_form_read** `GET /lease_forms/{id}` Liest ein kantonales Formular für den Anfangsmietzins über die Id, mit allen Feldern, die die API zeigt.](lease_form_read.md)
[**lease_form_duty_search** `GET /lease_form_duties` Sucht Gebiete mit Formularpflicht für den Anfangsmietzins nach Filter, Freitext und Sortierung.](lease_form_duty_search.md)
[**lease_form_duty_read** `GET /lease_form_duties/{id}` Liest ein Gebiet mit Formularpflicht für den Anfangsmietzins über die Id, mit allen Feldern, die die API zeigt.](lease_form_duty_read.md)
[**lease_form_duty_check** `POST /op/lease_form_duty.check` Sagt, ob ein an einem Tag unterzeichneter Mietvertrag dieses Objekts das amtliche Formular für den Anfangsmietzins braucht (Art.](lease_form_duty_check.md)
</div>
