# Fiktive Demodaten für die Screenshot-Datenbank (zum Beispiel odoo_atrion_docs).
#
# Läuft in der Odoo-Shell gegen eine eigene Datenbank, nie gegen die produktive Instanz:
#   python scripts/demo_db.py aufbauen   (spielt es in odoo-update ein, mit der Rolle odoo)
#
# Das Passwort für Max Mustermann (Login wie in ATRION_LOGIN, Standard "admin") und
# jutta.musterfrau@example.ch kommt nur aus der Umgebung. Das Skript lässt sich mehrfach ausführen
# und setzt Zwei-Faktor, Passkeys und Geräteliste der Demopersonen zurück.
import os

from odoo.tools.binary import BinaryBytes
from odoo.tools.misc import file_path

E = os.environ
LANG, TZ = "de_CH", "Europe/Zurich"
FIRMA = "Project atrion GmbH"

for code in ("de_CH", "en_GB", "fr_CH", "it_IT"):
    env["res.lang"]._activate_and_install_lang(code)
env["ir.default"].set("res.partner", "lang", LANG)  # neue Kontakte auf Deutsch, wie in der Instanz

# Firma mit atrion-Branding
chf = env.ref("base.CHF")
chf.active = True
firma = env.ref("base.main_company")
werte = {"name": FIRMA, "country_id": env.ref("base.ch").id, "currency_id": chf.id,
         "primary_color": "#0B1F3A", "secondary_color": "#FF7A1A"}
try:
    with open(file_path("atrion_theme/static/img/logo.png"), "rb") as f:
        werte["logo"] = BinaryBytes(f.read(), "logo.png")
except FileNotFoundError:
    pass
firma.write(werte)
firma.partner_id.write({"lang": LANG, "tz": TZ})

# Hauptperson: Max Mustermann (Administrator, meldet sich für die Aufnahmen an)
admin = env.ref("base.user_admin")
admin.write({
    "name": "Max Mustermann",
    "active": True,
    "login": E.get("ATRION_LOGIN", "admin"),
    "email": "max.mustermann@example.ch",
    "password": E["ATRION_PASSWORD"],
    "lang": LANG,
    "tz": TZ,
    "signature": f"<p>Max Mustermann<br/>{FIRMA}</p>",
})
admin.partner_id.write({"phone": "+41 44 000 00 01", "function": "Geschäftsführer"})

# Weitere fiktive Personen; Jutta Musterfrau ist das Beispiel in Formular, Suche und Chatter
Users = env["res.users"].with_context(no_reset_password=True)
LEUTE = [
    ("Jutta Musterfrau", "Bewirtschafterin", "Zürich"),
    ("Claudia Meier", "Buchhalterin", "Bern"),
    ("David Frei", "Hauswart", "Basel"),
    ("Eva Schneider", "Bewirtschafterin", "Luzern"),
    ("Fabio Rossi", "Assistent", "Winterthur"),
    ("Gabriela Huber", "Revisorin", "St. Gallen"),
    ("Hans Brunner", "Bewirtschafter", "Zug"),
    ("Irene Weber", "Buchhalterin", "Aarau"),  # archiviert, für den Filter «Inaktive Benutzer»
]
leute = {}
for i, (name, funktion, ort) in enumerate(LEUTE):
    mail = name.lower().replace(" ", ".") + "@example.ch"
    u = Users.with_context(active_test=False).search([("login", "=", mail)]) or Users.create(
        {"name": name, "login": mail, "email": mail, "lang": LANG, "tz": TZ})
    u.partner_id.write({"function": funktion, "phone": f"+41 44 000 00 {i + 10}", "city": ort,
                        "country_id": env.ref("base.ch").id})
    u.active = name != "Irene Weber"
    leute[name] = u
    # gilt als bereits angemeldet, damit keine «ausstehende Einladung» erscheint
    if not env["res.users.log"].search_count([("create_uid", "=", u.id)]):
        env["res.users.log"].with_user(u).sudo().create({})

