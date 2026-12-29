---
description: "atrion API-Referenz: Import. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Import

Der Import einer Instanz mit Anfang und Ende und Sammelaufrufe mit bis zu 500 Operationen, zum Beispiel für die Übernahme aus einem Vorsystem, auch als Probelauf.

<div class="atrion-karten" markdown>
[**import_run_search** `GET /import_runs` Sucht Importläufe nach Filter, Freitext und Sortierung.](import_run_search.md)
[**import_run_current** `POST /import_runs/current` Ob diese Instanz schon durch einen Import gefüllt wurde und durch welchen.](import_run_current.md)
[**import_run_start** `POST /import_runs/start` Meldet den Import dieser Instanz vor dem ersten Datensatz an.](import_run_start.md)
[**import_run_read** `GET /import_runs/{id}` Liest einen Import über die Id, mit allen Feldern, die die API zeigt.](import_run_read.md)
[**import_run_finish** `POST /import_runs/{id}/finish` Schliesst den Import nach dem letzten Datensatz ab, mit der Anzahl erstellter Datensätze.](import_run_finish.md)
[**batch** `POST /batch` Bis zu 500 Operationen ausführen](batch.md)
</div>
