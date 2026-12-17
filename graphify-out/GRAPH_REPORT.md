# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 41 files · ~17,093 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 518 nodes · 1173 edges · 41 communities (10 shown, 31 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 35 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ce010cd6`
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
- Codice di bdd100k
- torchvision_detector.py
- Codice di coco
- adapters/__init__.py
- detectors/__init__.py
- check_image
- detectors/base.py
- TorchvisionDetector
- UnmappedClassError

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 47 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 27 edges
4. `DetectorAdapter` - 17 edges
5. `DatasetAdapter` - 16 edges
6. `Detection` - 15 edges
7. `ReteFinta` - 15 edges
8. `Sample` - 15 edges
9. `RunMetadata` - 14 edges
10. `load_image()` - 14 edges

## Surprising Connections (you probably didn't know these)
- `cmap_coco()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_yolo()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_cityscapes()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `cmap_bdd()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_adapters.py → src/boss_bench/data/class_map.py
- `_carica()` --references--> `DetectorAdapter`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/domain/detectors/base.py

## Import Cycles
- None detected.

## Communities (41 total, 31 thin omitted)

### Community 0 - "Codice di test_adapters, test_validation"
Cohesion: 0.07
Nodes (48): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco() (+40 more)

### Community 2 - "Codice di test_detectors, torchvision_detector"
Cohesion: 0.06
Nodes (43): bus(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento() (+35 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (21): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_homeobjects_copre_tutte_le_classi(), cmap() (+13 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.08
Nodes (22): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+14 more)

### Community 5 - "Codice di validation"
Cohesion: 0.14
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.11
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 8 - "Codice di records, test_records"
Cohesion: 0.13
Nodes (8): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.24
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 11 - "Codice di records, result_set"
Cohesion: 0.25
Nodes (3): Detection, _check_latency(), _Prediction

### Community 35 - "detectors/__init__.py"
Cohesion: 0.24
Nodes (3): check_weights(), sha256_of(), WeightsError

## Knowledge Gaps
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di cityscapes, class_map` to `Codice di test_adapters, test_validation`, `UltralyticsDetector`, `Codice di test_detectors, torchvision_detector`, `Codice di test_class_map, class_map`, `detectors/base.py`, `TorchvisionDetector`, `Codice di base, bdd100k`, `UnmappedClassError`, `Codice di base, bdd100k`, `Codice di yolo`, `Codice di bdd100k`, `torchvision_detector.py`, `Codice di coco`, `adapters/__init__.py`?**
  _High betweenness centrality (0.173) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_adapters, test_validation` be split into smaller, more focused modules?**
  _Cohesion score 0.07071887784921099 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Codice di records, test_records` to `check_image`, `detectors/base.py`, `Codice di validation`, `Codice di base, bdd100k`, `Codice di result_set, records`, `Codice di jsonl, errors`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di yolo`, `Codice di records, result_set`, `Codice di bdd100k`, `Codice di coco`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_detectors, torchvision_detector` be split into smaller, more focused modules?**
  _Cohesion score 0.055130784708249496 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di result_set, records` to `Codice di test_records, test_result_set`, `Codice di validation`, `Codice di records, test_records`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di records, result_set`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._