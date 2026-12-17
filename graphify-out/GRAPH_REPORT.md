# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~12,162 words - fits in a single context window. You may not need a graph.

## Summary
- 420 nodes · 849 edges · 29 communities (11 shown, 18 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 26 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Modulo collections_abc
- Decorator perturbazioni
- Modulo json
- Evaluator
- Test perturbazioni
- Modulo functools
- Modulo os
- Interfaccia Metric
- Modulo coco.py
- Metriche COCO TorchMetrics
- Modulo iou()
- Registro metriche
- Modulo check_inputs()

## God Nodes (most connected - your core abstractions)
1. `SchemaValidationError` - 36 edges
2. `ResultSet` - 27 edges
3. `MetricResult` - 24 edges
4. `Metric` - 19 edges
5. `PerturbationDecorator` - 15 edges
6. `Detection` - 15 edges
7. `RunMetadata` - 14 edges
8. `validate_record()` - 14 edges
9. `Perturbation` - 11 edges
10. `iter_records()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `test_esempio_valido_si_rilegge_identico()` --calls--> `dumps_record()`  [INFERRED]
  tests/unit/schema/test_result_set.py → src/boss_bench/schema/jsonl.py
- `meta()` --references--> `RunMetadata`  [EXTRACTED]
  tests/unit/schema/conftest.py → src/boss_bench/schema/records.py
- `metadati()` --references--> `RunMetadata`  [EXTRACTED]
  tests/unit/schema/conftest.py → src/boss_bench/schema/records.py
- `_insieme()` --references--> `ResultSet`  [EXTRACTED]
  tests/unit/schema/test_result_set.py → src/boss_bench/schema/result_set.py
- `test_coco_evaluation_shared_between_metrics()` --calls--> `Evaluator`  [EXTRACTED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py

## Import Cycles
- None detected.

## Communities (29 total, 18 thin omitted)

### Community 0 - "Modulo collections_abc"
Cohesion: 0.06
Nodes (17): SchemaValidationError, _check_keys(), condition_label(), Detection, _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list() (+9 more)

### Community 1 - "Decorator perturbazioni"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 2 - "Modulo json"
Cohesion: 0.06
Nodes (35): meta(), metadati(), righe_esempio(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_metric_result_valido_e_andata_ritorno() (+27 more)

### Community 3 - "Evaluator"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 4 - "Test perturbazioni"
Cohesion: 0.10
Nodes (19): digest(), image(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+11 more)

### Community 5 - "Modulo functools"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Modulo os"
Cohesion: 0.14
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_esempio_valido_si_rilegge_identico()

### Community 7 - "Interfaccia Metric"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 8 - "Modulo coco.py"
Cohesion: 0.17
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 9 - "Metriche COCO TorchMetrics"
Cohesion: 0.20
Nodes (3): coco_eval(), _value(), MetricResult

### Community 10 - "Modulo iou()"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

## Knowledge Gaps
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `Metriche COCO TorchMetrics` to `Modulo collections_abc`, `Modulo json`, `Evaluator`, `Interfaccia Metric`, `Modulo coco.py`, `Modulo iou()`, `Modulo check_inputs()`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modulo collections_abc` be split into smaller, more focused modules?**
  _Cohesion score 0.05727848101265823 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Modulo collections_abc` to `Modulo functools`, `Modulo Path`, `Modulo os`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ResultSet` (e.g. with `SchemaValidationError` and `Detection`) actually correct?**
  _`ResultSet` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.05547785547785548 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Modulo collections_abc` to `Metriche COCO TorchMetrics`, `Modulo json`, `Modulo functools`, `Modulo os`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._