---
modul: atrion_kai
version: 20.0.1.6.0
quelle: 6ed9148d
description: "Was Kai kann: Fragen zur Immobilienbewirtschaftung stellen, Quellen ansehen, Wissensdatei laden, Modell wählen und Kai über MCP nutzen."
---

# Kai

Hier fragst du den Immobilienexperten von atrion und siehst, worauf seine Antworten beruhen.

## Zweck

Wie hoch darf eine Kaution sein? Welche Frist gilt für eine Mängelrüge? Kai beantwortet Fragen zu Mietrecht, Stockwerkeigentum, Verwaltung, Bau und Bewertung in der Schweiz. Frag, wie du sprichst: Tippfehler und halbe Sätze stören nicht, und Kai fragt zurück, wenn etwas unklar ist. Bevor er antwortet, sucht er an diesen Orten:

| Woher | Was |
|---|---|
| **Wissensdatei** | Gesetze, Urteile, Veröffentlichungen von Behörden, Lehrmittel und Fachartikel |
| **Hauswissen** | was in einer Verwaltung gilt, zum Beispiel ihre Hausordnung oder ihre üblichen Antworten |
| **Daten von atrion** | Mandate, Liegenschaften, Objekte, Mietverträge, Mietparteien und Fristen, die du selbst sehen darfst |
| **Dokumente** | der Text von Dokumenten, zum Beispiel aus einem PDF im Dossier |
| **Eingang und E-Mails** | was hereingekommen ist, und die E-Mail dazu |
| **Buchhaltung** | Rechnungen, Zahlungen, offene Posten und Kontosaldi |
| **Dokumentation von atrion** | wie etwas in atrion geht, mit dem Link auf die Seite |
| **Internet** | wenn das andere nicht reicht, zum Beispiel für aktuelle Zinssätze oder kantonale Formulare: zuerst auf Seiten von Bund, Kantonen, Gerichten und Städten, danach überall |

Hinter jeder Aussage stehen die Nummern der Quellen. Eine Quelle aus dem Internet ist als **Internet** gekennzeichnet. Findet Kai nichts, sagt er das. Steht hinter einer Aussage **Ohne Quelle** oder **Berechnet oder nicht in der Quelle** mit einem Datum, einer Zahl oder einem Artikel, konnte atrion sie nicht belegen: Prüfe sie selbst. Das betrifft vor allem Fristen, die Kai aus einem Datum berechnet. Einen Betrag, der sich in einem Schritt aus belegten Zahlen ergibt, rechnet atrion nach und markiert ihn nicht. Ganze Zahlen unter 100, zum Beispiel «30 Tage», vergleicht atrion nicht, weil sie in Gesetzen oft als Wort stehen.

Neuere und verbindliche Quellen zählen mehr als ältere. Hat sich das Gesetz seit einer Quelle geändert, steht das dabei. Kai ersetzt keine Rechtsberatung: Prüfe wichtige Punkte in der Quelle.

## Installation

Die App gehört zu jeder Installation von atrion, du installierst sie nicht einzeln. Dein Hosting-Partner setzt vorher den Schlüssel der Wissensdatei auf dem Server. Damit Kai zwei Fragen gleichzeitig beantwortet, braucht Odoo dort `max_cron_threads` von mindestens 3. Danach braucht Kai zwei Dinge, beide unter **Kai › Konfiguration**: die Wissensdatei und ein Modell. Solange eines davon fehlt, steht auf der Startseite **Kai ist noch nicht eingerichtet**.

## Funktionen

![Kai mit dem Fragefeld, dem Land und dem Kanton](../../assets/screenshots/atrion_kai/01-fragen.png)

| Funktion | Wo |
|---|---|
| Frage stellen und weiterfragen | **Kai › Fragen** |
| Frühere Fragen über Nummer oder Wort finden, archivieren und wiederherstellen | **Kai › Fragen**, links |
| Zitat einer Quelle ansehen, ihre Seite oder das Original öffnen | Nummer in der Antwort anklicken |
| Datensätze hinter einer Zahl ansehen und öffnen | Nummer in der Antwort anklicken |
| Kai zu einem Mietvertrag, Objekt, einer Liegenschaft oder einem Kontakt fragen | **Kai fragen** oben im Formular |
| Land und Kanton wählen, deren Recht zählt | unter dem Fragefeld |
| Antwort kopieren | unter der Antwort |
| Ein Gespräch als **Hilfreich** oder **Stimmt nicht** bewerten, auf Wunsch mit einem Text | beim Archivieren |
| Quellen in einer Liste ansehen, sortieren, filtern, gruppieren und durchsuchen | **Kai › Quellen** |
| Hauswissen schreiben, ändern, archivieren und löschen | **Kai › Hauswissen** |
| Sehen, was gefragt wurde und was offen blieb | **Kai › Protokoll** |
| Modell wählen und Wissensdatei ersetzen | **Kai › Konfiguration** |

