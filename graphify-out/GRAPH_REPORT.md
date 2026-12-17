# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~14,146 words - fits in a single context window. You may not need a graph.

## Summary
- 451 nodes · 1000 edges · 30 communities (9 shown, 21 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 33 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Codice di records, result_set
- Codice di test_detectors, test_validation
- Codice di yolo, base
- Codice di test_class_map, class_map
- Codice di test_records, test_result_set
- Codice di test_adapters, test_validation
- Codice di validation
- Codice di jsonl, result_set
- Codice di torchvision_detector
- Codice di ultralytics_detector, base
- Codice di base, __init__
- Codice di base
- Codice di base, ultralytics_detector
- Codice di torchvision_detector

## God Nodes (most connected - your core abstractions)
1. `SchemaValidationError` - 42 edges
2. `ClassMap` - 37 edges
3. `ResultSet` - 27 edges
4. `DetectorAdapter` - 17 edges
5. `Detection` - 15 edges
6. `ReteFinta` - 15 edges
7. `RunMetadata` - 14 edges
8. `validate_record()` - 14 edges
9. `DatasetAdapter` - 12 edges
10. `MetricResult` - 12 edges

## Surprising Connections (you probably didn't know these)
- `cmap_coco()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_yolo()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_class_map.py → src/boss_bench/data/class_map.py
- `_carica()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/data/class_map.py
- `cmap()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/data/class_map.py

## Import Cycles
- None detected.

## Communities (30 total, 21 thin omitted)

### Community 0 - "Codice di records, result_set"
Cohesion: 0.05
Nodes (19): SchemaValidationError, _check_keys(), condition_label(), Detection, _is_int(), _is_number(), MetricResult, normalize_perturbations() (+11 more)

### Community 1 - "Codice di test_detectors, test_validation"
Cohesion: 0.06
Nodes (45): bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights() (+37 more)

### Community 2 - "Codice di yolo, base"
Cohesion: 0.07
Nodes (6): DatasetAdapter, load_image(), CocoAdapter, HomeObjectsAdapter, YoloFormatAdapter, ClassMap

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (14): UnmappedClassError, test_homeobjects_vero(), test_tabella_homeobjects_copre_tutte_le_classi(), cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_cartella_mancante() (+6 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.08
Nodes (21): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+13 more)

### Community 5 - "Codice di test_adapters, test_validation"
Cohesion: 0.12
Nodes (26): _adattatore_coco(), _adattatore_yolo(), cmap_coco(), cmap_yolo(), _coco(), _immagine(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti() (+18 more)

### Community 6 - "Codice di validation"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 7 - "Codice di jsonl, result_set"
Cohesion: 0.14
Nodes (8): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "Codice di base, __init__"
Cohesion: 0.24
Nodes (3): check_weights(), sha256_of(), WeightsError

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di yolo, base` to `Codice di test_detectors, test_validation`, `Codice di test_class_map, class_map`, `Codice di test_adapters, test_validation`, `Codice di torchvision_detector`, `Codice di ultralytics_detector, base`, `Codice di base, ultralytics_detector`, `Codice di torchvision_detector`?**
  _High betweenness centrality (0.140) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di records, result_set` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Codice di records, result_set` to `Codice di yolo, base`, `Codice di validation`, `Codice di jsonl, result_set`, `Codice di base`, `Codice di base, ultralytics_detector`?**
  _High betweenness centrality (0.139) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `CocoAdapter`) actually correct?**
  _`ClassMap` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_detectors, test_validation` be split into smaller, more focused modules?**
  _Cohesion score 0.05516475379489078 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di records, result_set` to `Codice di test_records, test_result_set`, `Codice di validation`, `Codice di jsonl, result_set`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._