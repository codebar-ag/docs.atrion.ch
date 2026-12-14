# Fiktive Demodaten für die Screenshot-Datenbank (zum Beispiel odoo_atrion_docs).
#
# Läuft in der Odoo-Shell gegen eine eigene Datenbank, nie gegen die produktive Instanz:
#   ATRION_PASSWORD=… odoo-bin shell -c <odoo.conf> -d odoo_atrion_docs --no-http < scripts/seed_docs_db.py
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

# atrion-Daten (nur wenn das Modul atrion installiert ist): Verwaltungen, Teams (mit atrion_permissions),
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
    # Jutta und Max bewirtschaften die Verwaltungen (mit atrion_permissions)
    for user, einheit in [(admin, "ZH"), (leute["Jutta Musterfrau"], "ZH"), (leute["Eva Schneider"], "BE")]:
        if "user_ids" in einheiten[einheit]._fields:
            einheiten[einheit].user_ids = [(4, user.id)]
    # Teams (mit atrion_permissions): wer ein Mandat betreut
    teams = {}
    if "atrion.team" in env:
        Team = env["atrion.team"].with_context(active_test=False)
        for code, name, einheit, verantwortlich, sachbearbeitung, telefon in [
                ("ZH-S", "Team Zürich Stadt", "ZH", admin, leute["Jutta Musterfrau"], "+41 44 000 10 10"),
                ("ZH-L", "Team Zürichsee", "STW", leute["Jutta Musterfrau"], admin, "+41 44 000 10 20"),
                ("BE-M", "Team Bern", "BE", leute["Eva Schneider"], leute["Eva Schneider"], "+41 31 000 10 30")]:
            team = Team.search([("code", "=", code)], limit=1) or Team.create({
                "code": code, "name": name, "responsible_user_id": verantwortlich.id,
                "clerk_user_id": sachbearbeitung.id, "member_ids": [(6, 0, (verantwortlich | sachbearbeitung).ids)],
                "phone": telefon, "email": f"{code.lower()}@project-atrion.example.ch",
                "management_unit_ids": [(6, 0, einheiten[einheit].ids)]})
            teams[code] = team
    # Rechte: Max ist atrion Administrator, Jutta atrion User
    leute["Jutta Musterfrau"].group_ids = [(4, env.ref("atrion.group_user").id)]
    # Max sieht im Audit auch Konfiguration, Integritätsprüfung und Export
    admin.group_ids = [(4, env.ref("audit_trail.group_audit_admin").id)]

    Partner = env["res.partner"].with_context(active_test=False)

    def kontakt(name, **werte):
        rec = Partner.search([("name", "=", name), ("atrion_managed", "=", True)], limit=1)
        if rec:
            return rec
        werte.setdefault("lang", LANG)
        return Partner.create({"name": name, "atrion_managed": True, "country_id": env.ref("base.ch").id, **werte})

    def person(vorname, nachname, geschlecht, strasse, nr, plz, ort, **werte):
        return kontakt(f"{vorname} {nachname}", atrion_first_name=vorname, atrion_last_name=nachname,
                       atrion_gender_id=env.ref(f"atrion.master_gender_{geschlecht}").id,
                       street_name=strasse, street_number=nr, zip=plz, city=ort, **werte)

    ruth = person("Ruth", "Beispiel", "female", "Seestrasse", "12", "8002", "Zürich", email="ruth.beispiel@example.ch", phone="+41 44 000 01 01")
    peter = person("Peter", "Beispiel", "male", "Seestrasse", "12", "8002", "Zürich", email="peter.beispiel@example.ch")
    lea = person("Lea", "Muster", "female", "Bahnhofstrasse", "5", "3011", "Bern", email="lea.muster@example.ch")
    marco = person("Marco", "Bianchi", "male", "Via Example", "3", "6900", "Lugano", lang="it_IT")
    sophie = person("Sophie", "Exemple", "female", "Rue de l'Exemple", "8", "1003", "Lausanne", lang="fr_CH")
    firma_ag = kontakt("Muster Immobilien AG", is_company=True, street_name="Industriestrasse", street_number="40",
                       zip="8005", city="Zürich", email="info@muster-immobilien.example.ch",
                       atrion_legal_form_id=env.ref("atrion.master_legal_form_ag").id)
    pk = kontakt("Pensionskasse Beispiel", is_company=True, street_name="Postgasse", street_number="1",
                 zip="3011", city="Bern", atrion_legal_form_id=env.ref("atrion.master_legal_form_foundation").id)
    stweg = kontakt("STWEG Sonnenhalde", is_company=True, street_name="Sonnenhalde", street_number="7",
                    zip="8800", city="Thalwil", atrion_legal_form_id=env.ref("atrion.master_legal_form_other").id)
    anlagen = kontakt("Beispiel Anlagen AG", is_company=True, street_name="Limmatquai", street_number="20",
                      zip="8001", city="Zürich", atrion_legal_form_id=env.ref("atrion.master_legal_form_ag").id)
    kontakt("Hauswartung Frei GmbH", is_company=True, street_name="Werkstrasse", street_number="2", zip="4051", city="Basel",
            atrion_legal_form_id=env.ref("atrion.master_legal_form_gmbh").id)

    Party = env["atrion.party"].with_context(active_test=False)
    if not Party.search([("member_ids", "in", ruth.ids)], limit=1):
        op("party.create", {"type": "community", "subtype": "couple", "members": [
            {"contact_id": ruth.id, "role": "co_owner", "share": 0.5, "date_start": "2019-04-01"},
            {"contact_id": peter.id, "role": "co_owner", "share": 0.5, "date_start": "2019-04-01"}]})
    ehepaar = Party.search([("member_ids", "in", ruth.ids)], limit=1)
    if not ehepaar.partner_id.street:
        ehepaar.partner_id.write({"street_name": "Seestrasse", "street_number": "12", "zip": "8002", "city": "Zürich"})
    if not Party.search([("member_ids", "in", lea.ids)], limit=1):
        op("party.create", {"type": "community", "subtype": "heirs", "members": [
            {"contact_id": lea.id, "role": "heir", "share": 0.5, "date_start": "2024-02-01"},
            {"contact_id": marco.id, "role": "heir", "share": 0.25, "date_start": "2024-02-01"},
            {"contact_id": sophie.id, "role": "heir", "share": 0.25, "date_start": "2024-02-01"}]})

    Mandat = env["atrion.mandate"].with_context(active_test=False)

    def mandat(nummer, typ, eigentum, einheit, team, start, status="active", ende=None, grund=None):
        rec = Mandat.search([("number", "=", nummer)], limit=1)
        if rec:
            return rec
        owner = {"party": {"id": eigentum.id}} if eigentum._name == "atrion.party" else {"contact": {"id": eigentum.id}}
        rec = Mandat.browse(op("mandate.create", {"number": nummer, "type": typ, "date_start": start,
                                                 "management_unit": einheiten[einheit].id,
                                                 "legal_owner": owner})["id"])
        if team in teams and "team_id" in rec._fields:
            rec.team_id = teams[team]
        if status in ("active", "terminated", "archived"):
            op("mandate.activate", {"id": rec.id})
        if status in ("terminated", "archived"):
            op("mandate.terminate", {"id": rec.id, "termination_date": str(ende - timedelta(days=90)),
                                     "date_end": str(ende), "termination_reason": grund})
        return rec

    mandat("1001", "rental", firma_ag, "ZH", "ZH-S", "2015-01-01")
    mandat("1002", "rental", pk, "BE", "BE-M", "2018-07-01")
    mandat("2001", "condominium", stweg, "STW", "ZH-L", "2020-01-01")
    mandat("1003", "rental", ehepaar, "ZH", "ZH-S", "2021-10-01")
    mandat("1004", "rental", anlagen, "ZH", "ZH-S", "2016-04-01", status="terminated",
           ende=heute + timedelta(days=60), grund="sale")
    mandat("1005", "rental", lea, "BE", "BE-M", str(heute), status="draft")

# Kein Lizenzhinweis «Diese Datenbank läuft ab» auf den Bildern
ICP = env["ir.config_parameter"].sudo()
ICP.set_str("database.expiration_date", "2099-12-31 00:00:00")
ICP.set_str("database.expiration_reason", "renewal")

env.cr.commit()
print(f"Demodaten ok: {FIRMA}, Max Mustermann + {len(leute)} Personen")