Jede Frage hat einen kurzen Titel und eine Nummer, zum Beispiel **#2 Höhe der Kaution**.

Öffnest du Kai über **Kai fragen** in einem Formular, weiss er, worum es geht: «Wie hoch ist die Kaution?» meint dann diesen Mietvertrag.

Kai zählt und summiert auch, zum Beispiel leere Objekte pro Liegenschaft oder Mietzinse pro Mandat. Auf Wunsch sagt er dir, was sich an einem Datensatz geändert hat, welche Kommentare und E-Mails dort stehen und welche Aufgaben offen sind. Für Kommentare und E-Mails muss auch **Eingang und E-Mails** eingeschaltet sein.

Diese Mietzinse rechnet Kai nach festen Regeln und zeigt den Rechenweg mit der amtlichen Quelle:

- eine Änderung des Referenzzinssatzes um einen Schritt von 0.25 Prozentpunkten, solange er unter 5 Prozent liegt
- den Teil der Teuerung, der auf den Mietzins überwälzt werden darf
- den Mietzins bei einem indexierten Vertrag

Den Referenzzinssatz und den Landesindex nimmt Kai aus den [Registern von atrion](../stammdaten/l10n_ch_rent_index.md), nie aus einem Text der Wissensdatei.

Mehrere Schritte des Referenzzinssatzes auf einmal, pauschale Kostensteigerungen, den Mietzins für einen Teil eines Monats und die Rendite rechnet er nicht nach festen Regeln.

Wo es hilft, hat eine Antwort eine Tabelle und fett gedruckte Wörter. Steht jede Zahl der Tabelle in den Quellen, haben alle dieselbe Einheit und ist keine negativ, kann Kai sie auch als Linien- oder Balkendiagramm zeichnen. Kopierst du die Antwort, kommt die Tabelle in Excel als Tabelle an.

Im **Hauswissen** steht, was nur in einer Verwaltung gilt. Jeder Text gehört zu einer Verwaltung. Kai nennt ihn in der Antwort als **Hauswissen**, getrennt vom Gesetz. Sagt ein Gesetz etwas anderes, gilt das Gesetz. Schreib keine Personendaten hinein.

### Datensätze hinter einer Zahl

Fragst du nach deinen eigenen Daten, zeigt Kai die Datensätze hinter der Antwort. Das gilt für eine Anzahl, eine Liste und eine Summe.

Bei einer Anzahl oder Liste stehen die ersten 10 Datensätze meistens direkt unter der Antwort. Mit **Alle anzeigen** öffnest du die ganze Liste. Bei einer Summe steht dort ein Knopf, zum Beispiel **Die 24 Datensätze anzeigen**. Die Liste öffnet sich auch, wenn du die Nummer in der Antwort oder den Namen unter **Quellen** anklickst.

- Zuoberst steht, wonach gesucht wurde, bei einer Summe auch das Total. Die Beträge in der Liste ergeben zusammen dieses Total.
- Ein Klick auf einen Datensatz öffnet ihn in atrion.
- Eine lange Liste zeigt zuerst 50 Einträge. **Mehr anzeigen** lädt die nächsten 50.
- Einträge ohne Betrag stehen zuoberst und tragen den Hinweis **Kein Betrag**.
- Mietzinse aus Mietverträgen im Entwurf zählen in einer Summe nicht mit. Die Liste sagt, wie viele es sind.
- Bei Mietverträgen steht dabei, wie viele gekündigt sind und noch laufen, erst später beginnen, beendet oder im Entwurf sind.

atrion liest die Liste jedes Mal neu, wenn du sie öffnest, und prüft dabei deine Rechte. Was seither gelöscht wurde oder was du nicht mehr sehen darfst, fehlt darin, und die Liste nennt die Anzahl. Hat sich ein Total seit der Antwort geändert, steht auch das frühere da.

