---
description: "Den Verlauf eines Datensatzes in atrion ansehen: jede Änderung mit Person, Kanal, altem und neuem Wert, dazu Ereignisse wie eine Aktivierung."
---

# Verlauf ansehen

Sehen, wer an einem Datensatz wann was geändert hat und was mit ihm geschehen ist.

## Wer darf das

Alle, die den Datensatz sehen dürfen. Du siehst nur die Felder, die du auch im Formular lesen darfst. Den Reiter **Verlauf** haben alle Datensätze von atrion, zum Beispiel Mandate, Kontakte, Parteien, Liegenschaften und Stammdaten.

## Schritte

1. Öffne den Datensatz und wähle den Reiter **Verlauf**. Die neueste Änderung steht zuoberst. Jede Zeile zeigt, wann und von wem etwas geändert wurde, über welchen **Kanal** (zum Beispiel die Oberfläche, die API oder MCP), welches **Feld** mit **Vorher** und **Nachher** und unter **Ausgelöst von**, welcher andere Vorgang die Änderung nach sich gezogen hat. Ereignisse wie das Aktivieren eines Mandats stehen ebenfalls im Verlauf.

    ![Öffne den Datensatz und wähle den Reiter Verlauf](../../../assets/screenshots/verlauf-ansehen/01-verlauf.png)

## Hinweise

- Mietvertrag, Objekt und Liegenschaft zeigen auch, was mit dem geschah, was dazugehört: Kaution, Mietzins, Bürgschaft, Leerstand, Soll-Mietzins, Eigentum und Dokumente. **Ausgelöst von** nennt dann den Datensatz. Du siehst davon nur, was du auch sonst sehen darfst.
- Unter den Änderungen stehen zugeklappt **System** (wer den Datensatz wann angelegt hat) und, bei importierten Datensätzen, **Import** (Altsystem und alte Nummer). Ein Klick öffnet sie.
- Tage und Zeiten stehen im Verlauf so wie im Formular, die Zeiten in deiner Zeitzone. Über REST und MCP (`record.history`) kommen sie im ISO-Format.
- Eine Änderung erscheint im Verlauf etwa eine Minute nach dem Speichern.
- Ändert jemand denselben Datensatz in einem Schritt mehrmals, steht eine Zeile mit dem ersten alten und dem letzten neuen Wert da.
- Der Verlauf kommt aus dem [Audit](../../administration/audit/audit_trail.md) und lässt sich nicht ändern. Wer das Recht **Audit: Lesend** hat, findet alle Einträge unter [Änderungen nachvollziehen](../../administration/audit/aenderungen-nachvollziehen.md).