# Jutta meldet sich für die Seiten zur Zwei-Faktor-Anmeldung selbst an (gleiches Passwort).
# Rolle «User» statt «Light», damit sie nach der Anmeldung Apps sieht.
leute["Jutta Musterfrau"].write({"password": E["ATRION_PASSWORD"],
                                 "group_ids": [(4, env.ref("base.group_user_regular").id)]})

# Keine Einführungstouren von Odoo: ihr Zeiger läge auf den Bildern der Startseite
env["res.users"].with_context(active_test=False).search([("tour_enabled", "=", True)]).write({"tour_enabled": False})

# Zwei-Faktor und Passkeys zurücksetzen, damit jeder Lauf gleich beginnt
ids = tuple([admin.id] + [u.id for u in leute.values()])
env.cr.execute("UPDATE res_users SET totp_secret = NULL WHERE id IN %s", [ids])
if "auth_totp.device" in env:
    env["auth_totp.device"].sudo().search([("user_id", "in", list(ids))]).unlink()
if "auth.passkey.key" in env:
    env["auth.passkey.key"].sudo().search([("create_uid", "in", list(ids))]).unlink()
env["res.device.log"].sudo().search([("user_id", "in", list(ids))]).unlink()

# Alte Demonamen aus früheren Läufen entfernen
alt = Users.with_context(active_test=False).search([("login", "in", ["beat.keller@example.ch", "anna.muster@example.ch"])])
alt.write({"active": False})

# Unterhaltungen im Dialog
kanal = env.ref("mail.channel_all_employees")
if not kanal.message_ids.filtered(lambda m: "Seestrasse 12" in (m.body or "")):
    for u, text in [(leute["Jutta Musterfrau"], "Guten Morgen zusammen. Die Wohnungsabnahme an der Seestrasse 12 ist auf Freitag 10 Uhr verschoben."),
                    (leute["Claudia Meier"], "Danke Jutta. Ich nehme das Protokoll mit."),
                    (admin, "Perfekt. Eva, bitte die Schlüsselübergabe vorbereiten.")]:
        kanal.with_user(u).sudo().message_post(body=text, message_type="comment",
                                              subtype_xmlid="mail.mt_comment", author_id=u.partner_id.id)
chat = env["discuss.channel"].with_user(leute["Eva Schneider"])._get_or_create_chat(partners_to=admin.partner_id.ids)
if not chat.message_ids:
    chat.with_user(leute["Eva Schneider"]).message_post(
        body="Hallo Max, die Nebenkostenabrechnung ist bereit zur Durchsicht.",
        message_type="comment", subtype_xmlid="mail.mt_comment")