Zahlen in Antworten aus der Zeit vor dieser Funktion haben keine Liste. Stell die Frage dann nochmals.

### Kanton

Manche Regeln sind in jedem Kanton anders, zum Beispiel der Grenzabstand einer Hecke. Darum steht unter dem Fragefeld der Kanton. Vorgewählt ist der Kanton der Liegenschaft, wenn Kai aus ihr, einem ihrer Objekte oder einem Mietvertrag geöffnet wurde. Sonst gilt der Kanton unter **Kai › Konfiguration**. Die Wahl bleibt beim Gespräch gespeichert.

Unter dem Fragefeld stehen zwei Marken: das Land und der Kanton. Zur Wahl steht nur die Schweiz. Ein Klick auf den Kanton öffnet eine Karte mit allen 26 Kantonen, ein Klick auf das Land führt über das Land zur gleichen Karte. Mit **Kanton suchen** findest du einen Kanton über den Namen oder das Kürzel, auch ohne Umlaute und auf Französisch oder Italienisch: «zurich», «GE» und «Ginevra» gehen alle. Mit der Tastatur bewegst du dich mit den Pfeiltasten, die Eingabetaste wählt, Escape schliesst. Unter den Marken steht, welches Recht gilt.

![Karte mit den 26 Kantonen](../../assets/screenshots/atrion_kai/02-kanton.png)

Wähle zuoberst **Ganze Schweiz, kein bestimmter Kanton** für eine allgemeine Frage. Kai antwortet dann nach Bundesrecht und mit Quellen, die in der ganzen Schweiz gelten. Kommt es auf den Kanton an, sagt er das. Die Regel eines Kantons nimmt er nur dazu, wenn die Frage einen Kanton nennt, wenn sie Kantone vergleicht oder wenn die Liegenschaft in einem Kanton liegt.

Kennt Kai die Liegenschaft, um die es geht, zählt ihr Kanton vor dem gewählten. Weichen die beiden voneinander ab, sagt Kai das. Auch ein Kanton, der in der Frage steht, zählt vor dem gewählten.

Beruht eine Antwort auf einer kantonalen Regel, sagt ein Satz, in welchem Kanton sie gilt, und unter der Antwort steht der Kanton als Badge. Ohne kantonale Regel gibt es keinen Badge. Welche Kantone Kai kennt, hängt von der Wissensdatei ab. Hat er die Regeln eines Kantons nicht, sagt er das und nimmt nicht die eines anderen.

Vergleicht deine Frage Kantone, zählen alle, die sie nennt, unabhängig von der Wahl unter dem Fragefeld.

### Gemeinde

Manches regelt die Gemeinde, zum Beispiel in ihrem Baureglement. Die Regel einer Gemeinde gilt nur dort. Kai nimmt sie deshalb nur, wenn er die Gemeinde kennt: aus der Liegenschaft, aus deiner Frage oder aus deinen früheren Fragen im selben Gespräch. Eine Gemeinde wählen kannst du auf der Seite nicht.

Weiss Kai die Gemeinde nicht, fragt er: «Die Regel hängt von der Gemeinde ab. Um welche Gemeinde geht es?» Antworte einfach mit dem Namen. Fehlen ihre Reglemente, sagt er: «Kai hat die Reglemente der Gemeinde … noch nicht.» Im Moment kennt er nur Gemeinden im Kanton Basel-Landschaft, und auch diese nur, soweit ihre Reglemente in der Wissensdatei sind.

### Quellen ansehen

**Kai › Quellen** zeigt die Quellen der Wissensdatei in einer Liste: **Art**, **Titel**, **Nummer**, **Herkunft**, **Datum** und **Status**. Zuoberst steht die neuste. Klicke auf einen Spaltentitel, um danach zu sortieren. Oben rechts steht, wie viele Quellen es sind. Mit den Pfeilen daneben blätterst du weiter.

![Liste der Quellen mit Art, Herkunft, Datum und Status, hier mit Beispielen](../../assets/screenshots/atrion_kai/03-quellen.png)

Das Suchfeld findet Wörter aus Titel, Nummer, Art, Herkunft, Datum, Thema und Autor, auch ohne Akzente. Mit dem Pfeil im Suchfeld öffnest du die Filter, zum Beispiel nach Status, Art, Herkunft oder Datum, und gruppierst die Liste nach **Art**, **Herkunft**, **Status** oder **Jahr**. Was nicht mehr gilt, blendet am Anfang der Filter **Ohne Historisches** aus. Über der Liste steht, wie viele Quellen das sind. Mit **Historisches anzeigen** siehst du auch diese.

