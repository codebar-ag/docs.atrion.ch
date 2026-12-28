---
description: "Strumenti MCP di atrion per Contratti di locazione: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contratti di locazione

Registrare, attivare e disdire contratti, con conduttore, pigione, garanzia locativa, fideiussione, specchietto locativo, scadenze e modulo ufficiale. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `lease_activate` | scrittura | atrion User | Attiva un contratto in bozza insieme ai contratti collegati ancora in bozza, tutti o nessuno. ([REST](../../api/referenz/mietvertraege/lease_activate.md)) |
| `lease_archive` | scrittura | atrion Administrator | Archivia un contratto di locazione. ([REST](../../api/referenz/mietvertraege/lease_archive.md)) |
| `lease_capture` | scrittura | atrion User | Registra un contratto in una volta: un contratto per oggetto, collegato al primo, con la prima pigione, l'opzione IVA e le fideiussioni, il conduttore e la garanzia locativa. ([REST](../../api/referenz/mietvertraege/lease_capture.md)) |
| `lease_change_tenant` | scrittura | atrion User | Il contratto attivo passa a un altro conduttore da un certo giorno, per es. da una coppia a una delle due persone dopo una separazione. ([REST](../../api/referenz/mietvertraege/lease_change_tenant.md)) |
| `lease_create` | scrittura | atrion User | Crea un contratto di locazione. ([REST](../../api/referenz/mietvertraege/lease_create.md)) |
| `lease_deadlines` | lettura | atrion User | Elenca le scadenze dei contratti attivi: il giorno per cui è stata data la disdetta, la fine di una durata determinata e di una durata minima, la prossima per prima. ([REST](../../api/referenz/mietvertraege/lease_deadlines.md)) |
| `lease_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un contratto di locazione registrato per errore: solo una bozza a cui nessun altro contratto è collegato, con conduttore, pigioni, garanzia locativa e fideiussioni. ([REST](../../api/referenz/mietvertraege/lease_delete_mistake.md)) |
| `lease_file_initial_form` | scrittura | atrion User | Compila il modulo ufficiale per la pigione iniziale (art. 270 cpv. 2 CO) valido il giorno della firma e lo archivia presso il contratto e i suoi conduttori. ([REST](../../api/referenz/mietvertraege/lease_file_initial_form.md)) |
| `lease_hand_over_initial_form` | scrittura | atrion User | Registra il giorno in cui i conduttori hanno ricevuto il modulo ufficiale, al più tardi alla consegna dell'oggetto. ([REST](../../api/referenz/mietvertraege/lease_hand_over_initial_form.md)) |
| `lease_move_out` | scrittura | atrion User | Registra la partenza da un contratto disdetto: il giorno della riconsegna e il nuovo indirizzo, salvato come indirizzo di corrispondenza con il suo primo giorno presso i contatti del conduttore. ([REST](../../api/referenz/mietvertraege/lease_move_out.md)) |
| `lease_preview_initial_form` | lettura | atrion User | Compila il modulo ufficiale per la pigione iniziale di un contratto e restituisce il PDF o tutto ciò che manca. ([REST](../../api/referenz/mietvertraege/lease_preview_initial_form.md)) |
| `lease_read` | lettura | atrion User | Legge un contratto di locazione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/lease_read.md)) |
| `lease_rent_roll` | lettura | atrion User | Lo specchietto locativo in un giorno di riferimento: ogni oggetto con conduttore, pigioni, differenza dalla pigione teorica e tasso di riferimento, o perché e da quando è sfitto, con i totali. ([REST](../../api/referenz/mietvertraege/lease_rent_roll.md)) |
| `lease_search` | lettura | atrion User | Cerca i contratti di locazione per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/lease_search.md)) |
| `lease_take_over_unit` | scrittura | atrion User | Riprende di nuovo denominazione, locali accessori, uso comune e nota dell'oggetto in un contratto attivo, per es. dopo la correzione di un numero di cantina sbagliato sull'oggetto. ([REST](../../api/referenz/mietvertraege/lease_take_over_unit.md)) |
| `lease_terminate` | scrittura | atrion User | Disdice un contratto attivo con i contratti collegati indicati, tutti o nessuno: il conduttore e l'occupazione dell'oggetto terminano a date_end. ([REST](../../api/referenz/mietvertraege/lease_terminate.md)) |
| `lease_termination_proposal` | lettura | atrion User | Ciò che serve per la disdetta di un contratto prima di registrarla: la prossima fine possibile dal giorno della ricezione, il termine di disdetta, le scadenze e la durata minima, ciò che la legge richiede e i contratti collegati che dovrebbero terminare con esso. ([REST](../../api/referenz/mietvertraege/lease_termination_proposal.md)) |
| `lease_update` | scrittura | atrion User | Modifica campi del contratto di locazione. ([REST](../../api/referenz/mietvertraege/lease_update.md)) |
| `lease_withdraw_termination` | scrittura | atrion User | Ritira la disdetta di un contratto ancora in corso: contratto, conduttore e occupazione dell'oggetto proseguono come prima. ([REST](../../api/referenz/mietvertraege/lease_withdraw_termination.md)) |
| `lease_tenancy_correct` | scrittura | atrion User | Corregge un conduttore registrato male in un contratto, con una nota obbligatoria, anche nei contratti collegati. ([REST](../../api/referenz/mietvertraege/lease_tenancy_correct.md)) |
| `lease_tenancy_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un conduttore di un contratto registrato per errore: solo l'ultimo cambio di conduttore, quello precedente resta. ([REST](../../api/referenz/mietvertraege/lease_tenancy_delete_mistake.md)) |
| `lease_tenancy_read` | lettura | atrion User | Legge un conduttore di un contratto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/lease_tenancy_read.md)) |
| `lease_tenancy_search` | lettura | atrion User | Cerca i conduttori dei contratti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/lease_tenancy_search.md)) |
| `rent_correct` | scrittura | atrion User | Corregge una pigione registrata male o ancora provvisoria. ([REST](../../api/referenz/mietvertraege/rent_correct.md)) |
| `rent_create` | scrittura | atrion User | Crea una pigione. ([REST](../../api/referenz/mietvertraege/rent_create.md)) |
| `rent_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente una pigione registrata per errore: la pigione precedente continua a valere; la prima pigione solo finché è l'unica di un contratto in bozza. ([REST](../../api/referenz/mietvertraege/rent_delete_mistake.md)) |
| `rent_read` | lettura | atrion User | Legge una pigione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/rent_read.md)) |
| `rent_search` | lettura | atrion User | Cerca le pigioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/rent_search.md)) |
| `rent_set_definitive` | scrittura | atrion User | Rende definitiva una pigione provvisoria. ([REST](../../api/referenz/mietvertraege/rent_set_definitive.md)) |
| `lease_deposit_create` | scrittura | atrion User | Crea una garanzia locativa. ([REST](../../api/referenz/mietvertraege/lease_deposit_create.md)) |
| `lease_deposit_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente una garanzia locativa registrata per errore: nulla rinvia a una garanzia locativa. ([REST](../../api/referenz/mietvertraege/lease_deposit_delete_mistake.md)) |
| `lease_deposit_pay` | scrittura | atrion User | Registra che il conduttore ha fornito la garanzia o una parte: un pagamento, la garanzia bancaria o la polizza. ([REST](../../api/referenz/mietvertraege/lease_deposit_pay.md)) |
| `lease_deposit_read` | lettura | atrion User | Legge una garanzia locativa tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/lease_deposit_read.md)) |
| `lease_deposit_release` | scrittura | atrion User | Libera una garanzia locativa. ([REST](../../api/referenz/mietvertraege/lease_deposit_release.md)) |
| `lease_deposit_reopen` | scrittura | atrion User | Annulla la liberazione di una garanzia registrata per errore, con un motivo. ([REST](../../api/referenz/mietvertraege/lease_deposit_reopen.md)) |
| `lease_deposit_search` | lettura | atrion User | Cerca le garanzie locative per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/lease_deposit_search.md)) |
| `lease_deposit_update` | scrittura | atrion User | Modifica campi della garanzia locativa. ([REST](../../api/referenz/mietvertraege/lease_deposit_update.md)) |
| `lease_guarantee_correct` | scrittura | atrion User | Corregge importo, date, motivo della fine o nota di una fideiussione registrata in modo errato, con una nota obbligatoria. ([REST](../../api/referenz/mietvertraege/lease_guarantee_correct.md)) |
| `lease_guarantee_create` | scrittura | atrion User | Crea una fideiussione di un contratto. ([REST](../../api/referenz/mietvertraege/lease_guarantee_create.md)) |
| `lease_guarantee_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente una fideiussione di un contratto di locazione registrata per errore: nulla rinvia a una fideiussione. ([REST](../../api/referenz/mietvertraege/lease_guarantee_delete_mistake.md)) |
| `lease_guarantee_end` | scrittura | atrion User | Termina una fideiussione a una data, con un motivo. ([REST](../../api/referenz/mietvertraege/lease_guarantee_end.md)) |
| `lease_guarantee_read` | lettura | atrion User | Legge una fideiussione di un contratto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/lease_guarantee_read.md)) |
| `lease_guarantee_search` | lettura | atrion User | Cerca le fideiussioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/lease_guarantee_search.md)) |
| `lease_termination_read` | lettura | atrion User | Legge una disdetta di un contratto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/lease_termination_read.md)) |
| `lease_termination_search` | lettura | atrion User | Cerca le disdette dei contratti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/lease_termination_search.md)) |
| `lease_form_read` | lettura | atrion User | Legge un modulo cantonale per la pigione iniziale tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/lease_form_read.md)) |
| `lease_form_search` | lettura | atrion User | Cerca i moduli cantonali per la pigione iniziale per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/lease_form_search.md)) |
| `lease_form_duty_check` | lettura | atrion User | Indica se un contratto di questo oggetto firmato in un certo giorno richiede il modulo ufficiale per la pigione iniziale (art. 270 cpv. 2 CO) e quale modulo è valido. ([REST](../../api/referenz/mietvertraege/lease_form_duty_check.md)) |
| `lease_form_duty_read` | lettura | atrion User | Legge un territorio in cui il modulo per la pigione iniziale è obbligatorio tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietvertraege/lease_form_duty_read.md)) |
| `lease_form_duty_search` | lettura | atrion User | Cerca i territori in cui il modulo per la pigione iniziale è obbligatorio per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietvertraege/lease_form_duty_search.md)) |