# atrion-Daten (nur wenn das Modul atrion installiert ist): Verwaltungen, Teams,
# Kontakte, Parteien und Mandate in allen Status. Alles fiktiv; ein zweiter Lauf legt nichts doppelt an.
if "atrion.mandate" in env:
    from datetime import date, timedelta
    op = env["atrion.operation"].execute
    heute = date.today()

    def wert(modell, code, name):
        rec = env[modell].with_context(active_test=False).search([("code", "=", code)], limit=1)
        return rec or env[modell].create({"code": code, "name": name})

    einheiten = {c: wert("atrion.management.unit", c, n) for c, n in
                 [("ZH", "Bewirtschaftung Zürich"), ("BE", "Bewirtschaftung Bern"), ("STW", "Stockwerkeigentum")]}
    # Teams: wer die Mandate einer Verwaltung betreut und sieht
    teams = {}
    if "atrion.team" in env:
        Team = env["atrion.team"].with_context(active_test=False)
        jutta, eva, claudia, david, fabio = (leute[n] for n in ("Jutta Musterfrau", "Eva Schneider", "Claudia Meier", "David Frei", "Fabio Rossi"))
        for code, name, einheit, telefon, mitglieder in [
                ("ZH-S", "Team Zürich Stadt", "ZH", "+41 44 000 10 10",
                 [(admin, "responsible"), (jutta, "clerk"), (claudia, "accounting"), (david, "technical")]),
                ("ZH-L", "Team Zürichsee", "STW", "+41 44 000 10 20", [(jutta, "responsible"), (admin, "clerk"), (claudia, "accounting")]),
                ("BE-M", "Team Bern", "BE", "+41 31 000 10 30", [(eva, "responsible"), (fabio, "assistant")])]:
            team = Team.search([("code", "=", code)], limit=1) or Team.create({
                "code": code, "name": name,
                "phone": telefon, "email": f"{code.lower()}@project-atrion.example.ch",
                "management_unit_ids": [(6, 0, einheiten[einheit].ids)]})
            for user, rolle in mitglieder:
                if user not in team.user_ids:
                    env["atrion.team.member"].create({"team_id": team.id, "user_id": user.id,
                                                      "role_id": env.ref(f"atrion_base.master_team_role_{rolle}").id})
            teams[code] = team
    # Rechte: Max ist atrion Administrator, die Mitglieder der Teams sind atrion User
    admin.group_ids = [(4, env.ref("atrion_base.group_admin").id)]
    for name in ("Jutta Musterfrau", "Eva Schneider", "Claudia Meier", "David Frei", "Fabio Rossi"):
        leute[name].group_ids = [(4, env.ref("atrion_base.group_user").id)]
    # Max sieht im Audit auch Konfiguration, Integritätsprüfung und Export
    admin.group_ids = [(4, env.ref("audit_trail.group_audit_admin").id)]

    # Orte der Adressen: Ohne sie meldet jedes Formular «Die Postleitzahl … ist nicht im amtlichen Verzeichnis»
    schweiz = env.ref("base.ch")
    for plz, ort, kanton in [("1003", "Lausanne", "VD"), ("3011", "Bern", "BE"), ("4051", "Basel", "BS"), ("4057", "Basel", "BS"),
                             ("6900", "Lugano", "TI"), ("8000", "Zürich", "ZH"), ("8001", "Zürich", "ZH"),
                             ("8002", "Zürich", "ZH"), ("8004", "Zürich", "ZH"), ("8005", "Zürich", "ZH"), ("8800", "Thalwil", "ZH")]:
        if not env["res.city"].search_count([("country_id", "=", schweiz.id), ("zipcode", "=", plz)]):
            env["res.city"].create({"name": ort, "zipcode": plz, "country_id": schweiz.id, "state_id": env["res.country.state"].search(
                [("country_id", "=", schweiz.id), ("code", "=", kanton)], limit=1).id})

    Partner = env["res.partner"].with_context(active_test=False)

    def kontakt(name, **werte):
        rec = Partner.search([("name", "=", name), ("atrion_managed", "=", True)], limit=1)
        if rec:
            return rec
        werte.setdefault("lang", LANG)
        return Partner.create({"name": name, "atrion_managed": True, "country_id": env.ref("base.ch").id, **werte})

    def person(vorname, nachname, geschlecht, strasse, nr, plz, ort, **werte):
        return kontakt(f"{vorname} {nachname}", l10n_ch_first_name=vorname, l10n_ch_last_name=nachname,
                       l10n_ch_gender_id=env.ref(f"l10n_ch_person.gender_{geschlecht}").id,
                       street_name=strasse, street_number=nr, zip=plz, city=ort, **werte)

    ruth = person("Ruth", "Beispiel", "female", "Seestrasse", "12", "8002", "Zürich", email="ruth.beispiel@example.ch", phone="+41 44 000 01 01")
    peter = person("Peter", "Beispiel", "male", "Seestrasse", "12", "8002", "Zürich", email="peter.beispiel@example.ch")
    lea = person("Lea", "Muster", "female", "Bahnhofstrasse", "5", "3011", "Bern", email="lea.muster@example.ch")
    marco = person("Marco", "Bianchi", "male", "Via Example", "3", "6900", "Lugano", lang="it_IT")
    sophie = person("Sophie", "Exemple", "female", "Rue de l'Exemple", "8", "1003", "Lausanne", lang="fr_CH")
    firma_ag = kontakt("Muster Immobilien AG", is_company=True, street_name="Industriestrasse", street_number="40",
                       zip="8005", city="Zürich", email="info@muster-immobilien.example.ch",
                       l10n_ch_legal_form_id=env.ref("l10n_ch_company.legal_form_ag").id)
    pk = kontakt("Pensionskasse Beispiel", is_company=True, street_name="Postgasse", street_number="1",
                 zip="3011", city="Bern", l10n_ch_legal_form_id=env.ref("l10n_ch_company.legal_form_foundation").id)
    stweg = kontakt("STWEG Sonnenhalde", is_company=True, street_name="Sonnenhalde", street_number="7",
                    zip="8800", city="Thalwil", l10n_ch_legal_form_id=env.ref("l10n_ch_company.legal_form_other").id)
    anlagen = kontakt("Beispiel Anlagen AG", is_company=True, street_name="Limmatquai", street_number="20",
                      zip="8001", city="Zürich", l10n_ch_legal_form_id=env.ref("l10n_ch_company.legal_form_ag").id)
    kontakt("Hauswartung Frei GmbH", is_company=True, street_name="Werkstrasse", street_number="2", zip="4051", city="Basel",
            l10n_ch_legal_form_id=env.ref("l10n_ch_company.legal_form_gmbh").id)

    Party = env["atrion.party"].with_context(active_test=False)
    if not Party.search([("member_ids", "in", ruth.ids)], limit=1):
        op("party.create", {"type": "community", "community_type": "couple", "members": [
            {"contact": ruth.atrion_uuid, "role": "co_owner", "date_start": "2019-04-01"},
            {"contact": peter.atrion_uuid, "role": "co_owner", "date_start": "2019-04-01"}]})
    ehepaar = Party.search([("member_ids", "in", ruth.ids)], limit=1)
    if not ehepaar.partner_id.street:
        ehepaar.partner_id.write({"street_name": "Seestrasse", "street_number": "12", "zip": "8002", "city": "Zürich"})
    if not Party.search([("member_ids", "in", lea.ids)], limit=1):
        op("party.create", {"type": "community", "community_type": "heirs", "members": [
            {"contact": lea.atrion_uuid, "role": "heir", "date_start": "2024-02-01"},
            {"contact": marco.atrion_uuid, "role": "heir", "date_start": "2024-02-01"},
            {"contact": sophie.atrion_uuid, "role": "heir", "date_start": "2024-02-01"}]})

    Mandat = env["atrion.mandate"].with_context(active_test=False)

    def mandat(nummer, typ, eigentum, einheit, team, start, status="active", ende=None, grund=None):
        rec = Mandat.search([("number", "=", nummer)], limit=1)
        if rec:
            return rec
        owner = {"party": {"id": eigentum.atrion_uuid}} if eigentum._name == "atrion.party" else {"contact": {"id": eigentum.atrion_uuid}}
        uuid = op("mandate.create", {"number": nummer, "type": typ, "date_start": start,
                                     "management_unit": einheiten[einheit].id, "legal_owner": owner})["id"]
        rec = Mandat.search([("atrion_uuid", "=", uuid)])
        if team in teams:
            rec.team_ids = teams[team]
        if status in ("active", "terminated", "archived"):
            op("mandate.activate", {"id": rec.atrion_uuid})
        if status in ("terminated", "archived"):
            op("mandate.terminate", {"id": rec.atrion_uuid, "termination_date": str(ende - timedelta(days=90)),
                                     "date_end": str(ende), "termination_reason": grund})
        return rec

    m1001 = mandat("1001", "rental", firma_ag, "ZH", "ZH-S", "2015-01-01")
    m1002 = mandat("1002", "rental", pk, "BE", "BE-M", "2018-07-01")
    m2001 = mandat("2001", "condominium", stweg, "STW", "ZH-L", "2020-01-01")
    m1003 = mandat("1003", "rental", ehepaar, "ZH", "ZH-S", "2021-10-01")
    mandat("1004", "rental", anlagen, "ZH", "ZH-S", "2016-04-01", status="terminated",
           ende=heute + timedelta(days=60), grund="sale")
    mandat("1005", "rental", lea, "BE", "BE-M", str(heute), status="draft")

    # Liegenschaften mit ihren Objekten, für die Übersicht (Dialog eines Mandats)
    if "atrion.property" in env:
        Liegenschaft = env["atrion.property"].with_context(active_test=False)

        # Nettomiete und Nebenkosten je Objektart, ohne die Wohnungen
        MIETZINSE = {"studio": (980, 130), "office": (2400, 320), "retail": (3100, 380), "house": (3400, 350)}

        def liegenschaft(mandat_rec, nummer, typ, strasse, nr, plz, ort, objekte):
            if Liegenschaft.search_count([("number", "=", nummer)]):
                return
            rec = op("property.create", {"mandate": mandat_rec.atrion_uuid, "number": nummer, "type": typ,
                                         "street": strasse, "house_number": nr, "zip": plz, "city": ort,
                                         "date_start": str(mandat_rec.date_start)})
            # jedes Objekt kommt mit seinem Soll-Mietzins; im Stockwerkeigentum braucht es keinen
            wohnungen = iter([(1850, 240), (2320, 290), (1490, 190)] * 4)
            for objekt in objekte:
                angaben = {"property": rec["id"], "type": objekt}
                if mandat_rec.mandate_type_id.code != "condominium":
                    netto, nebenkosten = next(wohnungen) if objekt == "apartment" else MIETZINSE.get(objekt, (160, 0))
                    angaben["target_rent"] = [{"component": "net", "amount": netto}] + (
                        [{"component": "advance_heating_ancillary", "amount": nebenkosten}] if nebenkosten else [])
                    angaben["target_rent_start"] = max("2026-01-01", str(mandat_rec.date_start))
                op("unit.create", angaben)

        liegenschaft(m1001, "101", "residential", "Seestrasse", "12", "8002", "Zürich",
                     ["apartment", "apartment", "apartment", "studio", "garage_space", "garage_space"])
        liegenschaft(m1001, "102", "commercial", "Industriestrasse", "40", "8005", "Zürich", ["office", "office", "retail"])
        liegenschaft(m1001, "103", "parking", "Industriestrasse", "42", "8005", "Zürich",
                     ["garage_space", "garage_space", "garage_space", "garage_space"])
        liegenschaft(m1002, "201", "mixed", "Bahnhofstrasse", "5", "3011", "Bern", ["apartment", "apartment", "retail"])
        liegenschaft(m2001, "301", "residential", "Sonnenhalde", "7", "8800", "Thalwil",
                     ["apartment", "apartment", "apartment", "apartment", "garage_space"])
        liegenschaft(m1003, "401", "residential", "Seestrasse", "14", "8002", "Zürich", ["house"])

        # Stockwerkeigentum: Geschosse, Wertquoten und wem die Objekte gehören, mit Anteilen als Bruch
        stwe = env["atrion.unit"].search([("property_id.number", "=", "301")], order="id")
        for objekt, etage, quote in zip(stwe, ("eg", "og1", "og1", "og2", "ug1"), (230, 240, 250, 260, 20)):
            objekt.write({"floor_id": env.ref(f"atrion_master_data.master_floor_{etage}").id, "value_quota": quote})
        if not env["atrion.unit.ownership"].search_count([]):
            for nummer, eigentuemer in (("1", [(anlagen, 1, 1)]), ("2", [(sophie, 1, 2), (marco, 1, 2)]),
                                        ("5", [(anlagen, 1, 3), (sophie, 2, 3)])):
                objekt = env["atrion.unit"].search([("property_id.number", "=", "301"), ("number", "=", nummer)])
                for kontakt_rec, zaehler, nenner in eigentuemer:
                    op("unit_ownership.create", {"unit": objekt.atrion_uuid, "owner": {"contact": {"id": kontakt_rec.atrion_uuid}},
                                                 "share": {"numerator": zaehler, "denominator": nenner}, "date_start": "2020-01-01"})

    # Zimmer und Flächen der Liegenschaft 101, für die Mietzinsliste und erzeugte Dokumente
    if "atrion.unit" in env:
        for objekt, (zimmer, flaeche) in zip(env["atrion.unit"].search([("property_id.number", "=", "101")], order="id"),
                                             [(3.5, 82), (4.5, 104), (2.5, 61), (1, 34)]):
            objekt.write({"rooms": zimmer, "area_m2": flaeche})

    # Briefkopf der Verwaltung und ein hinzugefügtes Dokument, für die Seiten zu den Dokumenten
    if "atrion.document.template" in env:
        einheiten["ZH"].write({
            "letterhead_sender": "Project atrion GmbH\nBewirtschaftung Zürich\nMusterstrasse 1\n8000 Zürich",
            "letterhead_footer": "Project atrion GmbH · Musterstrasse 1 · 8000 Zürich · info@project-atrion.example.ch",
            "letterhead_place": "Zürich"})

    # Eingang: eine abgelegte Police, eine Kündigung ohne bestätigten Mieter und ein Rapport mit zwei möglichen Wohnungen.
    # Was sonst ein KI-Provider antwortet, steht hier; so braucht die Demodatenbank keinen.
    if "atrion.inbox.entry" in env and not env["atrion.inbox.entry"].search_count([]):
        from unittest.mock import patch

        from odoo.addons.atrion_inbox.measure.render import sheet
        from odoo.addons.atrion_inbox.models.atrion_inbox_recognition import FACTS

        admin.group_ids = [(4, env.ref("atrion_inbox.group_inbox").id)]
        provider = env["atrion.ai.provider"].create({"name": "KI-Provider Beispiel", "kind": "compatible", "url": "https://ki.example.ch/v1",
                                                     "chat_model": "modell-gross", "ocr_model": "modell-ocr", "personal_data_allowed": True})
        env.ref("atrion_ai.cron_check_providers").active = False  # es gibt ihn nicht: er bleibt «erreichbar»
        provider.status = "reachable"
        env.ref("atrion_inbox.use_documents").provider_id = provider
        wohnungen = env["atrion.unit"].search([("property_id.number", "=", "101"), ("unit_type_id.code", "=", "apartment")], order="id")
        for wohnung, etage, lage in zip(wohnungen, ("og1", "og2", "og2"), ("links", "links", "rechts")):
            wohnung.write({"floor_id": env.ref(f"atrion_master_data.master_floor_{etage}").id, "position": lage})
        nina = person("Nina", "Mustermieterin", "female", "Seestrasse", "12", "8002", "Zürich", email="nina.mustermieterin@example.ch")
        env["atrion.party"]._atrion_for_contact(nina)
        env["atrion.inbox.rule"]._atrion_complete()
        env["atrion.inbox.rule"].search([("document_type_id.code", "=", "insurance")]).filing = "auto"
        ort = "Seestrasse 12, 8002 Zürich"
        papiere = {
            "Police 2027.pdf": (
                f"Helvia Beispielversicherung AG\nPostfach, 4002 Basel\n\nGebäudeversicherung, Police Nr. 44 812 007\n\n"
                f"Versichertes Gebäude: {ort}\nAusgestellt am 10.12.2026\nVersichert bis 31.12.2027\n\n"
                "Versicherte Gefahren: Feuer, Elementar, Wasser\nJahresprämie: CHF 3’214.50",
                {"document_type": ("insurance", "Gebäudeversicherung"), "address": (ort, ort), "date": ("2026-12-10", "10.12.2026"),
                 "valid_until": ("2027-12-31", "31.12.2027"), "sender": ("Helvia Beispielversicherung AG",) * 2}),
            "Kündigung.pdf": (
                f"Nina Mustermieterin\n{ort}\n\nProject atrion GmbH\nMusterstrasse 1\n8000 Zürich\n\nZürich, 14.12.2026\n\n"
                "Kündigung des Mietvertrags\n\nGuten Tag\n\nHiermit kündige ich den Mietvertrag für die Wohnung 2. OG links auf den "
                "31.03.2027.\nBitte bestätigen Sie mir den Empfang.\n\nFreundliche Grüsse\nNina Mustermieterin",
                {"document_type": ("termination", "Kündigung des Mietvertrags"), "address": (ort, ort), "tenant": ("Nina Mustermieterin",) * 2,
                 "unit": ("Wohnung 2. OG links",) * 2, "date": ("2026-12-14", "14.12.2026"), "valid_until": ("2027-03-31", "31.03.2027")}),
            "Rapport 4036.pdf": (
                f"Sanitär Tropfen GmbH\nWerkstrasse 9, 8050 Zürich\n\nArbeitsrapport 4036\n\nDatum: 16.12.2026\nOrt: {ort}\nWohnung 2. OG\n\n"
                "Mischer in der Küche ersetzt, Dichtung geprüft.\nArbeitszeit: 1.5 Stunden",
                {"document_type": ("work_report", "Arbeitsrapport"), "address": (ort, ort), "unit": ("Wohnung 2. OG",) * 2,
                 "date": ("2026-12-16", "16.12.2026"), "sender": ("Sanitär Tropfen GmbH",) * 2}),
        }
        for name, (text, angaben) in papiere.items():
            antwort = {fakt: dict(zip(("value", "quote"), angaben.get(fakt, ("", "")))) for fakt in FACTS}
            eingang = env["atrion.inbox.entry"]._atrion_add(name, sheet(text))
            with patch.object(type(env["atrion.ai.use"]), "_atrion_ask", return_value=(antwort, "Demo")):
                while eingang.state == "processing":
                    eingang._atrion_do_step()

