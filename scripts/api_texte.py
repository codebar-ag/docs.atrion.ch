"""Übersetzung der Texte aus der OpenAPI-Beschreibung (Englisch) für die API-Referenz und die MCP-Werkzeuge.

Die Schnittstelle liefert ihre Beschreibungen nur englisch. Damit jede Sprache der Doku eigene Seiten
hat, übersetzt dieses Modul sie für de, fr und it:

1. MUSTER: wiederkehrende Sätze (Suchen, Lesen, Anlegen, Filter …) mit einem Begriff aus BEGRIFFE.
2. EINZEL: alle übrigen Sätze, einzeln übersetzt.
3. FELDER: Feldbezeichnungen, einmal aus den Übersetzungen der atrion-Module (i18n/*.po im core) übernommen.

Ein neuer Text der Schnittstelle ohne Übersetzung bleibt englisch; scripts/gen_api_referenz.py meldet ihn
und bricht mit --check ab, damit er hier ergänzt wird.
"""
import re

# Begriff: je Sprache (unbestimmt im Akkusativ, Genitiv bestimmt, Einzahl, Mehrzahl mit Artikel)
BEGRIFFE = {
    "address": {"de": ("eine Adresse", "der Adresse", "Adresse", "Adressen"),
                "fr": ("une adresse", "de l'adresse", "adresse", "les adresses"),
                "it": ("un indirizzo", "dell'indirizzo", "indirizzo", "gli indirizzi")},
    "address type": {"de": ("eine Adressart", "der Adressart", "Adressart", "Adressarten"),
                     "fr": ("un type d'adresse", "du type d'adresse", "type d'adresse", "les types d'adresse"),
                     "it": ("un tipo di indirizzo", "del tipo di indirizzo", "tipo di indirizzo", "i tipi di indirizzo")},
    "bank account usage": {"de": ("eine Kontoverwendung", "der Kontoverwendung", "Kontoverwendung", "Kontoverwendungen"),
                           "fr": ("un usage de compte bancaire", "de l'usage de compte bancaire", "usage de compte bancaire", "les usages de compte bancaire"),
                           "it": ("un uso del conto bancario", "dell'uso del conto bancario", "uso del conto bancario", "gli usi del conto bancario")},
    "communication type": {"de": ("eine Kommunikationsart", "der Kommunikationsart", "Kommunikationsart", "Kommunikationsarten"),
                           "fr": ("un type de communication", "du type de communication", "type de communication", "les types de communication"),
                           "it": ("un tipo di comunicazione", "del tipo di comunicazione", "tipo di comunicazione", "i tipi di comunicazione")},
    "contact": {"de": ("einen Kontakt", "des Kontakts", "Kontakt", "Kontakte"),
                "fr": ("un contact", "du contact", "contact", "les contacts"),
                "it": ("un contatto", "del contatto", "contatto", "i contatti")},
    "gender": {"de": ("ein Geschlecht", "des Geschlechts", "Geschlecht", "Geschlechter"),
               "fr": ("un sexe", "du sexe", "sexe", "les sexes"),
               "it": ("un sesso", "del sesso", "sesso", "i sessi")},
    "import run": {"de": ("einen Importlauf", "des Importlaufs", "Importlauf", "Importläufe"),
                   "fr": ("une exécution d'import", "de l'exécution d'import", "exécution d'import", "les exécutions d'import"),
                   "it": ("un'esecuzione di importazione", "dell'esecuzione di importazione", "esecuzione di importazione", "le esecuzioni di importazione")},
    "industry or occupation": {"de": ("eine Branche oder einen Beruf", "der Branche oder des Berufs", "Branche/Beruf", "Branchen und Berufe"),
                               "fr": ("une branche ou profession", "de la branche ou profession", "branche/profession", "les branches et professions"),
                               "it": ("un ramo o una professione", "del ramo o della professione", "ramo/professione", "i rami e le professioni")},
    "kind of community": {"de": ("eine Art der Gemeinschaft", "der Art der Gemeinschaft", "Art der Gemeinschaft", "Arten der Gemeinschaft"),
                          "fr": ("un type de communauté", "du type de communauté", "type de communauté", "les types de communauté"),
                          "it": ("un tipo di comunione", "del tipo di comunione", "tipo di comunione", "i tipi di comunione")},
    "kind of management": {"de": ("eine Verwaltungsart", "der Verwaltungsart", "Verwaltungsart", "Verwaltungsarten"),
                           "fr": ("un type de gérance", "du type de gérance", "type de gérance", "les types de gérance"),
                           "it": ("un tipo di amministrazione", "del tipo di amministrazione", "tipo di amministrazione", "i tipi di amministrazione")},
    "legal form": {"de": ("eine Rechtsform", "der Rechtsform", "Rechtsform", "Rechtsformen"),
                   "fr": ("une forme juridique", "de la forme juridique", "forme juridique", "les formes juridiques"),
                   "it": ("una forma giuridica", "della forma giuridica", "forma giuridica", "le forme giuridiche")},
    "management unit": {"de": ("eine Verwaltung", "der Verwaltung", "Verwaltung", "Verwaltungen"),
                        "fr": ("une gérance", "de la gérance", "gérance", "les gérances"),
                        "it": ("un'amministrazione", "dell'amministrazione", "amministrazione", "le amministrazioni")},
    "mandate": {"de": ("ein Mandat", "des Mandats", "Mandat", "Mandate"),
                "fr": ("un mandat", "du mandat", "mandat", "les mandats"),
                "it": ("un mandato", "del mandato", "mandato", "i mandati")},
    "mandate status": {"de": ("einen Mandatsstatus", "des Mandatsstatus", "Mandatsstatus", "Mandatsstatus"),
                       "fr": ("un statut de mandat", "du statut de mandat", "statut de mandat", "les statuts de mandat"),
                       "it": ("uno stato del mandato", "dello stato del mandato", "stato del mandato", "gli stati del mandato")},
    "mandate type": {"de": ("eine Mandatsart", "der Mandatsart", "Mandatsart", "Mandatsarten"),
                     "fr": ("un type de mandat", "du type de mandat", "type de mandat", "les types de mandat"),
                     "it": ("un tipo di mandato", "del tipo di mandato", "tipo di mandato", "i tipi di mandato")},
    "marital status": {"de": ("einen Zivilstand", "des Zivilstands", "Zivilstand", "Zivilstände"),
                       "fr": ("un état civil", "de l'état civil", "état civil", "les états civils"),
                       "it": ("uno stato civile", "dello stato civile", "stato civile", "gli stati civili")},
    "membership": {"de": ("eine Mitgliedschaft", "der Mitgliedschaft", "Mitgliedschaft", "Mitgliedschaften"),
                   "fr": ("une affiliation", "de l'affiliation", "affiliation", "les affiliations"),
                   "it": ("un'appartenenza", "dell'appartenenza", "appartenenza", "le appartenenze")},
    "membership end reason": {"de": ("einen Grund für das Ende einer Mitgliedschaft", "des Grunds für das Ende einer Mitgliedschaft", "Grund des Endes", "Gründe für das Ende von Mitgliedschaften"),
                              "fr": ("un motif de fin d'affiliation", "du motif de fin d'affiliation", "motif de fin", "les motifs de fin d'affiliation"),
                              "it": ("un motivo della fine dell'appartenenza", "del motivo della fine dell'appartenenza", "motivo della fine", "i motivi della fine dell'appartenenza")},
    "membership role": {"de": ("eine Rolle in der Partei", "der Rolle in der Partei", "Rolle in der Partei", "Rollen in Parteien"),
                        "fr": ("un rôle dans la partie", "du rôle dans la partie", "rôle dans la partie", "les rôles dans les parties"),
                        "it": ("un ruolo nella parte", "del ruolo nella parte", "ruolo nella parte", "i ruoli nelle parti")},
    "notification channel": {"de": ("einen Zustellweg", "des Zustellwegs", "Zustellweg", "Zustellwege"),
                             "fr": ("un canal de notification", "du canal de notification", "canal de notification", "les canaux de notification"),
                             "it": ("un canale di notifica", "del canale di notifica", "canale di notifica", "i canali di notifica")},
    "party": {"de": ("eine Partei", "der Partei", "Partei", "Parteien"),
              "fr": ("une partie", "de la partie", "partie", "les parties"),
              "it": ("una parte", "della parte", "parte", "le parti")},
    "party type": {"de": ("eine Parteiart", "der Parteiart", "Parteiart", "Parteiarten"),
                   "fr": ("un type de partie", "du type de partie", "type de partie", "les types de partie"),
                   "it": ("un tipo di parte", "del tipo di parte", "tipo di parte", "i tipi di parte")},
    "residence permit": {"de": ("einen Ausländerausweis", "des Ausländerausweises", "Ausländerausweis", "Ausländerausweise"),
                         "fr": ("une autorisation de séjour", "de l'autorisation de séjour", "autorisation de séjour", "les autorisations de séjour"),
                         "it": ("un permesso per stranieri", "del permesso per stranieri", "permesso per stranieri", "i permessi per stranieri")},
    "team": {"de": ("ein Team", "des Teams", "Team", "Teams"),
             "fr": ("une équipe", "de l'équipe", "équipe", "les équipes"),
             "it": ("un team", "del team", "team", "i team")},
    "termination reason": {"de": ("einen Kündigungsgrund", "des Kündigungsgrunds", "Kündigungsgrund", "Kündigungsgründe"),
                           "fr": ("un motif de résiliation", "du motif de résiliation", "motif de résiliation", "les motifs de résiliation"),
                           "it": ("un motivo della disdetta", "del motivo della disdetta", "motivo della disdetta", "i motivi della disdetta")},
    "user": {"de": ("einen Benutzer", "des Benutzers", "Benutzer", "atrion Benutzer"),
             "fr": ("un utilisateur", "de l'utilisateur", "utilisateur", "les utilisateurs atrion"),
             "it": ("un utente", "dell'utente", "utente", "gli utenti atrion")},
    "bank of the bank master": {"de": ("eine Bank des Bankenstamms", "der Bank im Bankenstamm", "Bank", "Banken des Bankenstamms"),
                                "fr": ("une banque du répertoire des banques", "de la banque dans le répertoire des banques", "banque", "les banques du répertoire des banques"),
                                "it": ("una banca dell'anagrafica bancaria", "della banca nell'anagrafica bancaria", "banca", "le banche dell'anagrafica bancaria")},
    "municipality": {"de": ("eine Gemeinde", "der Gemeinde", "Gemeinde", "Gemeinden"),
                     "fr": ("une commune", "de la commune", "commune", "les communes"),
                     "it": ("un comune", "del comune", "comune", "i comuni")},
    "postal code": {"de": ("eine Postleitzahl", "der Postleitzahl", "Postleitzahl", "Postleitzahlen"),
                    "fr": ("un numéro postal", "du numéro postal", "numéro postal", "les numéros postaux"),
                    "it": ("un numero postale", "del numero postale", "numero postale", "i numeri postali")},
    "building": {"de": ("ein Gebäude", "des Gebäudes", "Gebäude", "Gebäude"),
                 "fr": ("un bâtiment", "du bâtiment", "bâtiment", "les bâtiments"),
                 "it": ("un edificio", "dell'edificio", "edificio", "gli edifici")},
    "property": {"de": ("eine Liegenschaft", "der Liegenschaft", "Liegenschaft", "Liegenschaften"),
                 "fr": ("un immeuble", "de l'immeuble", "immeuble", "les immeubles"),
                 "it": ("un immobile", "dell'immobile", "immobile", "gli immobili")},
    "unit": {"de": ("ein Objekt", "des Objekts", "Objekt", "Objekte"),
             "fr": ("un objet", "de l'objet", "objet", "les objets"),
             "it": ("un oggetto", "dell'oggetto", "oggetto", "gli oggetti")},
    "ownership": {"de": ("ein Eigentum", "des Eigentums", "Eigentum", "Eigentumsverhältnisse"),
                  "fr": ("une propriété", "de la propriété", "propriété", "les propriétés"),
                  "it": ("una proprietà", "della proprietà", "proprietà", "le proprietà")},
    "occupancy": {"de": ("eine Belegung", "der Belegung", "Belegung", "Belegungen"),
                  "fr": ("une occupation", "de l'occupation", "occupation", "les occupations"),
                  "it": ("un'occupazione", "dell'occupazione", "occupazione", "le occupazioni")},
    "floor": {"de": ("ein Stockwerk", "des Stockwerks", "Stockwerk", "Stockwerke"),
              "fr": ("un étage", "de l'étage", "étage", "les étages"),
              "it": ("un piano", "del piano", "piano", "i piani")},
    "property type": {"de": ("eine Liegenschaftsart", "der Liegenschaftsart", "Liegenschaftsart", "Liegenschaftsarten"),
                      "fr": ("un type d'immeuble", "du type d'immeuble", "type d'immeuble", "les types d'immeuble"),
                      "it": ("un tipo di immobile", "del tipo di immobile", "tipo di immobile", "i tipi di immobile")},
    "unit type": {"de": ("eine Objektart", "der Objektart", "Objektart", "Objektarten"),
                  "fr": ("un type d'objet", "du type d'objet", "type d'objet", "les types d'objet"),
                  "it": ("un tipo di oggetto", "del tipo di oggetto", "tipo di oggetto", "i tipi di oggetto")},
    "unit usage": {"de": ("eine Nutzung", "der Nutzung", "Nutzung", "Nutzungen"),
                   "fr": ("une utilisation", "de l'utilisation", "utilisation", "les utilisations"),
                   "it": ("un uso", "dell'uso", "uso", "gli usi")},
    "vacancy reason": {"de": ("einen Leerstandsgrund", "des Leerstandsgrunds", "Leerstandsgrund", "Leerstandsgründe"),
                       "fr": ("un motif de vacance", "du motif de vacance", "motif de vacance", "les motifs de vacance"),
                       "it": ("un motivo di sfitto", "del motivo di sfitto", "motivo di sfitto", "i motivi di sfitto")},
    "relation": {"de": ("eine Beziehung", "der Beziehung", "Beziehung", "Beziehungen"),
                 "fr": ("une relation", "de la relation", "relation", "les relations"),
                 "it": ("una relazione", "della relazione", "relazione", "le relazioni")},
    "kind of relation": {"de": ("eine Beziehungsart", "der Beziehungsart", "Beziehungsart", "Beziehungsarten"),
                         "fr": ("un type de relation", "du type de relation", "type de relation", "les types de relation"),
                         "it": ("un tipo di relazione", "del tipo di relazione", "tipo di relazione", "i tipi di relazione")},
    "relation end reason": {"de": ("einen Grund für das Ende einer Beziehung", "des Grunds für das Ende einer Beziehung", "Grund des Endes", "Gründe für das Ende von Beziehungen"),
                            "fr": ("un motif de fin de relation", "du motif de fin de relation", "motif de fin", "les motifs de fin de relation"),
                            "it": ("un motivo della fine della relazione", "del motivo della fine della relazione", "motivo della fine", "i motivi della fine della relazione")},
    "form of ownership": {"de": ("eine Eigentumsform", "der Eigentumsform", "Eigentumsform", "Eigentumsformen"),
                          "fr": ("une forme de propriété", "de la forme de propriété", "forme de propriété", "les formes de propriété"),
                          "it": ("una forma di proprietà", "della forma di proprietà", "forma di proprietà", "le forme di proprietà")},
    "kind of ancillary room": {"de": ("eine Art von Nebenraum", "der Art von Nebenraum", "Art von Nebenraum", "Arten von Nebenräumen"),
                               "fr": ("un type de local annexe", "du type de local annexe", "type de local annexe", "les types de locaux annexes"),
                               "it": ("un tipo di locale accessorio", "del tipo di locale accessorio", "tipo di locale accessorio", "i tipi di locali accessori")},
    "kind of external number": {"de": ("eine Art externer Nummer", "der Art externer Nummer", "Art externer Nummer", "Arten externer Nummern"),
                                "fr": ("un type de numéro externe", "du type de numéro externe", "type de numéro externe", "les types de numéros externes"),
                                "it": ("un tipo di numero esterno", "del tipo di numero esterno", "tipo di numero esterno", "i tipi di numeri esterni")},
    "shared facility": {"de": ("eine Mitbenützung", "der Mitbenützung", "Mitbenützung", "Mitbenützungen"),
                        "fr": ("un usage commun", "de l'usage commun", "usage commun", "les usages communs"),
                        "it": ("un uso comune", "dell'uso comune", "uso comune", "gli usi comuni")},
    "kind of mortgage": {"de": ("eine Art von Hypothek", "der Art von Hypothek", "Art von Hypothek", "Arten von Hypotheken"),
                         "fr": ("un type d'hypothèque", "du type d'hypothèque", "type d'hypothèque", "les types d'hypothèques"),
                         "it": ("un tipo di ipoteca", "del tipo di ipoteca", "tipo di ipoteca", "i tipi di ipoteche")},
    "allocation key": {"de": ("einen Verteilschlüssel", "des Verteilschlüssels", "Verteilschlüssel", "Verteilschlüssel"),
                       "fr": ("une clé de répartition", "de la clé de répartition", "clé de répartition", "les clés de répartition"),
                       "it": ("una chiave di ripartizione", "della chiave di ripartizione", "chiave di ripartizione", "le chiavi di ripartizione")},
    "owner of a unit": {"de": ("einen Eigentümer eines Objekts", "des Eigentümers eines Objekts", "Eigentümer eines Objekts", "Eigentümer der Objekte"),
                        "fr": ("un propriétaire d'un objet", "du propriétaire d'un objet", "propriétaire d'un objet", "les propriétaires des objets"),
                        "it": ("un proprietario di un oggetto", "del proprietario di un oggetto", "proprietario di un oggetto", "i proprietari degli oggetti")},
    "document": {"de": ('ein Dokument', 'des Dokuments', 'Dokument', 'Dokumente'),
        "fr": ('un document', 'du document', 'document', 'les documents'),
        "it": ('un documento', 'del documento', 'documento', 'i documenti')},
    "document template": {"de": ('eine Dokumentvorlage', 'der Dokumentvorlage', 'Dokumentvorlage', 'Dokumentvorlagen'),
        "fr": ('un modèle de document', 'du modèle de document', 'modèle de document', 'les modèles de documents'),
        "it": ('un modello di documento', 'del modello di documento', 'modello di documento', 'i modelli di documenti')},
    "document type": {"de": ('eine Dokumentart', 'der Dokumentart', 'Dokumentart', 'Dokumentarten'),
        "fr": ('un type de document', 'du type de document', 'type de document', 'les types de documents'),
        "it": ('un tipo di documento', 'del tipo di documento', 'tipo di documento', 'i tipi di documento')},
    "target rent": {"de": ('einen Soll-Mietzins', 'des Soll-Mietzinses', 'Soll-Mietzins', 'Soll-Mietzinse'),
        "fr": ('un loyer théorique', 'du loyer théorique', 'loyer théorique', 'les loyers théoriques'),
        "it": ('una pigione teorica', 'della pigione teorica', 'pigione teorica', 'le pigioni teoriche')},
    "rent component": {"de": ('eine Mietzinskomponente', 'der Mietzinskomponente', 'Mietzinskomponente', 'Mietzinskomponenten'),
        "fr": ('une composante du loyer', 'de la composante du loyer', 'composante du loyer', 'les composantes du loyer'),
        "it": ('una componente della pigione', 'della componente della pigione', 'componente della pigione', 'le componenti della pigione')},
    "mortgage reference interest rate": {"de": ('einen Referenzzinssatz', 'des Referenzzinssatzes', 'Referenzzinssatz', 'Referenzzinssätze'),
        "fr": ("un taux d'intérêt de référence", "du taux d'intérêt de référence", "taux d'intérêt de référence", "les taux d'intérêt de référence"),
        "it": ('un tasso di riferimento', 'del tasso di riferimento', 'tasso di riferimento', 'i tassi di riferimento')},
    "consumer price index (LIK)": {"de": ('einen Wert des Landesindex der Konsumentenpreise', 'des Landesindex der Konsumentenpreise', 'Landesindex der Konsumentenpreise', 'Werte des Landesindex der Konsumentenpreise'),
        "fr": ("une valeur de l'indice des prix à la consommation", "de l'indice des prix à la consommation", 'indice des prix à la consommation', "les valeurs de l'indice des prix à la consommation"),
        "it": ("un valore dell'indice dei prezzi al consumo", "dell'indice dei prezzi al consumo", 'indice dei prezzi al consumo', "i valori dell'indice dei prezzi al consumo")},
    "AI provider": {"de": ('einen KI-Provider', 'des KI-Providers', 'KI-Provider', 'KI-Provider'),
        "fr": ("un fournisseur d'IA", "du fournisseur d'IA", "fournisseur d'IA", "les fournisseurs d'IA"),
        "it": ('un provider di IA', 'del provider di IA', 'provider di IA', 'i provider di IA')},
    "AI use": {"de": ('eine KI-Verwendung', 'der KI-Verwendung', 'KI-Verwendung', 'KI-Verwendungen'),
        "fr": ("une utilisation de l'IA", "de l'utilisation de l'IA", "utilisation de l'IA", "les utilisations de l'IA"),
        "it": ("un utilizzo dell'IA", "dell'utilizzo dell'IA", "utilizzo dell'IA", "gli utilizzi dell'IA")},
    "AI token usage": {"de": ('einen Eintrag des Token-Verbrauchs', 'des Eintrags des Token-Verbrauchs', 'Token-Verbrauch', 'Einträge des Token-Verbrauchs'),
        "fr": ('une entrée de la consommation de jetons', "de l'entrée de la consommation de jetons", 'consommation de jetons', 'les entrées de la consommation de jetons'),
        "it": ('una voce del consumo di token', 'della voce del consumo di token', 'consumo di token', 'le voci del consumo di token')},
    "inbox entry": {"de": ('einen Eintrag des Eingangs', 'des Eintrags des Eingangs', 'Eintrag des Eingangs', 'Einträge des Eingangs'),
        "fr": ("une entrée de l'application Entrée", "de l'entrée de l'application Entrée", "entrée de l'application Entrée", "les entrées de l'application Entrée"),
        "it": ('una voce della posta in arrivo', 'della voce della posta in arrivo', 'voce della posta in arrivo', 'le voci della posta in arrivo')},
    "inbox rule": {"de": ('eine Regel des Eingangs', 'der Regel des Eingangs', 'Regel des Eingangs', 'Regeln des Eingangs'),
        "fr": ("une règle de l'application Entrée", "de la règle de l'application Entrée", "règle de l'application Entrée", "les règles de l'application Entrée"),
        "it": ('una regola della posta in arrivo', 'della regola della posta in arrivo', 'regola della posta in arrivo', 'le regole della posta in arrivo')},
    "required document": {"de": ('ein benötigtes Dokument', 'des benötigten Dokuments', 'benötigtes Dokument', 'benötigte Dokumente'),
        "fr": ('un document requis', 'du document requis', 'document requis', 'les documents requis'),
        "it": ('un documento richiesto', 'del documento richiesto', 'documento richiesto', 'i documenti richiesti')},
}
# Mehrzahl in "Searches … by filter" → Begriff
MEHRZAHL = {
    "addresses": "address", "atrion users": "user", "contacts": "contact", "import runs": "import run",
    "management units": "management unit", "mandates": "mandate", "memberships": "membership",
    "parties": "party", "teams": "team", "master address types": "address type",
    "master bank usages": "bank account usage", "master communication types": "communication type",
    "master community types": "kind of community", "master genders": "gender", "master industries": "industry or occupation",
    "master legal forms": "legal form", "master management scopes": "kind of management",
    "master mandate states": "mandate status", "master mandate types": "mandate type",
    "master marital statuses": "marital status", "master membership end reasons": "membership end reason",
    "master membership roles": "membership role", "master notification channels": "notification channel",
    "master party types": "party type", "master residence permits": "residence permit",
    "master termination reasons": "termination reason",
    "banks": "bank of the bank master", "municipalities": "municipality", "postal codes": "postal code",
    "buildings": "building", "properties": "property", "units": "unit", "ownerships": "ownership",
    "occupancies": "occupancy", "relations": "relation", "master relation types": "kind of relation",
    "master relation end reasons": "relation end reason", "master ownership forms": "form of ownership",
    "master ancillary room types": "kind of ancillary room", "master external number kinds": "kind of external number",
    "master shared facilities": "shared facility", "master floors": "floor", "master property types": "property type",
    "master unit types": "unit type", "master unit usages": "unit usage", "master vacancy reasons": "vacancy reason",
    "master mortgage types": "kind of mortgage",
    "master allocation keys": "allocation key",
    "unit ownerships": "owner of a unit",
    "documents": "document", "document templates": "document template", "document types": "document type",
    "target rents": "target rent", "master rent components": "rent component",
    "ai providers": "AI provider", "ai uses": "AI use", "ai usages": "AI token usage",
    "document targets": "required document", "inbox entries": "inbox entry", "inbox rules": "inbox rule",
    "reference rates": "mortgage reference interest rate", "price indexes": "consumer price index (LIK)",
}
_B = "|".join(sorted((re.escape(b) for b in BEGRIFFE), key=len, reverse=True))
_M = "|".join(sorted((re.escape(b) for b in MEHRZAHL), key=len, reverse=True))

