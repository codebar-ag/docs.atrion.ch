---
description: "atrion MCP tools for Leases: every tool with type, right and link to the REST operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Leases

Enter, activate and terminate leases, with tenant, rent, deposit, guarantee, rent roll, deadlines and official form. The input fields are on the linked REST page.

| Tool | Type | Right | What it does |
|---|---|---|---|
| `lease_activate` | writing | atrion User | Activates a lease in draft together with the linked leases still in draft, all or none. ([REST](../../api/referenz/mietvertraege/lease_activate.md)) |
| `lease_archive` | writing | atrion Administrator | Archives a lease. ([REST](../../api/referenz/mietvertraege/lease_archive.md)) |
| `lease_capture` | writing | atrion User | Enters a lease in one go: one lease per unit, linked with the first one, with its first rent, VAT option and guarantees, their tenant and the deposit. ([REST](../../api/referenz/mietvertraege/lease_capture.md)) |
| `lease_change_tenant` | writing | atrion User | The active lease passes to another tenant party from a day on, e.g. from a couple to one of them after a separation. ([REST](../../api/referenz/mietvertraege/lease_change_tenant.md)) |
| `lease_create` | writing | atrion User | Creates a lease. ([REST](../../api/referenz/mietvertraege/lease_create.md)) |
| `lease_deadlines` | reading | atrion User | Lists the deadlines of the active leases: the day a lease was terminated to, the end of a fixed term and of a minimum term, the next one first. ([REST](../../api/referenz/mietvertraege/lease_deadlines.md)) |
| `lease_delete_mistake` | writing | atrion Administrator | Deletes a lease captured by mistake, for good: only a draft no other lease is linked to, with its tenant, rents, deposit and guarantees. ([REST](../../api/referenz/mietvertraege/lease_delete_mistake.md)) |
| `lease_file_initial_form` | writing | atrion User | Fills the official form for the initial rent (Art. 270 para. 2 CO) valid on the day of signing and files it at the lease and its tenants. ([REST](../../api/referenz/mietvertraege/lease_file_initial_form.md)) |
| `lease_hand_over_initial_form` | writing | atrion User | Records the day the tenants received the official form, when they take over the unit at the latest. ([REST](../../api/referenz/mietvertraege/lease_hand_over_initial_form.md)) |
| `lease_move_out` | writing | atrion User | Records the move-out of a terminated lease: the day the unit was returned and the new address, stored as correspondence address with its first day at the contacts of the tenant. ([REST](../../api/referenz/mietvertraege/lease_move_out.md)) |
| `lease_preview_initial_form` | reading | atrion User | Fills the official form for the initial rent of a lease and returns the PDF or everything that is missing. ([REST](../../api/referenz/mietvertraege/lease_preview_initial_form.md)) |
| `lease_read` | reading | atrion User | Reads one lease by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/lease_read.md)) |
| `lease_rent_roll` | reading | atrion User | The rent roll on a key date: every unit with its tenant, rents, difference to the target rent and reference interest rate, or why and since when it is vacant, with the sums. ([REST](../../api/referenz/mietvertraege/lease_rent_roll.md)) |
| `lease_search` | reading | atrion User | Searches leases by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/lease_search.md)) |
| `lease_take_over_unit` | writing | atrion User | Copies name, ancillary rooms, shared use and note of the unit into an active lease again, e.g. after a wrong cellar number was corrected at the unit. ([REST](../../api/referenz/mietvertraege/lease_take_over_unit.md)) |
| `lease_terminate` | writing | atrion User | Terminates an active lease, with the linked leases given, all or none: its tenant and the occupancy of the unit end on date_end. ([REST](../../api/referenz/mietvertraege/lease_terminate.md)) |
| `lease_termination_proposal` | reading | atrion User | What a termination of a lease needs before it is recorded: the next possible end from the day of receipt, the notice period, the termination dates and the minimum term, what the law asks for, and the linked leases that should end with it. ([REST](../../api/referenz/mietvertraege/lease_termination_proposal.md)) |
| `lease_update` | writing | atrion User | Changes fields of a lease. ([REST](../../api/referenz/mietvertraege/lease_update.md)) |
| `lease_withdraw_termination` | writing | atrion User | Withdraws the termination of a lease that still runs: the lease, its tenant and the occupancy of the unit go on as before. ([REST](../../api/referenz/mietvertraege/lease_withdraw_termination.md)) |
| `lease_tenancy_correct` | writing | atrion User | Corrects a tenant of a lease captured wrongly, with a required note, also in the linked leases. ([REST](../../api/referenz/mietvertraege/lease_tenancy_correct.md)) |
| `lease_tenancy_delete_mistake` | writing | atrion Administrator | Deletes a tenant of a lease captured by mistake, for good: only the last change of tenant, the tenant before stays. ([REST](../../api/referenz/mietvertraege/lease_tenancy_delete_mistake.md)) |
| `lease_tenancy_read` | reading | atrion User | Reads one tenant of a lease by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/lease_tenancy_read.md)) |
| `lease_tenancy_search` | reading | atrion User | Searches lease tenancies by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/lease_tenancy_search.md)) |
| `rent_correct` | writing | atrion User | Corrects a rent captured wrongly or still provisional. ([REST](../../api/referenz/mietvertraege/rent_correct.md)) |
| `rent_create` | writing | atrion User | Creates a rent. ([REST](../../api/referenz/mietvertraege/rent_create.md)) |
| `rent_delete_mistake` | writing | atrion Administrator | Deletes a rent captured by mistake, for good: the rent before it holds on; the first rent only while it is the only one of a lease in draft. ([REST](../../api/referenz/mietvertraege/rent_delete_mistake.md)) |
| `rent_read` | reading | atrion User | Reads one rent by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/rent_read.md)) |
| `rent_search` | reading | atrion User | Searches rents by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/rent_search.md)) |
| `rent_set_definitive` | writing | atrion User | Sets a provisional rent as definitive. ([REST](../../api/referenz/mietvertraege/rent_set_definitive.md)) |
| `lease_deposit_create` | writing | atrion User | Creates a lease deposit. ([REST](../../api/referenz/mietvertraege/lease_deposit_create.md)) |
| `lease_deposit_delete_mistake` | writing | atrion Administrator | Deletes a lease deposit captured by mistake, for good: nothing refers to a deposit. ([REST](../../api/referenz/mietvertraege/lease_deposit_delete_mistake.md)) |
| `lease_deposit_pay` | writing | atrion User | Enters that the tenant provided the deposit or a part of it: a payment, the guarantee or the policy. ([REST](../../api/referenz/mietvertraege/lease_deposit_pay.md)) |
| `lease_deposit_read` | reading | atrion User | Reads one lease deposit by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/lease_deposit_read.md)) |
| `lease_deposit_release` | writing | atrion User | Releases a deposit. ([REST](../../api/referenz/mietvertraege/lease_deposit_release.md)) |
| `lease_deposit_reopen` | writing | atrion User | Takes back the release of a deposit that was entered by mistake, with a reason. ([REST](../../api/referenz/mietvertraege/lease_deposit_reopen.md)) |
| `lease_deposit_search` | reading | atrion User | Searches lease deposits by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/lease_deposit_search.md)) |
| `lease_deposit_update` | writing | atrion User | Changes fields of a lease deposit. ([REST](../../api/referenz/mietvertraege/lease_deposit_update.md)) |
| `lease_guarantee_correct` | writing | atrion User | Corrects amount, dates, end reason or note of a guarantee captured wrongly, with a required note. ([REST](../../api/referenz/mietvertraege/lease_guarantee_correct.md)) |
| `lease_guarantee_create` | writing | atrion User | Creates a guarantee of a lease. ([REST](../../api/referenz/mietvertraege/lease_guarantee_create.md)) |
| `lease_guarantee_delete_mistake` | writing | atrion Administrator | Deletes a guarantee of a lease captured by mistake, for good: nothing refers to a guarantee. ([REST](../../api/referenz/mietvertraege/lease_guarantee_delete_mistake.md)) |
| `lease_guarantee_end` | writing | atrion User | Ends a guarantee on a day with a reason. ([REST](../../api/referenz/mietvertraege/lease_guarantee_end.md)) |
| `lease_guarantee_read` | reading | atrion User | Reads one guarantee of a lease by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/lease_guarantee_read.md)) |
| `lease_guarantee_search` | reading | atrion User | Searches lease guarantees by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/lease_guarantee_search.md)) |
| `lease_termination_read` | reading | atrion User | Reads one termination of a lease by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/lease_termination_read.md)) |
| `lease_termination_search` | reading | atrion User | Searches lease terminations by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/lease_termination_search.md)) |
| `lease_form_read` | reading | atrion User | Reads one cantonal form for the initial rent by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/lease_form_read.md)) |
| `lease_form_search` | reading | atrion User | Searches lease forms by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/lease_form_search.md)) |
| `lease_form_duty_check` | reading | atrion User | Says whether a lease of this unit signed on a day needs the official form for the initial rent (Art. 270 para. 2 CO), and which form is the valid one. ([REST](../../api/referenz/mietvertraege/lease_form_duty_check.md)) |
| `lease_form_duty_read` | reading | atrion User | Reads one area where the form for the initial rent is required by its id with all fields the API shows. ([REST](../../api/referenz/mietvertraege/lease_form_duty_read.md)) |
| `lease_form_duty_search` | reading | atrion User | Searches lease form duties by filter, free text and sort. ([REST](../../api/referenz/mietvertraege/lease_form_duty_search.md)) |