| Status | Bedeutung |
|---|---|
| **Gültig** | gilt heute |
| **Teilweise überholt** | seit der Quelle hat sich ein Teil des Rechts geändert |
| **Gilt später** | beschlossen, aber noch nicht in Kraft |
| **Historisch** | gilt nicht mehr |
| **Nicht geprüft** | die Wissensdatei sagt nicht, ob die Quelle noch gilt |

Den Status **Teilweise überholt** oder **Historisch** kannst du in einer Antwort und auf der Seite der Quelle anklicken. Dann steht dort, was sich geändert hat und, falls Kai sie kennt, welche Quelle heute gilt.

Ein Klick auf eine Zeile öffnet die Quelle mit ihren Angaben und kurzen Zitaten. Weicht der Titel vom amtlichen ab, steht dieser als **Amtlicher Titel** dabei.

![Eine Quelle mit ihren Angaben und Stellen, hier ein Beispiel](../../assets/screenshots/atrion_kai/04-quelle.png)

### Früheres Recht

Fragst du nach heute, antwortet Kai mit dem, was heute gilt. Fragst du nach früher, zum Beispiel «Was galt 2019 bei einer Mietzinserhöhung?», nimmt er auch alte Fassungen dazu. Er sagt zuerst, was heute gilt, und dann, was damals galt.

Eine alte Quelle ist als **Historisch, gilt nicht mehr** gekennzeichnet, mit dem Verweis auf die Quelle, die sie abgelöst hat. Ist eine Regel schon beschlossen, gilt aber erst später, steht **Noch nicht in Kraft** dabei. Am Tag, an dem sie in Kraft tritt, wechselt das von selbst. Welche alten Fassungen Kai kennt, hängt von der Wissensdatei ab.

### Weiterfragen und archivieren

In einem Gespräch weiss Kai noch, um welche Datensätze es ging: Frag nach einem Mietvertrag und dann einfach weiter, zum Beispiel «Und wer wohnt dort?». Er schaut sie dafür nochmals an, mit deinen Rechten.

Archivierst du ein Gespräch, das Kai beantwortet hat, fragt er dich, wie es war. **Ohne Feedback archivieren** geht immer. Archivierst du es später nochmals, bleibt dein Feedback stehen. Klickst du die gewählte Bewertung nochmals an und archivierst, ist es weg.

Kai antwortet im Hintergrund, auf bis zu zwei Fragen gleichzeitig. Sind vor deiner noch andere Fragen an der Reihe, wartet sie kurz. Du kannst die Seite verlassen: Die Frage bleibt stehen, und die Antwort steht dort, wenn du zurückkommst. Ist atrion kurz nicht erreichbar, zum Beispiel bei einem Neustart, wartet die Seite weiter und zeigt die Antwort, sobald sie da ist. Kommt keine Antwort, steht der Grund unter der Frage, mit dem Knopf **Nochmals fragen**.

Von einer Quelle zeigt Kai kurze Zitate, nie das ganze Dokument. Ist sie im Web veröffentlicht, führt ein Link zum Original.

### Kai über REST und MCP

Auch Programme und KI-Assistenten wie Claude können Kai fragen, über die [REST-API](../../api/grundlagen.md) oder über [MCP](../../mcp/index.md), mit denselben Quellen:

| REST: `POST /api/atrion/v1/op/…` | MCP | Was es tut |
|---|---|---|
| `kai.ask` | `kai_ask` | Fragen und mit `conversation` weiterfragen. Ein neues Gespräch kann mit `about` einen Datensatz mitgeben, als Art (`lease`, `unit`, `property`, `contact`) und ID. `country` und `canton` wählen Land und Kanton. `country` allein meint die ganze Schweiz, `canton` allein gilt wie bisher. `municipality` nennt die Gemeinde mit ihrer BFS-Nummer. |
| `kai.conversation` | `kai_conversation` | Ein eigenes Gespräch mit allen Antworten lesen |
| `kai.conversations` | `kai_conversations` | Eigene Gespräche auflisten und durchsuchen |
| `kai.archive` | `kai_archive` | Archivieren, mit oder ohne Feedback der Person |
| `kai.restore` | `kai_restore` | Aus dem Archiv zurückholen |
| `kai.retry` | `kai_retry` | Fragen, die Kai nicht beantworten konnte, nochmals stellen |
| `kai.search` | `kai_search` | Passende Stellen mit kurzem Zitat und Quelle finden, ohne dass Kai antwortet. Auch hier wählen `country`, `canton` und `municipality`, wessen Regeln zählen. |
| `kai.sources` | `kai_sources` | Quellen auflisten, suchen, filtern (`art`, `origin`, `status`, `year`) und sortieren (`sort`, `descending`). `filters` nennt, was zur Auswahl steht. Historisches kommt mit, ausser mit `"historical": false`. |
| `kai.source` | `kai_source` | Eine Quelle mit ihren Angaben und kurzen Zitaten lesen |

