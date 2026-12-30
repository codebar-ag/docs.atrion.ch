---
description: "Ein neues Mandat in atrion anlegen: Mandatsart, Verwaltung und Rechtsträger erfassen. Schritt für Schritt mit Bildern."
---

# Mandat anlegen

Ein neues Mandat erfassen: welche Liegenschaft du für wen verwaltest.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**.

## Schritte

1. Öffne **Verwaltung › Mandate › Mandate** und klicke **Neu**. Das Mandat beginnt im Status **Entwurf**.

    ![Öffne Verwaltung › Mandate › Mandate und klicke Neu](../../../assets/screenshots/mandat-anlegen/01-neu.png)

2. Wähle unter **Grunddaten** die **Mandatsart** (zum Beispiel Mietliegenschaft oder Stockwerkeigentum), die **Verwaltung** und, mit der App [Berechtigungen](../../administration/berechtigungen/index.md), die **Teams**, die das Mandat zusätzlich zu denen seiner Verwaltung betreuen; ihre Mitglieder sehen es. **Beginn der Bewirtschaftung** ist heute, du kannst ihn ändern.

    ![Wähle unter Grunddaten Mandatsart, Verwaltung und Team](../../../assets/screenshots/mandat-anlegen/02-grunddaten.png)

3. Wähle unter **Rechtsträger** die **Partei**, der das Mandat gehört, zum Beispiel eine Erbengemeinschaft. Du findest sie über ihre Nummer, ihren Namen oder den Namen eines Mitglieds. Gehört das Mandat einer Person oder Firma, die noch keine Partei ist, wählst du sie unter **Oder Kontakt wählen**: atrion legt beim Speichern ihre Partei an. Die Adresse erscheint darunter. Mit **Speichern** oben speicherst du das Mandat.

    ![Wähle unter Rechtsträger einen Kontakt oder eine Partei](../../../assets/screenshots/mandat-anlegen/03-rechtstraeger.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255159820?dnt=1&title=0&byline=0&portrait=0" title="Video: Mandat anlegen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Leer gelassen, vergibt atrion die **Nummer** beim Speichern selbst. Nach der Aktivierung lässt sie sich nicht mehr ändern, ebenso die Mandatsart.
- Der Rechtsträger ist immer eine Partei: eine Person, eine Firma oder eine Gemeinschaft. Eine Partei kann Rechtsträger von nur einem Mandat sein.
- Sobald das Mandat aktiv ist, sind Rechtsträger, Verwaltungsart, MWST-Option und Verwaltung schreibgeschützt. Du änderst sie mit dem Knopf **Stammdaten ändern** und gibst dabei einen Grund an; er steht danach im Verlauf des Mandats. Hast du im Dialog nichts geändert, sagt atrion das und schreibt nichts in den Verlauf.
- Endet das Mandat schon fest, trägst du beim Anlegen **Ende der Bewirtschaftung** und den **Kündigungsgrund** ein. Das Mandat startet dann als gekündigt (nur **atrion Administrator**).
- **MWST-Option** ist die Vorgabe für neue Liegenschaften des Mandats; geführt wird die Option je Liegenschaft. **MWST-pflichtig** heisst, dass die Buchhaltung des Mandats im MWST-Register eingetragen ist.
- In der Buchhaltung folgt die Firma des Mandats diesen Angaben: Ist das Mandat nicht **MWST-pflichtig**, stehen auf seinen Rechnungen keine MWST und es gibt keine MWST-Abrechnungen. Sonst gilt die **MWST-Abrechnungsperiode**, ohne andere Angabe vierteljährlich. Bei einem aktiven Mandat änderst du sie mit **Stammdaten ändern**.
- **Geschäftsjahr endet im** nennt den Monat, mit dessen letztem Tag das Geschäftsjahr des Mandats schliesst; ohne andere Angabe Dezember. Bei einem aktiven Mandat änderst du ihn mit **Stammdaten ändern**. Offene Beträge aus der bisherigen Buchhaltung übernimmst du als [Eröffnungssaldi](../buchhaltung/eroeffnungssaldi.md).
- Wohnt der Rechtsträger im Ausland, behält seine Adresse ihr Land. Die Buchhaltung des Mandats ist trotzdem schweizerisch, in CHF und mit dem Schweizer Kontenplan.
- Ein irrtümlich erfasstes Mandat löscht ein **atrion Administrator** mit **Fehlerfassung löschen**, solange es im Entwurf ist und weder Liegenschaften noch Dokumente hat. Seine Firma bleibt archiviert erhalten.
- Wie du das Mandat danach aktivierst: [Mandat aktivieren](mandat-aktivieren.md).
