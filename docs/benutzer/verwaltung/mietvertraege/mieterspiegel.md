---
description: "Mieterspiegel in atrion: alle Objekte einer Liegenschaft oder eines Mandats mit Mietpartei, Mietzins und Leerstand an einem Stichtag."
---

# Mieterspiegel

Der Mieterspiegel zeigt an einem Stichtag, wer wo mietet, was es kostet und was leer steht.

## Wer darf das

Personen mit der Rolle **atrion User** oder **atrion Administrator**, bei den Mandaten, die sie sehen.

## Schritte

1. Öffne **Verwaltung › Mietverträge › Mieterspiegel**. Jedes Objekt steht einmal da, mit Mietpartei, Nettomiete, Nebenkosten und Bruttomiete. Mit dem Symbol rechts im Kopf der Liste blendest du den **Leerstandsgrund** ein: Er steht bei leeren Objekten, wenn er mehr sagt als «Leerstand», zum Beispiel «Umbau».

    ![Mieterspiegel einer Liegenschaft](../../../assets/screenshots/mieterspiegel/01-liste.png)

2. Mit **Stichtag** wählst du einen anderen Tag, auch in der Vergangenheit oder Zukunft, und auf Wunsch ein Mandat oder eine Liegenschaft.

    ![Stichtag des Mieterspiegels wählen](../../../assets/screenshots/mieterspiegel/02-stichtag.png)

3. Am Mandat und an der Liegenschaft zeigt **Vertragsmietzins pro Monat** die Summe von heute. Ein Klick öffnet den Mieterspiegel dazu.

    ![Vertragsmietzins an der Liegenschaft](../../../assets/screenshots/mieterspiegel/03-vertragsmietzins.png)

## Hinweise

- Ein Objekt, in dem die Eigentümerschaft selbst wohnt, steht auf **Selbst bewohnt** und zählt nicht als Leerstand. Dasselbe gilt für **Eigennutzung**: Die Eigentümerschaft braucht das Objekt selbst, ohne dort zu wohnen. Beide findest du mit dem gleichnamigen Filter.
- Übergebt ihr die Bewirtschaftung einer Liegenschaft, bleibt das Objekt bis zum letzten Tag vermietet, nicht gekündigt. Danach zählt es nicht als leer, denn ihr bewirtschaftet es nicht mehr.
- Fläche, Differenz zum [Soll-Mietzins](../bestand/soll-mietzins.md), Preis pro m² und Jahr und Referenzzinssatz blendest du mit dem Symbol rechts im Kopf der Liste ein. Der Filter **Unter dem Soll-Mietzins** zeigt, wo du weniger verlangst.
- Für Excel wählst du die Zeilen aus und dann **Aktionen › Exportieren**.
- Ein KI-Assistent beantwortet mit `lease_rent_roll` Fragen wie «Wer wohnt in 12/101 und seit wann?».