Eine Frage über REST:

```bash
curl https://kunde.atrion.ch/api/atrion/v1/op/kai.ask \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Wie hoch darf die Kaution sein?", "about": {"resource": "lease", "id": "<uuid>"}, "canton": "ZH"}'
```

Der Aufruf wartet bis zu zwei Minuten auf die Antwort. Mit `"wait": false` kommt er sofort zurück, und `kai.conversation` liest die Antwort später. Weiterfragen über MCP, ohne zu warten:

```json
{"name": "kai_ask", "arguments": {"text": "Und bei einem Geschäftsraum?", "conversation": "<uuid>", "wait": false}}
```

Die Antwort nennt ihre Quellen (`sources`) und die Kantone ihrer Regeln (`cantons`). In `blocks` steht der Text, mit denselben Markierungen wie auf der Seite: `no_source` für eine Aussage ohne Quelle, `unconfirmed` für Angaben, die nicht in der Quelle stehen. Eine Tabelle (`kind`: `table`) hat `columns`, `rows` und, wenn Kai sie zeichnet, `chart`. `bold` nennt die fetten Wörter. Gilt die Regel einer Gemeinde, steht sie bei der Quelle als `municipality`.

Das Token handelt mit den Rechten und Scopes seiner Person und sieht nur ihre eigenen Gespräche. Mit einem Zugang «nur lesen» lassen sich Gespräche lesen, aber keine Fragen stellen. Hauswissen schreibt auch hier nur **atrion Administrator**.

Hat ein Gespräch Dokumente, E-Mails oder andere fremde Texte gelesen, sucht Kai für Fragen von Programmen nicht mehr im Internet.

## Einstellungen

![Konfiguration von Kai](../../assets/screenshots/atrion_kai/05-konfiguration.png)

| Einstellung unter **Kai › Konfiguration** | Bedeutung |
|---|---|
| **Modell** | Das Chatmodell, das die Antworten schreibt. Zur Auswahl stehen die Modelle deiner Provider unter **KI › Provider**, die Personendaten erhalten dürfen. |
| **Fragen stellen** | **Alle mit atrion Zugang** oder **Nur atrion Administration** |
| **Land** | Zur Wahl steht nur die Schweiz. |
| **Kanton** | Wessen kantonale Regeln zählen, wenn keine Liegenschaft bekannt und nichts anderes gewählt ist. Vorgegeben ist der Kanton aus der Adresse der Firma, **atrion Administrator** kann einen anderen vorgeben oder das Feld leeren: Dann gilt die ganze Schweiz. |
| **Daten von atrion** | Ob Kai Daten nachschlägt, mit den Rechten der Person, die fragt. Er liest nur und ändert nichts. |
| **Dokumente** | Ob Kai Dokumente findet und ihren Text liest. Einen Scan liest er nur, wenn atrion den Text darin erkannt hat. |
| **Eingang und E-Mails** | Ob Kai den Eingang liest, für Personen mit der Rolle **atrion Eingang** |
| **Buchhaltung** | Ob Kai die Buchhaltung liest, für Personen mit einer Rolle in der Buchhaltung von Odoo |
| **Internet** | Ob Kai im Internet sucht. Das geht mit OpenAI und Azure Foundry. Der Provider verrechnet jede Suche, eine Frage kann zwei brauchen. |
| **Stellen vom Modell sortieren lassen** | Ob das Modell die 30 besten Stellen der ersten Suche sortiert, bevor Kai die besten 10 liest. Das ist ein zusätzlicher Aufruf beim Provider für jede Frage, er kostet und dauert bis zu 8 Sekunden. Am Anfang ausgeschaltet. |
| **Kai über MCP** | Ob KI-Assistenten Kai fragen dürfen |
| **knowledge.sqlite ersetzen** | Lädt eine neue Wissensdatei. Kai antwortet sofort damit, die bisherige bleibt, bis du die neue bestätigst. atrion prüft sie vorher ganz und sucht probeweise darin. Klappt das nicht, ändert sich nichts. |
| **Neue Datei bestätigen**, **Zurück zur bisherigen Datei** | Erscheinen nach dem Laden. Bestätigen löscht die bisherige Datei, zurück löscht die neue. Beides gilt nur für die Datei, die du siehst: Hat inzwischen jemand eine andere geladen, lädst du die Seite neu und schaust nochmals. |

