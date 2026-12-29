---
description: "Relations between contacts in atrion: deputyship, power of attorney, marriage and more, with kind, basis, scope and who gets the post."
---

# Relations between contacts

Between two contacts you record who represents whom or who belongs together, for example a deputy appointed by the KESB, a power of attorney, an executor or a marriage. With **Post goes to** you decide whether letters go to the person, to their representative or to both.

## Who can do this

People with the **atrion User** or **atrion Administrator** role see and add relations, end and correct them.

## Steps

1. Open the contact who is represented under **Management › Contacts › Contacts** and choose the **Relations** tab. It shows each relation with its kind, the other person, **Post goes to**, **Since**, **Until** and **Basis**.

    ![Relations tab of a contact](../../../assets/screenshots/beziehungen/01-reiter.png)

2. Click **Add relation**. Choose the **Kind** and the **Representative**, that is the person who represents or belongs to the contact, and the date **Since**. Under **Basis** you write what the relation rests on, for example "KESB decision of 12.02.2027".

    ![Dialog Add relation](../../../assets/screenshots/beziehungen/02-dialog.png)

3. atrion takes **Post goes to** and **Scope** from the kind; you can change them for this relation. Confirm with **Add**. The relation then shows on both contacts, each with its own label, for example "Deputy (KESB)" on one and "Person under deputyship" on the other.

    ![The new relation in the Relations tab](../../../assets/screenshots/beziehungen/03-liste.png)

## Post goes to

| Choice | What atrion does |
|---|---|
| **Person** | Letters go to the contact; the relation changes nothing about the post |
| **Representative** | Letters go to the representative: below the contact's name come "c/o", the representative's name and the kind, then their address |
| **Both** | The contact gets the letters, the representative a copy |

The **Scope** says whether the representative gets the **Post only** or **Represents legally** the contact, as with a deputyship or a power of attorney.

## Kinds

The kinds are fixed: deputy (KESB), guardian, legal representative (parents), authorised representative, executor, spouse, registered partner and life partner. Each side is named by the gender of its contact, for example "Wife" and "Husband". With a deputyship or guardianship the contact shows a badge next to its name at the top, for example "under deputyship".

## Notes

- A relation is never deleted. When it ends, click **End** in its row, choose the last day and an **End reason**, for example "Lifted by the authority" or "Death". It stays in the list in grey.
- You correct a wrong entry with **Correct**: kind, since, until and end reason, with a note under **Why is it corrected?** for the history.
- When you open the representative, the same tab names whom they represent and in which role.
- Two relations of the same kind between the same contacts may not run at the same time, and a contact cannot be in a relation with itself.
- Through the interface: `relation_create`, `relation_end` and `relation_correct`.
