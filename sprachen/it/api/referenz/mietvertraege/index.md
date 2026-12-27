---
description: "Riferimento dell'API di atrion: Contratti di locazione. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contratti di locazione

Registrare, attivare e disdire contratti, con conduttore, pigione, garanzia locativa, fideiussione, specchietto locativo, scadenze e modulo ufficiale.

<div class="atrion-karten" markdown>
[**lease_search** `GET /leases` Cerca i contratti di locazione per filtro, testo libero e ordinamento.](lease_search.md)
[**lease_create** `POST /leases` Crea un contratto di locazione.](lease_create.md)
[**lease_read** `GET /leases/{id}` Legge un contratto di locazione tramite il suo id, con tutti i campi che l'API mostra.](lease_read.md)
[**lease_update** `PATCH /leases/{id}` Modifica campi del contratto di locazione.](lease_update.md)
[**lease_activate** `POST /leases/{id}/activate` Attiva un contratto in bozza insieme ai contratti collegati ancora in bozza, tutti o nessuno.](lease_activate.md)
[**lease_archive** `POST /leases/{id}/archive` Archivia un contratto di locazione.](lease_archive.md)
[**lease_change_tenant** `POST /leases/{id}/change_tenant` Il contratto attivo passa a un altro conduttore da un certo giorno, per es.](lease_change_tenant.md)
[**lease_file_initial_form** `POST /leases/{id}/file_initial_form` Compila il modulo ufficiale per la pigione iniziale (art.](lease_file_initial_form.md)
[**lease_hand_over_initial_form** `POST /leases/{id}/hand_over_initial_form` Registra il giorno in cui i conduttori hanno ricevuto il modulo ufficiale, al più tardi alla consegna dell'oggetto.](lease_hand_over_initial_form.md)
[**lease_move_out** `POST /leases/{id}/move_out` Registra la partenza da un contratto disdetto: il giorno della riconsegna e il nuovo indirizzo, salvato come indirizzo di corrispondenza con il suo primo giorno presso i contatti del conduttore.](lease_move_out.md)
[**lease_preview_initial_form** `POST /leases/{id}/preview_initial_form` Compila il modulo ufficiale per la pigione iniziale di un contratto e restituisce il PDF o tutto ciò che manca.](lease_preview_initial_form.md)
[**lease_take_over_unit** `POST /leases/{id}/take_over_unit` Riprende di nuovo denominazione, locali accessori, uso comune e nota dell'oggetto in un contratto attivo, per es.](lease_take_over_unit.md)
[**lease_terminate** `POST /leases/{id}/terminate` Disdice un contratto attivo con i contratti collegati indicati, tutti o nessuno: il conduttore e l'occupazione dell'oggetto terminano a date_end.](lease_terminate.md)
[**lease_termination_proposal** `POST /leases/{id}/termination_proposal` Ciò che serve per la disdetta di un contratto prima di registrarla: la prossima fine possibile dal giorno della ricezione, il termine di disdetta, le scadenze e la durata minima, ciò che la legge richiede e i contratti collegati che dovrebbero terminare con esso.](lease_termination_proposal.md)
[**lease_withdraw_termination** `POST /leases/{id}/withdraw_termination` Ritira la disdetta di un contratto ancora in corso: contratto, conduttore e occupazione dell'oggetto proseguono come prima.](lease_withdraw_termination.md)
[**lease_capture** `POST /op/lease.capture` Registra un contratto in una volta: un contratto per oggetto, collegato al primo, con la prima pigione, l'opzione IVA e le fideiussioni, il conduttore e la garanzia locativa.](lease_capture.md)
[**lease_deadlines** `POST /op/lease.deadlines` Elenca le scadenze dei contratti attivi: il giorno per cui è stata data la disdetta, la fine di una durata determinata e di una durata minima.](lease_deadlines.md)
[**lease_rent_roll** `POST /op/lease.rent_roll` Lo specchietto locativo in un giorno di riferimento: ogni oggetto con conduttore, pigioni, differenza dalla pigione teorica e tasso di riferimento, o perché e da quando è sfitto, con i totali.](lease_rent_roll.md)
[**lease_tenancy_search** `GET /lease_tenancies` Cerca i conduttori dei contratti per filtro, testo libero e ordinamento.](lease_tenancy_search.md)
[**lease_tenancy_read** `GET /lease_tenancies/{id}` Legge un conduttore di un contratto tramite il suo id, con tutti i campi che l'API mostra.](lease_tenancy_read.md)
[**lease_tenancy_correct** `POST /lease_tenancies/{id}/correct` Corregge un conduttore registrato male in un contratto, con una nota obbligatoria, anche nei contratti collegati.](lease_tenancy_correct.md)
[**rent_search** `GET /rents` Cerca le pigioni per filtro, testo libero e ordinamento.](rent_search.md)
[**rent_create** `POST /rents` Crea una pigione.](rent_create.md)
[**rent_read** `GET /rents/{id}` Legge una pigione tramite il suo id, con tutti i campi che l'API mostra.](rent_read.md)
[**rent_correct** `POST /rents/{id}/correct` Corregge una pigione registrata male o ancora provvisoria.](rent_correct.md)
[**rent_set_definitive** `POST /rents/{id}/set_definitive` Rende definitiva una pigione provvisoria.](rent_set_definitive.md)
[**lease_deposit_search** `GET /lease_deposits` Cerca le garanzie locative per filtro, testo libero e ordinamento.](lease_deposit_search.md)
[**lease_deposit_create** `POST /lease_deposits` Crea una garanzia locativa.](lease_deposit_create.md)
[**lease_deposit_read** `GET /lease_deposits/{id}` Legge una garanzia locativa tramite il suo id, con tutti i campi che l'API mostra.](lease_deposit_read.md)
[**lease_deposit_update** `PATCH /lease_deposits/{id}` Modifica campi della garanzia locativa.](lease_deposit_update.md)
[**lease_deposit_pay** `POST /lease_deposits/{id}/pay` Registra che il conduttore ha fornito la garanzia o una parte: un pagamento, la garanzia bancaria o la polizza.](lease_deposit_pay.md)
[**lease_deposit_release** `POST /lease_deposits/{id}/release` Libera una garanzia locativa.](lease_deposit_release.md)
[**lease_deposit_reopen** `POST /lease_deposits/{id}/reopen` Annulla la liberazione di una garanzia registrata per errore, con un motivo.](lease_deposit_reopen.md)
[**lease_guarantee_search** `GET /lease_guarantees` Cerca le fideiussioni per filtro, testo libero e ordinamento.](lease_guarantee_search.md)
[**lease_guarantee_create** `POST /lease_guarantees` Crea una fideiussione di un contratto.](lease_guarantee_create.md)
[**lease_guarantee_read** `GET /lease_guarantees/{id}` Legge una fideiussione di un contratto tramite il suo id, con tutti i campi che l'API mostra.](lease_guarantee_read.md)
[**lease_guarantee_correct** `POST /lease_guarantees/{id}/correct` Corregge importo, date o nota di una fideiussione registrata male, con una nota obbligatoria.](lease_guarantee_correct.md)
[**lease_guarantee_end** `POST /lease_guarantees/{id}/end` Termina una fideiussione in un certo giorno.](lease_guarantee_end.md)
[**lease_termination_search** `GET /lease_terminations` Cerca le disdette dei contratti per filtro, testo libero e ordinamento.](lease_termination_search.md)
[**lease_termination_read** `GET /lease_terminations/{id}` Legge una disdetta di un contratto tramite il suo id, con tutti i campi che l'API mostra.](lease_termination_read.md)
[**lease_form_search** `GET /lease_forms` Cerca i moduli cantonali per la pigione iniziale per filtro, testo libero e ordinamento.](lease_form_search.md)
[**lease_form_read** `GET /lease_forms/{id}` Legge un modulo cantonale per la pigione iniziale tramite il suo id, con tutti i campi che l'API mostra.](lease_form_read.md)
[**lease_form_duty_search** `GET /lease_form_duties` Cerca i territori in cui il modulo per la pigione iniziale è obbligatorio per filtro, testo libero e ordinamento.](lease_form_duty_search.md)
[**lease_form_duty_read** `GET /lease_form_duties/{id}` Legge un territorio in cui il modulo per la pigione iniziale è obbligatorio tramite il suo id, con tutti i campi che l'API mostra.](lease_form_duty_read.md)
[**lease_form_duty_check** `POST /op/lease_form_duty.check` Indica se un contratto di questo oggetto firmato in un certo giorno richiede il modulo ufficiale per la pigione iniziale (art.](lease_form_duty_check.md)
</div>
