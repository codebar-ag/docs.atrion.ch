---
description: "Ein Team in atrion anlegen: Mitglieder mit ihrer Rolle, Telefon, E-Mail und die Verwaltungen und Mandate, die es betreut."
---

# Team anlegen

Ein Team anlegen, das Mandate betreut, zum Beispiel ein Bewirtschaftungsteam für eine Region.

## Wer darf das

Personen mit der Rolle **atrion Administrator**.

## Schritte

1. Öffne **Berechtigungen › Teams**. Die Liste zeigt jedes Team mit Verantwortung, Sachbearbeitung, Personen, Verwaltungen und der Zahl seiner Mandate. Klicke **Neu**.

    ![Öffne Berechtigungen › Teams](../../../assets/screenshots/team-anlegen/01-liste.png)

2. Trage **Name** und **Code** ein, dazu **Telefon** und **E-Mail** des Teams.

3. Im Reiter **Mitglieder** fügst du mit **Zeile hinzufügen** jede Person hinzu und wählst ihre **Rolle** in diesem Team, zum Beispiel Leitung, Sachbearbeitung, Buchhaltung oder Vermietung.

    ![Mitglieder mit ihrer Rolle](../../../assets/screenshots/team-anlegen/02-mitglieder.png)

4. Im Reiter **Verwaltungen** fügst du die Verwaltungen hinzu, für die das Team arbeitet: Seine Mitglieder sehen dann alle ihre Mandate. Im Reiter **Mandate** ordnest du es einzelnen Mandaten zu. Speichere mit **Speichern**.

    ![Verwaltungen, für die das Team arbeitet](../../../assets/screenshots/team-anlegen/03-verwaltungen.png)

## Hinweise

- Wer im Team ist, sieht die Mandate des Teams ab dem nächsten Seitenaufruf. Mit **Entfernen** in der Zeile nimmst du eine Person aus dem Team; der Zugriff endet sofort, ausser ein anderes Team gibt ihn ihr. atrion hält beides im Audit fest.
- Dieselbe Person kann in mehreren Teams sein, in jedem mit einer eigenen Rolle.
- Die Rollen pflegst du unter **Stammdaten › Mandate › Rollen im Team**. Zwei Merkmale einer Rolle wirken: Wer **verantwortlich** ist, wird um die Aktivierung gebeten und zuerst erinnert; wer die **Sachbearbeitung** macht, erhält zuerst die Aufgaben der Mandate. Auf den Zugriff hat die Rolle keinen Einfluss. Eine Rolle, die in einem aktiven Team noch jemand hat, lässt sich nicht archivieren; atrion nennt die Personen.
- Alle Mitglieder aller Teams mit ihrer Rolle zeigt **Berechtigungen › Teammitglieder**. Wer entfernt wurde, steht dort mit dem Filter **Archiviert**: Öffne den Eintrag und klicke **Wieder aufnehmen**.
- Mitglieder erfasst du hier, bei der Person oder über REST und MCP (`team_member_create`). Aus einer Datei oder über `/json/2` von Odoo nimmt atrion sie nicht an.
- Der **Code** ist ein fester Kurzname, zum Beispiel die Nummer des Teams im Vorsystem. Importe und die Schnittstelle finden das Team darüber.
- Ein Team, das es nicht mehr gibt, archivierst du. Ein archiviertes Team gibt keinen Zugriff mehr, nimmt keine Mitglieder auf und lässt sich nicht zuordnen. Du findest es mit dem Filter **Archiviert** und kannst es wiederherstellen, auch über REST und MCP (`team_restore`); seine Mitglieder sehen die Mandate dann wieder.
