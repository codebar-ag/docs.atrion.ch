---
description: "Änderungen in atrion nachvollziehen: im Audit-Protokoll für jede Änderung Person, Zeit, Kanal, Datensatz und alten und neuen Wert sehen."
---

# Änderungen nachvollziehen

Für jede Änderung sehen, wer wann über welchen Weg welchen Wert wie geändert hat, und alle anderen Einträge des Audits durchsuchen.

## Wer darf das

Personen mit dem Recht **Audit: Lesend**. Das Konto der Administration hat es von Anfang an.

## Schritte

1. Öffne **Audit › Protokolle**. Die Liste zeigt alle Einträge der letzten 7 Tage in einer Liste: **Änderungen**, **Ereignisse** wie Anmeldungen, **Jobs** (Läufe geplanter Aktionen) und **Sensible Lesezugriffe**. Jede Zeile hat Zeit, Art, Text, Ergebnis, Person und **Kanal**, zum Beispiel die Oberfläche, die API, MCP oder eine geplante Aktion. Mit den Filtern im Suchfeld wählst du die Arten, den Kanal, die Schwere oder den Zeitraum, und du gruppierst nach Art, Person, Modell oder Tag.

    ![Öffne Audit › Protokolle](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Öffne eine Änderung. Im Reiter **Alt/Neu** steht für jedes Feld der alte und der neue Wert, bei verknüpften Datensätzen der Name und dahinter in Klammern die interne Nummer. Mit **Datensatz öffnen** springst du zum geänderten Datensatz, mit **Anfrage öffnen** zur Anfrage, in der die Änderung geschah.

    ![Öffne eine Änderung](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

## Hinweise

- Die **Anfragen** (jeder Aufruf in der Oberfläche und über die Schnittstellen) blendet die Liste am Anfang aus, weil sie die meisten Einträge sind. Du nimmst sie mit dem Filter **Anfragen** dazu. Aufrufe über REST und MCP stehen mit dem Namen ihrer Operation da, zum Beispiel `mandate.create`; die Route zeigt die Spalte **Detail**, die du über das Symbol rechts in der Kopfzeile der Liste einblendest.
- Ein Probelauf über die Schnittstellen trägt den Zusatz «(Probelauf)», zum Beispiel `batch (Probelauf)`, denn er hat nichts gespeichert. Die Filter **Probelauf** und **Ohne Probeläufe** zeigen nur Probeläufe oder blenden sie aus.
- Ändert jemand einen Datensatz in einem Schritt mehrmals, steht eine Änderung mit dem ersten alten und dem letzten neuen Wert da. Wurde die Änderung durch einen anderen Vorgang ausgelöst, zum Beispiel durch das Anlegen einer Firma, steht dieser unter **Ausgelöst von**.
- Die Änderungen eines einzelnen Datensatzes siehst du auch direkt in seinem Reiter [Verlauf](../../im-alltag/datensaetze-bearbeiten/verlauf-ansehen.md).
- Lesezugriffe werden ohne Feldwerte protokolliert. Hat eine Anfrage Datensätze gelesen, nennt ihr Reiter **Angesehen** sie; sonst fehlt der Reiter. Unter **Methode** steht der Name der Liste, die jemand gelesen hat, zum Beispiel `contact.address_list` für die Adressliste. Das gilt auch für Programme, die über REST oder MCP lesen: Dort stehen zusätzlich der Client und die Operation. Geheimnisse wie Passwörter speichert das Audit nie.
