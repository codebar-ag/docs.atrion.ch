---
description: "Beziehungen zwischen Kontakten in atrion: Beistandschaft, Vollmacht, Ehe und mehr, mit Art, Grundlage, Umfang und an wen die Post geht."
---

# Beziehungen zwischen Kontakten

Zwischen zwei Kontakten hältst du fest, wer wen vertritt oder wer zusammengehört, zum Beispiel eine Beistandsperson der KESB, eine Vollmacht, eine Willensvollstreckung oder eine Ehe. Mit **Post geht an** bestimmst du, ob Briefe an die Person selbst, an ihre Vertretung oder an beide gehen.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator** sehen und erfassen Beziehungen, beenden und korrigieren sie.

## Schritte

1. Öffne den Kontakt, der vertreten wird, unter **Verwaltung › Kontakte › Kontakte** und wähle den Reiter **Beziehungen**. Er zeigt jede Beziehung mit Art, der anderen Person, **Post geht an**, **Seit**, **Bis** und **Grundlage**.

    ![Reiter Beziehungen eines Kontakts](../../../assets/screenshots/beziehungen/01-reiter.png)

2. Klicke **Beziehung hinzufügen**. Wähle die **Art** und die **Vertretung**, also die Person, die vertritt oder dazugehört, und das Datum **Seit**. Unter **Grundlage** schreibst du, worauf die Beziehung beruht, zum Beispiel «Entscheid KESB vom 12.02.2027».

    ![Dialog Beziehung hinzufügen](../../../assets/screenshots/beziehungen/02-dialog.png)

3. **Post geht an** und **Umfang** übernimmt atrion aus der Art; du kannst sie für diese Beziehung ändern. Bestätige mit **Hinzufügen**. Die Beziehung steht danach bei beiden Kontakten, je mit der eigenen Bezeichnung, zum Beispiel «Beistandsperson (KESB)» beim einen und «Verbeiständete Person» beim anderen.

    ![Die neue Beziehung im Reiter Beziehungen](../../../assets/screenshots/beziehungen/03-liste.png)

## Post geht an

| Wahl | Was atrion tut |
|---|---|
| **Person** | Briefe gehen an den Kontakt selbst, die Beziehung ändert an der Post nichts |
| **Vertretung** | Briefe gehen an die Vertretung: unter dem Namen des Kontakts steht «c/o», der Name der Vertretung und die Art, darunter ihre Adresse |
| **beide** | Der Kontakt erhält die Briefe, die Vertretung eine Kopie |

Der **Umfang** sagt, ob die Vertretung **nur Post** erhält oder den Kontakt **rechtlich vertritt**, wie bei einer Beistandschaft oder einer Vollmacht.

## Arten

Die Arten sind fest vorgegeben: Beistandsperson (KESB), Vormundschaft, gesetzliche Vertretung (Eltern), bevollmächtigte Person, Willensvollstreckung, Ehegatte, eingetragene Partnerschaft und Lebenspartnerschaft. Jede Seite heisst nach dem Geschlecht ihres Kontakts, zum Beispiel «Ehefrau» und «Ehemann». Bei einer Beistandschaft oder Vormundschaft zeigt der Kontakt oben neben dem Namen ein Kennzeichen, zum Beispiel «verbeiständet».

## Hinweise

- Eine Beziehung wird nie gelöscht. Endet sie, klickst du in ihrer Zeile **Beenden**, wählst den letzten Tag und einen **Grund des Endes**, zum Beispiel «Von der Behörde aufgehoben» oder «Tod». Sie bleibt grau in der Liste.
- Eine Fehlerfassung korrigierst du mit **Korrigieren**: Art, Seit, Bis und Grund des Endes, mit einer Notiz unter **Warum wird korrigiert?** für den Verlauf.
- Öffnest du die Vertretung, nennt derselbe Reiter, wen sie vertritt und in welcher Rolle.
- Zwei Beziehungen derselben Art zwischen denselben Kontakten dürfen nicht gleichzeitig laufen, und ein Kontakt kann nicht mit sich selbst in Beziehung stehen.
- Über die Schnittstelle: `relation_create`, `relation_end` und `relation_correct`.