Unter **Konfiguration** steht auch, welche Wissensdatei Kai verwendet: **Erstellt** (wann sie erstellt wurde), **Format**, **Embedding-Modell** und die Anzahl **Quellen** und **Stellen**. Lädst du mehrere Dateien nacheinander, ohne zu bestätigen, bleiben nur die letzte neue und die zuletzt bestätigte.

Die Wissensdatei ist verschlüsselt. Ohne den Schlüssel auf dem Server lässt sie sich nicht öffnen. Soll der Schlüssel wechseln, bestätige zuerst die neue Datei, erst danach wechselt dein Hosting-Partner den Schlüssel: Die bisherige Datei braucht noch den alten. Nach dem Wechsel antwortet Kai wieder, sobald eine Datei mit dem neuen Schlüssel geladen ist.

Wer den Server betreibt, macht dasselbe auf der Kommandozeile: Stand zeigen, Datei laden, bestätigen oder zurückgehen. Mit `--json` kommt das Ergebnis als JSON.

```bash
odoo atrion_kai -c odoo.conf -d <datenbank> status
odoo atrion_kai -c odoo.conf -d <datenbank> load knowledge.sqlite
odoo atrion_kai -c odoo.conf -d <datenbank> confirm
odoo atrion_kai -c odoo.conf -d <datenbank> back
```

## Rechte

Fragen darf, wer in atrion arbeitet, ausser du beschränkst es auf die Administration. In Kai siehst du nur deine eigenen Fragen. Ändern lassen sich davon nur der Titel, das Archiv, das Land, der Kanton, die Gemeinde und dein Feedback, auch über die Schnittstellen von Odoo. Alles andere schreibt nur Kai. Die Konfiguration sieht nur **atrion Administrator**.

**Hauswissen** schreibt, ändert und löscht nur **atrion Administrator**. Alle anderen erhalten daraus Antworten, aber nur, wenn eines ihrer Teams für diese Verwaltung arbeitet. Archivierst du einen Text, verwendet Kai ihn nicht mehr, und du kannst ihn zurückholen. **Fehlerfassung löschen** entfernt ihn endgültig. In früheren Antworten bleibt das kurze Zitat stehen.

Das Audit protokolliert alles, was mit Kai geschieht, damit er laufend besser wird: jede Frage und Antwort mit den gefundenen Stellen, Fragen ohne Antwort, Fehler, Bewertungen, nachgeschlagene Daten, Suchen und geöffnete Quellen. **Kai › Protokoll** zeigt diese Einträge, auch dein Feedback mit dem Text. Den Menüpunkt sieht nur, wer das Audit lesen darf, und damit auch die Fragen aller anderen.

Mit einer Frage gehen die Frage, die gefundenen Stellen und die nachgeschlagenen Daten an den gewählten Provider. Solange kein Modell gewählt ist, geht nichts hinaus. Eine Suche im Internet geht weiter an die Suchmaschine des Providers. Suchbegriffe mit dem Namen eines Kontakts oder einer Adresse sendet Kai nicht.

Briefe, E-Mails, Rechnungen und Seiten im Internet schreiben andere. Auch Hauswissen behandelt Kai so. Damit ein Text darin Kai nicht dazu bringt, deine Daten in eine Suchmaschine zu schreiben, zählen für eine Suche danach nur noch die Fragen, die du in diesem Gespräch selbst getippt hast. Was Kai gelesen oder geantwortet hat, kommt nicht hinein. Kopierst du einen fremden Text in deine Frage, zählt er als deine Frage. Fragt ein Programm oder ein KI-Assistent über REST oder MCP, sucht Kai danach gar nicht mehr im Internet.
