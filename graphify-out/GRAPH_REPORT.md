# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~15,315 words - fits in a single context window. You may not need a graph.

## Summary
- 479 nodes · 1078 edges · 36 communities (12 shown, 24 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 36 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Codice di cityscapes, yolo
- Codice di test_detectors
- Codice di test_adapters
- Codice di test_class_map, class_map
- Codice di test_validation, jsonl
- Codice di test_records, test_result_set
- Codice di validation, result_set
- Codice di result_set, records
- Codice di records
- Codice di records, result_set
- Codice di torchvision_detector
- Codice di ultralytics_detector, base
- Codice di result_set, records
- Codice di records, result_set
- Codice di base, __init__
- Codice di errors, result_set
- Codice di base
- Codice di base, ultralytics_detector
- Codice di torchvision_detector
- Codice di records, result_set

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 43 edges
2. `SchemaValidationError` - 42 edges
3. `ResultSet` - 27 edges
4. `DetectorAdapter` - 17 edges
5. `Detection` - 15 edges
6. `ReteFinta` - 15 edges
7. `DatasetAdapter` - 14 edges
8. `RunMetadata` - 14 edges
9. `validate_record()` - 14 edges
10. `Sample` - 13 edges

## Surprising Connections (you probably didn't know these)
- `test_esempio_valido_si_rilegge_identico()` --calls--> `dumps_record()`  [INFERRED]
  tests/unit/schema/test_result_set.py → src/boss_bench/schema/jsonl.py
- `cmap_cityscapes()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_coco()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_yolo()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_class_map.py → src/boss_bench/data/class_map.py

## Import Cycles
- None detected.

## Communities (36 total, 24 thin omitted)

### Community 0 - "Codice di cityscapes, yolo"
Cohesion: 0.06
Nodes (10): DatasetAdapter, load_image(), boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter, CocoAdapter, HomeObjectsAdapter, YoloFormatAdapter (+2 more)

### Community 1 - "Codice di test_detectors"
Cohesion: 0.07
Nodes (32): bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights() (+24 more)

### Community 2 - "Codice di test_adapters"
Cohesion: 0.10
Nodes (35): _adattatore_coco(), _adattatore_yolo(), _cityscapes(), cmap_cityscapes(), cmap_coco(), cmap_yolo(), _coco(), _immagine() (+27 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (15): UnmappedClassError, test_homeobjects_vero(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_homeobjects_copre_tutte_le_classi(), cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory() (+7 more)

### Community 4 - "Codice di test_validation, jsonl"
Cohesion: 0.09
Nodes (19): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _metti(), _modifica(), _scrivi() (+11 more)

### Community 5 - "Codice di test_records, test_result_set"
Cohesion: 0.08
Nodes (21): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+13 more)

### Community 6 - "Codice di validation, result_set"
Cohesion: 0.12
Nodes (11): checked(), _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate() (+3 more)

### Community 7 - "Codice di result_set, records"
Cohesion: 0.16
Nodes (3): MetricResult, _Metric, ResultSet

### Community 8 - "Codice di records"
Cohesion: 0.18
Nodes (6): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text()

### Community 12 - "Codice di result_set, records"
Cohesion: 0.20
Nodes (3): perturbations_to_list(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 13 - "Codice di records, result_set"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 14 - "Codice di base, __init__"
Cohesion: 0.24
Nodes (3): check_weights(), sha256_of(), WeightsError

## Knowledge Gaps
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di cityscapes, yolo` to `Codice di test_detectors`, `Codice di test_adapters`, `Codice di test_class_map, class_map`, `Codice di torchvision_detector`, `Codice di ultralytics_detector, base`, `Codice di base, ultralytics_detector`, `Codice di torchvision_detector`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di cityscapes, yolo` be split into smaller, more focused modules?**
  _Cohesion score 0.0554954954954955 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Codice di errors, result_set` to `Codice di cityscapes, yolo`, `Codice di test_validation, jsonl`, `Codice di validation, result_set`, `Codice di result_set, records`, `Codice di records`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di records, result_set`, `Codice di base`, `Codice di base, ultralytics_detector`, `Codice di records, result_set`?**
  _High betweenness centrality (0.129) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_detectors` be split into smaller, more focused modules?**
  _Cohesion score 0.07402031930333818 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di result_set, records` to `Codice di test_records, test_result_set`, `Codice di validation, result_set`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di records, result_set`, `Codice di errors, result_set`, `Codice di records, result_set`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._