# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~16,983 words - fits in a single context window. You may not need a graph.

## Summary
- 513 nodes · 1173 edges · 35 communities (14 shown, 21 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 39 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Codice di test_adapters, test_validation
- Codice di base, torchvision_detector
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
- Codice di bdd100k
- Codice di errors, result_set
- Codice di coco
- Codice di cityscapes, __init__

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 47 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 27 edges
4. `DetectorAdapter` - 17 edges
5. `DatasetAdapter` - 16 edges
6. `Detection` - 15 edges
7. `Sample` - 15 edges
8. `ReteFinta` - 15 edges
9. `load_image()` - 14 edges
10. `RunMetadata` - 14 edges

## Surprising Connections (you probably didn't know these)
- `cmap_bdd()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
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

## Communities (35 total, 21 thin omitted)

### Community 0 - "Codice di test_adapters, test_validation"
Cohesion: 0.06
Nodes (60): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco() (+52 more)

### Community 1 - "Codice di base, torchvision_detector"
Cohesion: 0.05
Nodes (8): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, coco_categories(), TorchvisionDetector, UltralyticsDetector

### Community 2 - "Codice di test_detectors, torchvision_detector"
Cohesion: 0.06
Nodes (37): build_model(), test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto (+29 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (18): UnmappedClassError, test_bdd100k_etichette_vere(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_homeobjects_copre_tutte_le_classi(), cmap() (+10 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.09
Nodes (18): meta(), metadati(), righe_esempio(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide() (+10 more)

### Community 5 - "Codice di validation"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 8 - "Codice di records, test_records"
Cohesion: 0.15
Nodes (7): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "Codice di cityscapes, class_map"
Cohesion: 0.18
Nodes (3): CityscapesFormatAdapter, FoggyCityscapesAdapter, ClassMap

### Community 11 - "Codice di records, result_set"
Cohesion: 0.22
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 12 - "Codice di result_set, records"
Cohesion: 0.18
Nodes (3): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8()

### Community 15 - "Codice di records, result_set"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 16 - "Codice di bdd100k"
Cohesion: 0.20
Nodes (3): Bdd100kAdapter, boxes_from_bdd_label(), _check_values()

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di cityscapes, class_map` to `Codice di test_adapters, test_validation`, `Codice di base, torchvision_detector`, `Codice di test_detectors, torchvision_detector`, `Codice di test_class_map, class_map`, `Codice di base, bdd100k`, `Codice di yolo`, `Codice di bdd100k`, `Codice di coco`?**
  _High betweenness centrality (0.157) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_adapters, test_validation` be split into smaller, more focused modules?**
  _Cohesion score 0.06227106227106227 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Codice di errors, result_set` to `Codice di base, torchvision_detector`, `Codice di validation`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di records, test_records`, `Codice di jsonl, errors`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di yolo`, `Codice di records, result_set`, `Codice di bdd100k`, `Codice di coco`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di base, torchvision_detector` be split into smaller, more focused modules?**
  _Cohesion score 0.05129561078794289 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di result_set, records` to `Codice di test_records, test_result_set`, `Codice di validation`, `Codice di jsonl, errors`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di records, result_set`, `Codice di errors, result_set`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._