# (Muster, {Sprache: Vorlage}); in der Vorlage: {ein} {des} {name} {mehr} aus BEGRIFFE, {f} {ops} aus dem Filter
MUSTER = [
    (rf"Searches (?P<m>{_M}) by filter, free text and sort\.", {
        "de": "Sucht {mehr} nach Filter, Freitext und Sortierung.",
        "fr": "Recherche {mehr} par filtre, texte libre et tri.",
        "it": "Cerca {mehr} per filtro, testo libero e ordinamento."}),
    (r"Returns one page and a cursor for the next\.", {
        "de": "Gibt eine Seite und einen Cursor für die nächste zurück.",
        "fr": "Renvoie une page et un curseur pour la suivante.",
        "it": "Restituisce una pagina e un cursore per la successiva."}),
    (rf"Reads one (?P<b>{_B}) by its id with all fields the API shows\.", {
        "de": "Liest {ein} über die Id, mit allen Feldern, die die API zeigt.",
        "fr": "Lit {ein} par son id, avec tous les champs que l'API affiche.",
        "it": "Legge {ein} tramite il suo id, con tutti i campi che l'API mostra."}),
    (rf"Creates an? (?P<b>{_B})\.", {"de": "Legt {ein} an.", "fr": "Crée {ein}.", "it": "Crea {ein}."}),
    (r"With dry_run it only checks and returns all errors\.", {
        "de": "Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.",
        "fr": "Avec dry_run, la requête vérifie seulement et renvoie toutes les erreurs.",
        "it": "Con dry_run verifica soltanto e restituisce tutti gli errori."}),
    (rf"Changes fields of an? (?P<b>{_B})\.", {"de": "Ändert Felder {des}.", "fr": "Modifie des champs {des}.",
                                              "it": "Modifica campi {des}."}),
    (r"Fields left out stay as they are\.", {"de": "Weggelassene Felder bleiben, wie sie sind.",
                                             "fr": "Les champs omis restent inchangés.",
                                             "it": "I campi omessi restano invariati."}),
    (rf"Archives an? (?P<b>{_B})\.", {"de": "Archiviert {ein}.", "fr": "Archive {ein}.", "it": "Archivia {ein}."}),
    (r"It stays stored and can be restored; nothing is deleted\.", {
        "de": "Der Datensatz bleibt gespeichert und lässt sich wiederherstellen; nichts wird gelöscht.",
        "fr": "L'enregistrement reste stocké et peut être restauré ; rien n'est supprimé.",
        "it": "Il record resta salvato e può essere ripristinato; nulla viene eliminato."}),
    (rf"Id of the (?P<b>{_B})\.", {"de": "Id {des}.", "fr": "Id {des}.", "it": "Id {des}."}),
    (rf"Free text, searched in the name of the (?P<b>{_B})\.", {
        "de": "Freitext, gesucht im Namen {des}.", "fr": "Texte libre, recherché dans le nom {des}.",
        "it": "Testo libero, cercato nel nome {des}."}),
    (rf"The (?P<b>{_B}) entries found\.", {"de": "Die gefundenen Einträge ({name}).",
                                          "fr": "Les entrées trouvées ({name}).", "it": "Le voci trovate ({name})."}),
    (r"Filter on (?P<f>\w+); other operators as filter\[\w+\]\[<operator>\]: (?P<ops>[^.]*?)\. "
     r"Several values for 'in' separated by commas\.", {
        "de": "Filter auf {f}; weitere Operatoren als filter[{f}][<Operator>]: {ops}. Mehrere Werte für in durch Kommas getrennt.",
        "fr": "Filtre sur {f} ; autres opérateurs sous la forme filter[{f}][<opérateur>] : {ops}. Plusieurs valeurs pour in séparées par des virgules.",
        "it": "Filtro su {f}; altri operatori come filter[{f}][<operatore>]: {ops}. Più valori per in separati da virgole."}),
]
MUSTER = [(re.compile(m), v) for m, v in MUSTER]

