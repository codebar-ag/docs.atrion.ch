---
description: "Create a team in atrion: members with their role, phone, e-mail and the management units and mandates it looks after."
---

# Creating a team

Create a team that looks after mandates, for example a management team for a region.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open **Permissions › Teams**. The list shows every team with responsible person, clerk, people, management units and the number of its mandates. Click **New**.

    ![Open Permissions › Teams](../../../assets/screenshots/team-anlegen/01-liste.png)

2. Enter **Name** and **Code**, and the **Phone** and **E-mail** of the team.

3. In the **Members** tab, add each person with **Add a line** and choose their **Role** in this team, for example lead, clerk, accounting or letting.

    ![Members with their role](../../../assets/screenshots/team-anlegen/02-mitglieder.png)

4. In the **Management units** tab, add the management units the team works for: its members then see all their mandates. In the **Mandates** tab, attach it to single mandates. Save with **Save**.

    ![Management units the team works for](../../../assets/screenshots/team-anlegen/03-verwaltungen.png)

## Notes

- Members of the team see its mandates from their next page load. **Remove** in the row takes a person out of the team; the access ends at once, unless another team gives it. atrion records both in the audit.
- The same person can be in several teams, with a role of their own in each.
- You maintain the roles under **Master data › Mandates › Roles in a team**. Two marks of a role have an effect: whoever is **responsible** is asked to activate and reminded first; the **clerk** gets the to-dos of the mandates first. The role has no influence on the access. A role somebody still has in an active team cannot be archived; atrion names the people.
- **Permissions › Team members** shows all members of all teams with their role. Whoever was removed is there with the filter **Archived**: open the entry and click **Add again**.
- You enter members here, on the person or over REST and MCP (`team_member_create`). atrion does not take them from a file or over Odoo's `/json/2`.
- The **Code** is a fixed short name, for example the number of the team in the previous system. Imports and the interface for programs find the team by it.
- Archive a team that no longer exists. An archived team no longer gives access, takes no members and cannot be attached. You find it with the filter **Archived** and can restore it, also over REST and MCP (`team_restore`); its members then see the mandates again.
