---
description: "Trovare i documenti mancanti in atrion: cosa manca o scade in immobili, mandati e oggetti, e richiederlo per e-mail."
---

# Documenti mancanti

atrion mostra quali documenti mancano, sono scaduti o scadono presto. Li richiedi con pochi clic.

## Chi può farlo

Le persone con il ruolo **atrion User** o **atrion Administrator**, per i mandati che vedono. Quali documenti servono lo decide **atrion Administrator**.

## Passaggi

1. Apri **Amministrazione › Patrimonio immobiliare › Documenti mancanti**. L'elenco mostra per mandato, immobile e oggetto cosa manca o scade. Anche la **Panoramica** conta i documenti aperti di ogni mandato.

    ![Elenco dei documenti mancanti](../../../assets/screenshots/fehlende-dokumente/01-liste.png)

2. Nel record stesso si trovano in cima alla scheda **Documenti**. Fai clic su **Richiedi**.

    ![Documenti mancanti nella scheda](../../../assets/screenshots/fehlende-dokumente/02-reiter.png)

3. Scegli il contatto sotto **Richiedi a**, controlla il termine sotto **Termine entro** e fai clic su **Richiedi**. Il contatto riceve un'e-mail con un link e vi carica il documento. atrion lo archivia nel posto giusto.

    ![Richiedere un documento](../../../assets/screenshots/fehlende-dokumente/03-anfordern.png)

4. Quali documenti servono lo decidi sotto **Dati di base › Patrimonio immobiliare › Documenti richiesti**. Il **Preavviso (giorni)** stabilisce quanto prima della scadenza atrion avvisa.

    ![Documenti richiesti](../../../assets/screenshots/fehlende-dokumente/04-benoetigte-dokumente.png)

## Note

- L'elenco si apre con il filtro **Mandati scelti** e mostra i mandati scelti nel selettore delle società in alto a destra; senza scelta, tutti.
- All'inizio ogni immobile ha bisogno di una polizza assicurativa e di un estratto del registro fondiario.
- Passato il termine, atrion ricorda la richiesta al contatto una volta.
- La pagina dietro il link indica l'amministrazione che fa la richiesta e il documento desiderato. Il contatto può caricare più file con lo stesso link, per esempio ogni pagina da sola. atrion li archivia tutti nel record per cui hai fatto la richiesta; li vede solo chi vede il mandato. Il contatto non può scegliere un altro record.

    ![Pagina dietro il link dell'e-mail](../../../assets/screenshots/fehlende-dokumente/05-hochladen.png)

    ![Conferma dopo il caricamento](../../../assets/screenshots/fehlende-dokumente/06-hochgeladen.png)

- Quando un documento scade, una persona dei team del mandato o della sua amministrazione riceve un compito: prima l'addetto, poi il responsabile, poi gli altri membri.
- Tramite l'interfaccia: `document_missing` e `document_request`.