# Einstellungen: ein Wert der Instanz und der eigene Wert eines Mandats. Neue Mandate und Liegenschaften zählen nach denen oben weiter
if "atrion.setting" in env:
    einstellung = env["atrion.setting"]._atrion_by_key
    einstellung("numbering.next_mandate")._atrion_set(3001)
    einstellung("numbering.next_property")._atrion_set(501)
    einstellung("privacy.policy_url")._atrion_set("https://www.project-atrion.example.ch/datenschutz")
    einstellung("privacy.policy_url")._atrion_set("https://www.pk-beispiel.example.ch/datenschutz", m1002)

# KI: Preise, die Aufrufe des laufenden Jahres und Monatsbelege, damit die Übersicht etwas zeigt. Alles erfunden.
if "atrion.ai.price" in env and not env["atrion.ai.price"].search_count([]):
    import calendar
    import datetime
    import random

    zufall = random.Random(7)
    heute = datetime.date.today()
    # im ersten Quartal auch das Vorjahr, sonst gäbe es noch keinen Monatsbeleg
    monate = [(jahr, monat) for jahr in range(heute.year - (heute.month < 4), heute.year + 1) for monat in range(1, 13)
              if (jahr, monat) <= (heute.year, heute.month)]
    provider = env["atrion.ai.provider"].search([("name", "=", "KI-Provider Beispiel")], limit=1)
    env["atrion.setting"]._atrion_by_key("ai.markup_percent")._atrion_set(20)
    preis = {"provider_id": provider.id, "date_start": f"{monate[0][0]}-01-01", "currency": "USD", "chf_rate": 0.8}
    env["atrion.ai.price"].create([
        {**preis, "model": "modell-gross", "input_price": 4, "cache_read_price": 0.4, "cache_write_price": 5, "output_price": 16},
        {**preis, "model": "modell-klein", "input_price": 0.5, "cache_read_price": 0.05, "output_price": 2},
        {**preis, "model": "modell-ocr", "page_price": 3}])
    dokumente, lesen = env.ref("atrion_inbox.use_documents"), env.ref("atrion_inbox.use_reading")
    importer = env.ref("atrion_ai.use_import_assist")
    aufrufe = []
    for jahr, monat in monate:
        tage = heute.day - 1 if (jahr, monat) == monate[-1] else calendar.monthrange(jahr, monat)[1]
        for tag in range(1, tage + 1):
            werktag = datetime.date(jahr, monat, tag).weekday() < 5
            for _ in range(round((8 if werktag else 1) * (0.3 + monat / 12) * (0.6 + zufall.random() * 0.8))):
                basis = {"called_at": datetime.datetime(jahr, monat, tag, 6 + zufall.randrange(11), zufall.randrange(60)),
                         "provider_id": provider.id, "duration_ms": 1500 + zufall.randrange(7000)}
                if zufall.random() < 0.65:
                    aufrufe.append({**basis, "use_id": lesen.id, "model": "modell-ocr", "source": "inbox", "user_id": 1,
                                    "pages": 1 + zufall.randrange(6)})
                    aufrufe.append({**basis, "use_id": dokumente.id, "model": "modell-gross", "source": "inbox", "user_id": 1,
                                    "input_tokens": 5200 + zufall.randrange(9000), "cache_read_tokens": 1800,
                                    "output_tokens": 700 + zufall.randrange(1500)})
                else:
                    fehler = zufall.random() < 0.03
                    aufrufe.append({**basis, "use_id": importer.id, "model": "modell-klein", "source": "importer", "user_id": admin.id,
                                    "status": "error" if fehler else "ok", "error": "HTTP 503" if fehler else False,
                                    "input_tokens": 0 if fehler else 2400 + zufall.randrange(4000),
                                    "output_tokens": 0 if fehler else 300 + zufall.randrange(700)})
    env["atrion.ai.usage"].search([]).unlink()
    env["atrion.ai.usage"].create(aufrufe)
    for jahr, monat in monate[:-2]:
        env["atrion.ai.closing"].with_context(lang="de_CH")._atrion_close(datetime.date(jahr, monat, 1))

