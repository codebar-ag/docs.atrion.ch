---
description: "Check in atrion which mandates a person sees: registered management units, visible mandates, ones only looked after and ones not seen."
---

# Who sees what

Check which mandates a person sees and why, before you change their management units or teams.

## How it fits together

<figure class="atrion-abbildung" markdown="0">
--8<-- "wer-sieht-was.svg"
</figure>

A person sees the mandates of every management unit they are registered in, and the mandates they opened themselves. A **team** looks after mandates for information only: someone in the team who is not registered in the mandate's management unit does not see the mandate. atrion Administrator always sees all mandates.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open the **Permissions** app. It opens on **Who sees what** and asks you to set a user in the search.

    ![Who sees what without a user](../../../assets/screenshots/wer-sieht-was/01-leer.png)

2. Type the person's name into the search. Click the small arrow next to **Search User for**: the matching people with the role atrion User or atrion Administrator appear below it. Click the person.

    ![A person in the search](../../../assets/screenshots/wer-sieht-was/02-person-suchen.png)

3. The person is now set as **User** in the search, and you see all mandates. In each management unit a field shows whether the person is **registered** there or **not registered**. The mandate cards show what they see:

    | Card | Meaning |
    |---|---|
    | normal | The person sees the mandate. |
    | orange | Their team looks after the mandate, but they do not see it because they are not registered in its management unit. |
    | faded | The person does not see the mandate. |

    Here Jutta Musterfrau is registered in **ZH · Bewirtschaftung Zürich** and sees its mandates. Her team looks after **2001 · STWEG Sonnenhalde**, which she does not see. She does not see the mandates in Bern. Move the mouse over a card and atrion gives the reason.

    ![The mandates as Jutta Musterfrau sees them](../../../assets/screenshots/wer-sieht-was/03-karte.png)

4. The arrow on the right of the search opens the menu. Under **Filters**, next to **Active**, the mandate types, **Draft** and **Terminated**, are the filters for the person set: **Sees**, **Looks after, does not see** and **Does not see**. Choose for example **Looks after, does not see**.

    ![The Right filter](../../../assets/screenshots/wer-sieht-was/04-filter-recht.png)

5. Only the mandates the person's team looks after without them seeing them remain. If they should see these mandates, register them in the management unit, under [People of a management unit](personen-einer-verwaltung.md) or [Management units and teams of a person](verwaltungen-einer-person.md).

    ![Only the mandates looked after but not seen](../../../assets/screenshots/wer-sieht-was/05-gefiltert.png)

## Notes

- The page only shows. You change rights through the person's management units and teams.
- As in the [Overview](../../verwaltung/uebersicht.md), the **Active** filter is already set; remove it to check ended and archived mandates too.
- For a person with the **atrion Administrator** role each management unit shows **Administrator**: they see all mandates.
- **×** next to **User** in the search takes the person out again so you can set another one.
- Save a search you need often, for example a person with **Looks after, does not see**, under **Favorites**.
