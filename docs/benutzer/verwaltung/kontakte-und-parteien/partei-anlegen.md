---
description: "Eine Partei in atrion erfassen: eine Gemeinschaft wie eine Erbengemeinschaft oder ein Ehepaar mit Art, Name und Adresse anlegen."
---

# Partei erfassen

Eine Partei anlegen, zum Beispiel eine Erbengemeinschaft, damit sie Rechtsträger eines Mandats werden kann.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**.

## Schritte

1. Öffne **Verwaltung › Kontakte › Parteien** und klicke **Neu**.

    ![Öffne Verwaltung › Kontakte › Parteien und klicke Neu](../../../assets/screenshots/partei-anlegen/01-neu.png)

2. Wähle die **Art**. Für eine Gemeinschaft wählst du **Gemeinschaft** und dazu die **Art der Gemeinschaft**, zum Beispiel **Erbengemeinschaft**. Trage die Adresse ein, an die Briefe gehen. Im Reiter **Mitglieder** trägst du die Mitglieder ein, mit Rolle, Anteil und **Mitglied ab**. Den Namen bildet atrion selbst; einen eigenen tippst du oben im Titel ein. Speichere dann mit **Speichern**.

    ![Wähle die Art und trage die Adresse ein](../../../assets/screenshots/partei-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255159970?dnt=1&title=0&byline=0&portrait=0" title="Video: Partei erfassen" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Hinweise

- Für eine Person oder Firma wählst du statt der Adresse einen bestehenden Kontakt als **Anschrift**.
- atrion vergibt die Parteinummer beim Speichern.
- Die Art einer Partei lässt sich nicht mehr ändern, sobald sie Mitglieder hat oder Rechtsträger eines Mandats ist.
- Jede Partei hat mindestens ein Mitglied, auch eine Gemeinschaft. Jede Art hat dazu eigene Regeln, die überall gelten, auch über die Schnittstelle oder ein MCP-Werkzeug:

    | Art der Gemeinschaft | Mitglieder | Firmen | Anteile | Rolle ohne Angabe |
    |---|---|---|---|---|
    | Ehepaar oder eingetragene Partnerschaft | 1 bis 2 | nein | keine | Ehegatte |
    | Konkubinat | 1 bis 2 | nein | freiwillig | Partner |
    | Wohngemeinschaft | ab 1 | nein | keine | Mitbewohnende |
    | Erbengemeinschaft | ab 1 | ja | keine | Erbberechtigte Person |
    | Miteigentum | ab 1 | ja | Pflicht, zusammen 100 % | Miteigentum |
    | Stockwerkeigentümergemeinschaft | ab 1 | ja | keine | Mitglied |
    | Einfache Gesellschaft | ab 1 | ja | freiwillig | Gesellschafter |
    | Anderes | ab 1 | ja | freiwillig | Mitglied |

- Ohne eigenen Namen bildet atrion den Namen einer Gemeinschaft aus ihren aktuellen Mitgliedern: «Anna und Beat Muster» für ein Paar, «Muster, Keller und Weber» für mehrere, ab vier Namen «Muster und Mitbeteiligte», «Erbengemeinschaft» mit der verstorbenen Person, «STWEG» mit der Strasse ihrer Liegenschaft. Wechselt ein Mitglied oder sein Name, passt atrion den Namen an und hält die Änderung im Verlauf fest.
- Eine STWEG ohne Liegenschaft heisst nach ihrer eigenen Strasse, aber nie nach einer Adresse mit **c/o**. Fehlt auch diese, heisst sie **Stockwerkeigentümergemeinschaft**, bis du die Liegenschaft erfasst.
- Einen eigenen Namen gibst du jeder Gemeinschaft im Titel, zum Beispiel «Familie Muster». Er bleibt, auch wenn Mitglieder oder Adresse ändern; **Von Hand gesetzter Name** ist dann angekreuzt. Leerst du den Titel und speicherst, bildet atrion den Namen wieder selbst.
- Unter **Bemerkung** notierst du, was nur ihr intern wissen müsst. Eine Gemeinschaft hat eine eigene Bemerkung; bei einer Person oder Firma ist es dieselbe wie beim Kontakt.
- Eine Person oder Firma ist automatisch ihr eigenes Mitglied.
- Legt ein Programm über die Schnittstelle eine Gemeinschaft an, die es mit denselben Mitgliedern schon gibt, lehnt atrion ab. Verglichen werden nur Gemeinschaften: Die eigene Partei einer Person zählt nicht als doppelt.
- **Mitglied ab** ist bei einer Gemeinschaft auf heute gesetzt. Weiss niemand, seit wann jemand dazugehört, leerst du das Feld: Die Mitgliedschaft gilt dann für jeden Tag. Bei einer Person oder Firma bleibt es leer.
- Weitere Mitglieder fügst du später in der Partei mit **Mitglied hinzufügen** hinzu. Wer schon dazugehört, siehst du unter [Parteien ansehen](parteien.md).
