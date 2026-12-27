---
description: "atrion API reference: Leases. Every operation on a page of its own."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Leases

Enter, activate and terminate leases, with tenant, rent, deposit, guarantee, rent roll, deadlines and official form.

<div class="atrion-karten" markdown>
[**lease_search** `GET /leases` Searches leases by filter, free text and sort.](lease_search.md)
[**lease_create** `POST /leases` Creates a lease.](lease_create.md)
[**lease_read** `GET /leases/{id}` Reads one lease by its id with all fields the API shows.](lease_read.md)
[**lease_update** `PATCH /leases/{id}` Changes fields of a lease.](lease_update.md)
[**lease_activate** `POST /leases/{id}/activate` Activates a lease in draft together with the linked leases still in draft, all or none.](lease_activate.md)
[**lease_archive** `POST /leases/{id}/archive` Archives a lease.](lease_archive.md)
[**lease_change_tenant** `POST /leases/{id}/change_tenant` The active lease passes to another tenant party from a day on, e.g.](lease_change_tenant.md)
[**lease_file_initial_form** `POST /leases/{id}/file_initial_form` Fills the official form for the initial rent (Art.](lease_file_initial_form.md)
[**lease_hand_over_initial_form** `POST /leases/{id}/hand_over_initial_form` Records the day the tenants received the official form, when they take over the unit at the latest.](lease_hand_over_initial_form.md)
[**lease_move_out** `POST /leases/{id}/move_out` Records the move-out of a terminated lease: the day the unit was returned and the new address, stored as correspondence address with its first day at the contacts of the tenant.](lease_move_out.md)
[**lease_preview_initial_form** `POST /leases/{id}/preview_initial_form` Fills the official form for the initial rent of a lease and returns the PDF or everything that is missing.](lease_preview_initial_form.md)
[**lease_take_over_unit** `POST /leases/{id}/take_over_unit` Copies name, ancillary rooms, shared use and note of the unit into an active lease again, e.g.](lease_take_over_unit.md)
[**lease_terminate** `POST /leases/{id}/terminate` Terminates an active lease, with the linked leases given, all or none: its tenant and the occupancy of the unit end on date_end.](lease_terminate.md)
[**lease_termination_proposal** `POST /leases/{id}/termination_proposal` What a termination of a lease needs before it is recorded: the next possible end from the day of receipt, the notice period, the termination dates and the minimum term, what the law asks for, and the linked leases that should end with it.](lease_termination_proposal.md)
[**lease_withdraw_termination** `POST /leases/{id}/withdraw_termination` Withdraws the termination of a lease that still runs: the lease, its tenant and the occupancy of the unit go on as before.](lease_withdraw_termination.md)
[**lease_capture** `POST /op/lease.capture` Enters a lease in one go: one lease per unit, linked with the first one, with its first rent, VAT option and guarantees, their tenant and the deposit.](lease_capture.md)
[**lease_deadlines** `POST /op/lease.deadlines` Lists the deadlines of the active leases: the day a lease was terminated to, the end of a fixed term and of a minimum term.](lease_deadlines.md)
[**lease_rent_roll** `POST /op/lease.rent_roll` The rent roll on a key date: every unit with its tenant, rents, difference to the target rent and reference interest rate, or why and since when it is vacant, with the sums.](lease_rent_roll.md)
[**lease_tenancy_search** `GET /lease_tenancies` Searches lease tenancies by filter, free text and sort.](lease_tenancy_search.md)
[**lease_tenancy_read** `GET /lease_tenancies/{id}` Reads one tenant of a lease by its id with all fields the API shows.](lease_tenancy_read.md)
[**lease_tenancy_correct** `POST /lease_tenancies/{id}/correct` Corrects a tenant of a lease captured wrongly, with a required note, also in the linked leases.](lease_tenancy_correct.md)
[**rent_search** `GET /rents` Searches rents by filter, free text and sort.](rent_search.md)
[**rent_create** `POST /rents` Creates a rent.](rent_create.md)
[**rent_read** `GET /rents/{id}` Reads one rent by its id with all fields the API shows.](rent_read.md)
[**rent_correct** `POST /rents/{id}/correct` Corrects a rent captured wrongly or still provisional.](rent_correct.md)
[**rent_set_definitive** `POST /rents/{id}/set_definitive` Sets a provisional rent as definitive.](rent_set_definitive.md)
[**lease_deposit_search** `GET /lease_deposits` Searches lease deposits by filter, free text and sort.](lease_deposit_search.md)
[**lease_deposit_create** `POST /lease_deposits` Creates a lease deposit.](lease_deposit_create.md)
[**lease_deposit_read** `GET /lease_deposits/{id}` Reads one lease deposit by its id with all fields the API shows.](lease_deposit_read.md)
[**lease_deposit_update** `PATCH /lease_deposits/{id}` Changes fields of a lease deposit.](lease_deposit_update.md)
[**lease_deposit_pay** `POST /lease_deposits/{id}/pay` Enters that the tenant provided the deposit or a part of it: a payment, the guarantee or the policy.](lease_deposit_pay.md)
[**lease_deposit_release** `POST /lease_deposits/{id}/release` Releases a deposit.](lease_deposit_release.md)
[**lease_deposit_reopen** `POST /lease_deposits/{id}/reopen` Takes back the release of a deposit that was entered by mistake, with a reason.](lease_deposit_reopen.md)
[**lease_guarantee_search** `GET /lease_guarantees` Searches lease guarantees by filter, free text and sort.](lease_guarantee_search.md)
[**lease_guarantee_create** `POST /lease_guarantees` Creates a guarantee of a lease.](lease_guarantee_create.md)
[**lease_guarantee_read** `GET /lease_guarantees/{id}` Reads one guarantee of a lease by its id with all fields the API shows.](lease_guarantee_read.md)
[**lease_guarantee_correct** `POST /lease_guarantees/{id}/correct` Corrects amount, dates or note of a guarantee captured wrongly, with a required note.](lease_guarantee_correct.md)
[**lease_guarantee_end** `POST /lease_guarantees/{id}/end` Ends a guarantee on a day.](lease_guarantee_end.md)
[**lease_termination_search** `GET /lease_terminations` Searches lease terminations by filter, free text and sort.](lease_termination_search.md)
[**lease_termination_read** `GET /lease_terminations/{id}` Reads one termination of a lease by its id with all fields the API shows.](lease_termination_read.md)
[**lease_form_search** `GET /lease_forms` Searches lease forms by filter, free text and sort.](lease_form_search.md)
[**lease_form_read** `GET /lease_forms/{id}` Reads one cantonal form for the initial rent by its id with all fields the API shows.](lease_form_read.md)
[**lease_form_duty_search** `GET /lease_form_duties` Searches lease form duties by filter, free text and sort.](lease_form_duty_search.md)
[**lease_form_duty_read** `GET /lease_form_duties/{id}` Reads one area where the form for the initial rent is required by its id with all fields the API shows.](lease_form_duty_read.md)
[**lease_form_duty_check** `POST /op/lease_form_duty.check` Says whether a lease of this unit signed on a day needs the official form for the initial rent (Art.](lease_form_duty_check.md)
</div>
