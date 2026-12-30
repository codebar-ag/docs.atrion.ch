---
description: "Keep the deposit of a lease in atrion: agreed amount, payment, bank or insurance and release after the move-out."
---

# Deposit

For every lease you see which security is agreed, provided and released.

## Who can do this

People with the **atrion User** or **atrion Administrator** role, for the mandates they see.

## Steps

1. Open the lease and the **Deposit** tab and click **Add deposit**. Choose the kind, enter the agreed amount and name the bank with the IBAN or the insurance with the policy number.

    ![Add a deposit](../../../assets/screenshots/kaution/01-vereinbart.png)

2. Once the money has arrived, click the icon **Enter payment** in the row and enter the date and amount. The status changes to **Partly provided** or **Provided**.

    ![Enter the payment of a deposit](../../../assets/screenshots/kaution/02-zahlung.png)

3. After the move-out, click the icon **Release deposit** in the row and split the deposit between tenant and landlord. Together they make up the amount provided.

    ![Release a deposit](../../../assets/screenshots/kaution/03-freigeben.png)

## Notes

- There are five kinds: cash deposit, deposit account, bank guarantee, deposit insurance and share certificate.
- Point at an icon with the mouse to see its name. Use the icon at the right of the list header to show the bank or insurance and the date of the payment.
- If a deposit was taken over and nobody knows any more when it was paid, **Provided on** stays empty. It still counts as provided. The app [Data Checks](../../datenqualitaet/index.md) lists the lease under **Day of the deposit**. If you find the day, add it at the deposit with **Change master data**. A new payment always needs its day.
- For living space at most three monthly rents are allowed (art. 257e CO). atrion uses the gross rent and refuses more as long as no reason is recorded.
- If a deposit is higher already, for example from an earlier agreement or taken over with the property, enter it as it is. Above the maximum, the dialog shows the field **Reason above the maximum**: say why there. The field is not meant for a new agreement. The reason then stands at the deposit and in its history, and the app [Data Checks](../../datenqualitaet/index.md) no longer reports the lease. Without a reason it is listed there under **Maximum of the deposit**.

    ![Deposit above the maximum with its reason](../../../assets/screenshots/kaution/04-ueber-dem-hoechstbetrag.png)

- Share certificates of a housing cooperative do not count towards the limit, because they are capital of the cooperative and no security. They are repaid as the statutes say; the filter **Share certificates to repay** shows them after the end of the lease.
- The deposit belongs to the main lease and can also cover the linked leases. Their gross rents then count towards the limit.
- Money belongs in a bank account in the name of the tenant. That is why atrion shows a hint for a cash deposit.
- All deposits are under **Management › Leases › Deposits**. The filters **Deposit outstanding** and **Deposit to release** show where something needs doing.
- If only your management ends, the deposit stays recorded and does not appear under **Deposit to release**: you hand it over to the next management, see [Ending a property](../bestand/index.md#ending-a-property).
- You undo a mistaken release with **Take back release** and state the reason.
- Once the deposit is paid, you change its kind, amounts and payment date only with a reason.
