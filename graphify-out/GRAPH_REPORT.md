# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 42 files · ~19,515 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 553 nodes · 1273 edges · 43 communities (14 shown, 29 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 36 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a3dd3f32`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Codice di test_adapters, test_validation
- UltralyticsDetector
- Codice di test_detectors, torchvision_detector
- Codice di test_class_map, class_map
- Codice di test_records, test_result_set
- Codice di validation
- Codice di result_set, records
- Codice di base, bdd100k
- Codice di records, test_records
- Codice di jsonl, errors
- Codice di cityscapes, class_map
- Codice di records, result_set
- Codice di result_set, records
- Codice di base, bdd100k
- Codice di yolo
- Codice di records, result_set
- adapters/__init__.py
- torchvision_detector.py
- Codice di coco
- adapters/__init__.py
- detectors/__init__.py
- check_image
- detectors/base.py
- TorchvisionDetector
- test_validation.py
- SchemaValidationError
- Bdd100kAdapter

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 50 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 27 edges
4. `DatasetAdapter` - 18 edges
5. `DetectorAdapter` - 17 edges
6. `Sample` - 16 edges
7. `load_image()` - 16 edges
8. `Detection` - 15 edges
9. `ReteFinta` - 15 edges
10. `RunMetadata` - 14 edges

## Surprising Connections (you probably didn't know these)
- `cmap_coco()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_yolo()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_cityscapes()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_bdd()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_exdark()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py

## Import Cycles
- None detected.

## Communities (43 total, 29 thin omitted)

### Community 0 - "Codice di test_adapters, test_validation"
Cohesion: 0.06
Nodes (61): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco() (+53 more)

### Community 2 - "Codice di test_detectors, torchvision_detector"
Cohesion: 0.06
Nodes (42): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta (+34 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.13
Nodes (12): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 5 - "Codice di validation"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 8 - "Codice di records, test_records"
Cohesion: 0.17
Nodes (7): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 11 - "Codice di records, result_set"
Cohesion: 0.22
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 12 - "Codice di result_set, records"
Cohesion: 0.18
Nodes (3): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8()

### Community 15 - "Codice di records, result_set"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 16 - "adapters/__init__.py"
Cohesion: 0.11
Nodes (8): boxes_from_bdd_label(), _check_values(), boxes_from_instance_ids(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 35 - "detectors/__init__.py"
Cohesion: 0.24
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 39 - "test_validation.py"
Cohesion: 0.14
Nodes (13): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+5 more)

## Knowledge Gaps
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di cityscapes, class_map` to `Codice di test_adapters, test_validation`, `UltralyticsDetector`, `Codice di test_detectors, torchvision_detector`, `Codice di test_class_map, class_map`, `detectors/base.py`, `TorchvisionDetector`, `Codice di base, bdd100k`, `Bdd100kAdapter`, `Codice di yolo`, `adapters/__init__.py`, `torchvision_detector.py`, `Codice di coco`, `adapters/__init__.py`?**
  _High betweenness centrality (0.164) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_adapters, test_validation` be split into smaller, more focused modules?**
  _Cohesion score 0.05974124809741248 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `check_image`, `detectors/base.py`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di records, test_records`, `Codice di jsonl, errors`, `Codice di validation`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di yolo`, `Codice di records, result_set`, `adapters/__init__.py`, `Codice di coco`?**
  _High betweenness centrality (0.122) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_detectors, torchvision_detector` be split into smaller, more focused modules?**
  _Cohesion score 0.05714285714285714 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di result_set, records` to `Codice di test_records, test_result_set`, `Codice di validation`, `Codice di jsonl, errors`, `SchemaValidationError`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di records, result_set`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._