from api_texte_einzel import EINZEL  # noqa: E402  (die einzeln übersetzten Sätze)
from api_texte_felder import FELDER  # noqa: E402  (Feldbezeichnungen aus den po-Dateien)


def _satz(satz, code):
    if satz in EINZEL:
        return EINZEL[satz][code]
    for muster, vorlage in MUSTER:
        m = muster.fullmatch(satz)
        if m:
            g = m.groupdict()
            b = g.get("b") or MEHRZAHL.get(g.get("m"))
            werte = dict(zip(("ein", "des", "name", "mehr"), BEGRIFFE[b][code])) if b else {}
            return vorlage[code].format(f=g.get("f", ""), ops=g.get("ops", ""), **werte)
    if satz in FELDER:
        return FELDER[satz][code]
    return None


def uebersetzen(text, code, fehlend=None):
    """Text in der Sprache code; Englisch bleibt Englisch. Fehlt eine Übersetzung, kommt der
    englische Text zurück und landet in fehlend."""
    if not text or code == "en":
        return text
    ganz = _satz(text, code)
    if ganz is not None:
        return ganz
    # Mehrere Sätze: Satz für Satz
    saetze = re.split(r"(?<=\.) (?=[A-Z])", text)
    if len(saetze) > 1:
        teile = [_satz(s, code) for s in saetze]
        if all(t is not None for t in teile):
            return " ".join(teile)
    if fehlend is not None:
        fehlend.add(text)
    return text
