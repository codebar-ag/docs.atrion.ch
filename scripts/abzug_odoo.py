"""Datenmodell und API-Beschreibung aus dem laufenden Code, für scripts/abzug.py.

Läuft in der odoo shell einer Datenbank mit allen Modulen von core.atrion.ch und schreibt eine Zeile
«@@ABZUG@@{…}» auf stdout. Welche Module zu atrion gehören, sagt ihr Ordner: Es gibt keine Liste von Hand.
Enthalten sind alle Modelle atrion.* und l10n_ch.* und von Odoo-Modellen nur die Felder, die eines dieser
Module hinzufügt. Bezeichnung, Hilfe und Modellname stehen in jeder Sprache der Doku.
"""
import json

from odoo.modules.module import get_module_path

from odoo.addons.atrion_api.tools import openapi

ORDNER = ('/mnt/extra-addons/', '/mnt/vendor/')
SPRACHEN = {'de': 'de_CH', 'en': 'en_US', 'fr': 'fr_CH', 'it': 'it_IT'}
NICHT = ('id', 'display_name', 'create_uid', 'create_date', 'write_uid', 'write_date', '__last_update')

env = env(user=1, context={'lang': 'en_US'})  # noqa: F821  (env gibt es in der odoo shell)
installiert = env['ir.module.module'].search([('state', '=', 'installed')])
# Technischer Name -> wovon das Modul laut Manifest abhängt
eigene = {modul.name: sorted(modul.dependencies_id.mapped('name')) for modul in installiert
          if (get_module_path(modul.name) or '').startswith(ORDNER)}


def je_sprache(datensatz, feld):
    return {code: (datensatz.with_context(lang=lang)[feld] or '').strip() for code, lang in SPRACHEN.items()}


def felder(model, Model):
    for f in model.field_id.sorted('name'):
        feld = Model._fields.get(f.name)
        # Felder aus Odoo (auch geerbte wie mail.thread) weglassen
        if f.name in NICHT or feld is None or getattr(feld, '_module', None) not in eigene:
            continue
        yield {'name': f.name, 'typ': f.ttype, 'ziel': f.relation or '', 'pflicht': bool(f.required),
               'label': je_sprache(f, 'field_description'), 'hilfe': je_sprache(f, 'help'),
               'gespeichert': bool(f.store)}


modelle = {}
for model in env['ir.model'].search([], order='model'):
    name, Model = model.model, env.get(model.model)
    if Model is None or Model._transient:
        continue
    eigenes = name.startswith(('atrion.', 'l10n_ch.'))
    liste = list(felder(model, Model))
    if not eigenes and (Model._abstract or not liste or not name.startswith(('res.', 'documents.'))):
        continue
    modelle[name] = {
        'beschreibung': je_sprache(model, 'name'),
        'modul': ', '.join(sorted({m.strip() for m in (model.modules or '').split(',') if m.strip()} & eigene.keys())),
        'abstrakt': bool(Model._abstract),
        'erbt': sorted({p._name for p in type(Model).__bases__
                        if getattr(p, '_name', None) and p._name not in (name, 'base')}),
        'felder': liste,
    }
print('@@ABZUG@@' + json.dumps({'module': eigene, 'modelle': modelle, 'openapi': openapi.document(env)},
                               ensure_ascii=False, sort_keys=True))
