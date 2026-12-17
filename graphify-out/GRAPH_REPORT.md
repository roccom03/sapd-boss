# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~7,193 words - fits in a single context window. You may not need a graph.

## Summary
- 215 nodes · 456 edges · 27 communities (9 shown, 18 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Errori di validazione
- Import del pacchetto schema
- Metriche e ResultSet
- Test di ResultSet e validazione
- Validazione JSON Schema
- Fixture dei test
- Detection, Sample e test
- Metadati di esecuzione
- Lettura e scrittura JSON Lines

## God Nodes (most connected - your core abstractions)
1. `SchemaValidationError` - 36 edges
2. `ResultSet` - 27 edges
3. `RunMetadata` - 14 edges
4. `validate_record()` - 14 edges
5. `MetricResult` - 12 edges
6. `iter_records()` - 11 edges
7. `Detection` - 11 edges
8. `normalize_perturbations()` - 11 edges
9. `write_records()` - 10 edges
10. `_require_text()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `test_esempio_valido_si_rilegge_identico()` --calls--> `dumps_record()`  [INFERRED]
  tests/unit/schema/test_result_set.py → src/boss_bench/schema/jsonl.py
- `meta()` --references--> `RunMetadata`  [EXTRACTED]
  tests/unit/schema/conftest.py → src/boss_bench/schema/records.py
- `metadati()` --references--> `RunMetadata`  [EXTRACTED]
  tests/unit/schema/conftest.py → src/boss_bench/schema/records.py
- `_insieme()` --references--> `ResultSet`  [EXTRACTED]
  tests/unit/schema/test_result_set.py → src/boss_bench/schema/result_set.py
- `write_records()` --uses--> `SchemaValidationError`  [INFERRED]
  src/boss_bench/schema/jsonl.py → src/boss_bench/schema/errors.py

## Import Cycles
- None detected.

## Communities (27 total, 18 thin omitted)

### Community 0 - "Errori di validazione"
Cohesion: 0.10
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), Sample (+1 more)

### Community 1 - "Import del pacchetto schema"
Cohesion: 0.13
Nodes (8): iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), condition_label(), Detection, perturbations_to_list(), _Prediction

### Community 2 - "Metriche e ResultSet"
Cohesion: 0.12
Nodes (4): MetricResult, _check_latency(), _Metric, ResultSet

### Community 3 - "Test di ResultSet e validazione"
Cohesion: 0.14
Nodes (17): test_add_prediction_argomenti_non_validi(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante() (+9 more)

### Community 4 - "Validazione JSON Schema"
Cohesion: 0.14
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 5 - "Fixture dei test"
Cohesion: 0.17
Nodes (9): meta(), metadati(), righe_esempio(), _insieme(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni() (+1 more)

### Community 6 - "Detection, Sample e test"
Cohesion: 0.18
Nodes (9): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_non_valido(), test_sample_non_valido() (+1 more)

### Community 7 - "Metadati di esecuzione"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 8 - "Lettura e scrittura JSON Lines"
Cohesion: 0.20
Nodes (3): dumps_record(), checked(), test_esempio_valido_si_rilegge_identico()

## Knowledge Gaps
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SchemaValidationError` connect `Errori di validazione` to `Import del pacchetto schema`, `Metriche e ResultSet`, `Validazione JSON Schema`, `Metadati di esecuzione`, `Lettura e scrittura JSON Lines`?**
  _High betweenness centrality (0.170) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Errori di validazione` be split into smaller, more focused modules?**
  _Cohesion score 0.1010752688172043 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Metriche e ResultSet` to `Errori di validazione`, `Import del pacchetto schema`, `Validazione JSON Schema`, `Fixture dei test`, `Metadati di esecuzione`, `Lettura e scrittura JSON Lines`?**
  _High betweenness centrality (0.156) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ResultSet` (e.g. with `SchemaValidationError` and `Detection`) actually correct?**
  _`ResultSet` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Import del pacchetto schema` be split into smaller, more focused modules?**
  _Cohesion score 0.1310344827586207 - nodes in this community are weakly interconnected._
- **Why does `RunMetadata` connect `Metadati di esecuzione` to `Errori di validazione`, `Import del pacchetto schema`, `Metriche e ResultSet`, `Fixture dei test`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._