# Kai mit der kleinen Wissensdatei der Tests von core, nie mit der echten: für die Bilder von Fragefeld, Quellen und
# Konfiguration. Gefragt wird nichts, darum gibt es auch kein Bild einer Antwort
if "atrion.kai" in env:
    import sys
    import types

    # nur die eine Datei: Die Pakete der Tests brauchen Bibliotheken, die es auf dem Server nicht gibt
    kai_tests = types.ModuleType("odoo.addons.atrion_kai.tests")
    kai_tests.__path__ = [os.path.dirname(file_path("atrion_kai/tests/common.py"))]
    ki_tests = types.ModuleType("odoo.addons.atrion_ai.tests.common")
    ki_tests.AiData = object
    sys.modules.update({"odoo.addons.atrion_kai.tests": kai_tests, "odoo.addons.atrion_ai.tests": types.ModuleType("odoo.addons.atrion_ai.tests"),
                        "odoo.addons.atrion_ai.tests.common": ki_tests})
    from odoo.addons.atrion_kai.tests.common import NAMES, knowledge_file

    kai = env["atrion.kai"]._atrion_kai()
    kai._atrion_drop_parts()
    kai._atrion_add_part(knowledge_file(os.environ["ATRION_KAI_KEY"], NAMES))
    kai._atrion_replace()
    kai._atrion_confirm_file()
    kai._atrion_use().provider_id = env["atrion.ai.provider"].search([("name", "=", "KI-Provider Beispiel")], limit=1)
    kai.web = False
    kai.canton = "ZH"

# Kein Lizenzhinweis «Diese Datenbank läuft ab» auf den Bildern
ICP = env["ir.config_parameter"].sudo()
ICP.set_str("database.expiration_date", "2099-12-31 00:00:00")
ICP.set_str("database.expiration_reason", "renewal")

env.cr.commit()
print(f"Demodaten ok: {FIRMA}, Max Mustermann + {len(leute)} Personen")
