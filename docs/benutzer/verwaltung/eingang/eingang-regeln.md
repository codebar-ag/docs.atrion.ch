---
description: "Regeln für den Eingang von atrion: je Dokumentart automatisch ablegen oder immer prüfen, und Aufgaben für eine Person anlegen."
---

# Regeln für den Eingang

Je Dokumentart legst du fest, ob atrion ein eindeutiges Dokument selbst ablegt und wer danach eine Aufgabe erhält.

## Wer darf das

Personen, die beide Rollen haben: **atrion Administrator** und **atrion Eingang: Ablegen**. Wer nur **atrion Eingang: Ablegen** hat, sieht die Regeln, ändert sie aber nicht.

## Schritte

1. Öffne **Eingang › Regeln**. Jede Dokumentart hat eine Regel. Am Anfang steht überall **Immer prüfen**. Die Liste zeigt, wie viele Dokumente schon geprüft wurden und bei wie vielen davon die Vorschläge stimmten.

    ![Regeln je Dokumentart](../../../assets/screenshots/eingang-regeln/01-regeln.png)

2. Öffne eine Regel. Wähle unter **Ablage** **Automatisch ablegen**, wenn atrion ein Dokument dieser Art selbst ablegen darf. Unter **Aufgabe für** wählst du die Person, die nach dem Ablegen eine Aufgabe erhält, und darunter, was zu tun ist.

    ![Eine Regel mit einer Aufgabe](../../../assets/screenshots/eingang-regeln/02-regel.png)

## Hinweise

- Automatisch legt atrion nur ab, wenn alles eindeutig ist. Sonst wartet das Dokument unter **Prüfen**.
- Nennt ein Dokument nur den Namen eines Mandats, prüft es immer eine Person. Automatisch abgelegt wird es erst, wenn auch die Mandatsnummer, ein Konto, die UID oder die E-Mail-Adresse des Eigentümers darin steht oder atrion die Liegenschaft findet, zum Beispiel über die Adresse. Eine Kundennummer allein genügt nicht. Verwaltungsverträge und Vollmachten ohne Mandatsnummer prüfst du deshalb selbst.
- Dokumentarten mit einer Partei, zum Beispiel Kündigung und Mietvertrag, prüft immer eine Person.
- Lass eine Dokumentart zuerst eine Weile auf **Immer prüfen** und schau, wie oft die Vorschläge stimmen. Stelle erst um, wenn höchstens eines von hundert Dokumenten falsch war.
- Dein Hosting-Partner kann die Erkennung vorher messen, mit einem Testsatz aus 162 erfundenen Dokumenten und deinem KI-Provider.
- Die Aufgabe erhält nur, wer das Mandat des Dokuments sieht.
- Über die Schnittstelle: `inbox_rule_search`, `inbox_rule_read` und `inbox_rule_update`.
