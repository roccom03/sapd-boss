# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~11,469 words - fits in a single context window. You may not need a graph.

## Summary
- 374 nodes · 795 edges · 31 communities (9 shown, 22 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 25 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Errori e record dello schema
- Test delle reti di rilevamento
- Import del pacchetto schema
- Tabella delle classi e test
- Validazione JSON Schema
- Lettura e scrittura JSON Lines
- Test di validazione
- Metadati di esecuzione
- Controlli di immagini e pesi
- Interfaccia DetectorAdapter
- ClassMap usata dalle reti
- Costruzione modelli torchvision
- Errore classe non mappata
- Adattatore Ultralytics
- Adattatore torchvision

## God Nodes (most connected - your core abstractions)
1. `SchemaValidationError` - 38 edges
2. `ResultSet` - 27 edges
3. `ClassMap` - 24 edges
4. `DetectorAdapter` - 17 edges
5. `ReteFinta` - 15 edges
6. `RunMetadata` - 14 edges
7. `validate_record()` - 14 edges
8. `Detection` - 13 edges
9. `MetricResult` - 12 edges
10. `iter_records()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `cmap()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_class_map.py → src/boss_bench/data/class_map.py
- `_carica()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/data/class_map.py
- `cmap()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/data/class_map.py
- `_carica()` --references--> `DetectorAdapter`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/domain/detectors/base.py
- `ReteFinta` --inherits--> `DetectorAdapter`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/domain/detectors/base.py

## Import Cycles
- None detected.

## Communities (31 total, 22 thin omitted)

### Community 0 - "Errori e record dello schema"
Cohesion: 0.06
Nodes (16): SchemaValidationError, _check_keys(), condition_label(), Detection, _is_int(), _is_number(), MetricResult, normalize_perturbations() (+8 more)

### Community 1 - "Test delle reti di rilevamento"
Cohesion: 0.08
Nodes (32): bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights() (+24 more)

### Community 2 - "Import del pacchetto schema"
Cohesion: 0.11
Nodes (9): iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), RunMetadata, _Prediction, meta(), metadati() (+1 more)

### Community 3 - "Tabella delle classi e test"
Cohesion: 0.11
Nodes (11): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_cartella_mancante(), test_from_directory_chiavi_errate(), test_from_directory_senza_file(), test_from_directory_source_diverso_dal_file() (+3 more)

### Community 4 - "Validazione JSON Schema"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 5 - "Lettura e scrittura JSON Lines"
Cohesion: 0.12
Nodes (12): dumps_record(), checked(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_esempio_valido_si_rilegge_identico() (+4 more)

### Community 6 - "Test di validazione"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 7 - "Metadati di esecuzione"
Cohesion: 0.12
Nodes (11): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante() (+3 more)

### Community 8 - "Controlli di immagini e pesi"
Cohesion: 0.18
Nodes (4): check_image(), check_weights(), sha256_of(), WeightsError

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SchemaValidationError` connect `Errori e record dello schema` to `Controlli di immagini e pesi`, `Import del pacchetto schema`, `Validazione JSON Schema`, `Lettura e scrittura JSON Lines`?**
  _High betweenness centrality (0.142) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Errori e record dello schema` be split into smaller, more focused modules?**
  _Cohesion score 0.05594679186228482 - nodes in this community are weakly interconnected._
- **Why does `ClassMap` connect `ClassMap usata dalle reti` to `Test delle reti di rilevamento`, `Tabella delle classi e test`, `Controlli di immagini e pesi`, `Interfaccia DetectorAdapter`, `Costruzione modelli torchvision`, `Errore classe non mappata`, `Adattatore Ultralytics`, `Adattatore torchvision`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ResultSet` (e.g. with `SchemaValidationError` and `Detection`) actually correct?**
  _`ResultSet` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Test delle reti di rilevamento` be split into smaller, more focused modules?**
  _Cohesion score 0.07756813417190776 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Errori e record dello schema` to `Import del pacchetto schema`, `Validazione JSON Schema`, `Lettura e scrittura JSON Lines`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._