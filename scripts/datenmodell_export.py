"""Abzug des atrion-Datenmodells als JSON, für scripts/gen_datenmodell.py.

Läuft in der odoo shell einer Instanz mit allen atrion-Modulen und schreibt JSON auf stdout:
    docker exec -i core-docs-odoo-1 odoo shell -d odoo_atrion_docs --no-http --log-level=warn \
        < scripts/datenmodell_export.py > docs/entwickler/datenmodell.json
Enthalten sind alle Modelle atrion.* und l10n_ch.* (auch die Register aus l10n_ch_locality und l10n_ch_bank_master)
und von Odoo-Modellen nur die Felder, die eines dieser Module hinzufügt.
Bezeichnung, Hilfe und Modellname stehen in jeder Sprache der Doku (de, en, fr, it), aus den Übersetzungen der Module.
"""
import json

EIGENE = ('atrion', 'atrion_base', 'atrion_master_data', 'atrion_parties', 'atrion_mandates', 'atrion_properties', 'atrion_contracts', 'atrion_lease_forms', 'atrion_documents', 'atrion_inbox', 'atrion_privacy', 'l10n_ch_rent_index',
          'atrion_quality', 'atrion_api', 'atrion_ai', 'atrion_precheck', 'atrion_feedback', 'partner_company_manual',
          'l10n_ch_person', 'l10n_ch_company', 'l10n_ch_address', 'l10n_ch_locality', 'l10n_ch_bank_master',
          'l10n_ch_register', 'l10n_ch_zefix', 'l10n_ch_gwr')
ODOO_MIT_FELDERN = ('res.partner', 'res.partner.bank', 'res.partner.industry', 'res.company', 'res.users', 'res.country',
                    'res.country.state', 'res.city')


SPRACHEN = {'de': 'de_CH', 'en': 'en_US', 'fr': 'fr_CH', 'it': 'it_IT'}


def je_sprache(datensatz, feld):
    return {code: (datensatz.with_context(lang=lang)[feld] or '').strip() for code, lang in SPRACHEN.items()}


def eigen(module):
    return any(m.strip() in EIGENE for m in (module or '').split(','))


aus = {}
for model in env['ir.model'].search([], order='model'):
    name = model.model
    if not (name.startswith(('atrion.', 'l10n_ch.')) or name in ODOO_MIT_FELDERN):
        continue
    Model = env.get(name)
    if Model is None or Model._transient:
        continue
    felder = []
    for f in model.field_id.sorted('name'):
        if f.name in ('id', 'display_name', 'create_uid', 'create_date', 'write_uid', 'write_date', '__last_update'):
            continue
        feld = Model._fields.get(f.name)
        if feld is None or getattr(feld, '_module', None) not in EIGENE:
            continue  # Felder aus Odoo (auch geerbte wie mail.thread) weglassen
        felder.append({
            'name': f.name, 'typ': f.ttype, 'ziel': f.relation or '', 'pflicht': bool(f.required),
            'label': je_sprache(f, 'field_description'), 'hilfe': je_sprache(f, 'help'),
            'gespeichert': bool(f.store),
        })
    aus[name] = {
        'beschreibung': je_sprache(model, 'name'),
        'modul': ', '.join(sorted({m.strip() for m in (model.modules or '').split(',') if m.strip()})),
        'abstrakt': bool(Model._abstract), 'transient': bool(Model._transient),
        'erbt': sorted({p._name for p in type(Model).__bases__ if getattr(p, '_name', None) and p._name != name}),
        'felder': felder,
    }
print('@@JSON@@' + json.dumps(aus, ensure_ascii=False, sort_keys=True))
