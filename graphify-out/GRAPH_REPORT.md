# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~9,627 words - fits in a single context window. You may not need a graph.

## Summary
- 229 nodes · 395 edges · 25 communities (5 shown, 20 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Interfaccia Metric
- Decorator perturbazioni
- Evaluator
- Test perturbazioni
- Modulo imagecorruptions
- Metriche COCO TorchMetrics
- Registro metriche
- Modulo _check_image()

## God Nodes (most connected - your core abstractions)
1. `MetricResult` - 23 edges
2. `Metric` - 20 edges
3. `PerturbationDecorator` - 15 edges
4. `Perturbation` - 11 edges
5. `coco_eval()` - 10 edges
6. `PerturbationRegistry` - 10 edges
7. `det()` - 10 edges
8. `Detection` - 9 edges
9. `Evaluator` - 8 edges
10. `check_inputs()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `det()` --uses--> `Detection`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `gt()` --uses--> `Detection`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `test_new_metric_without_touching_code()` --uses--> `MetricResult`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `compute()` --calls--> `MetricResult`  [EXTRACTED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `coco_eval()` --uses--> `Detection`  [INFERRED]
  src/boss_bench/domain/metrics/coco.py → src/boss_bench/_provvisorio.py

## Import Cycles
- None detected.

## Communities (25 total, 20 thin omitted)

### Community 0 - "Interfaccia Metric"
Cohesion: 0.07
Nodes (12): check_inputs(), iou(), Metric, ExpectedCalibrationError, match_detections(), MapAt50, MapAt50_95, RecallBySize (+4 more)

### Community 1 - "Decorator perturbazioni"
Cohesion: 0.09
Nodes (9): Identity, Perturbation, PerturbationDecorator, Backlight, Darkness, Rain, _to_float(), _to_uint8() (+1 more)

### Community 2 - "Evaluator"
Cohesion: 0.09
Nodes (15): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+7 more)

### Community 3 - "Test perturbazioni"
Cohesion: 0.11
Nodes (17): digest(), image(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+9 more)

### Community 4 - "Modulo imagecorruptions"
Cohesion: 0.16
Nodes (5): Fog, GaussianNoise, _ImageCorruption, JpegCompression, MotionBlur

## Knowledge Gaps
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `Interfaccia Metric` to `Evaluator`, `Metriche COCO TorchMetrics`?**
  _High betweenness centrality (0.143) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `MetricResult` (e.g. with `Evaluator` and `Metric`) actually correct?**
  _`MetricResult` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Interfaccia Metric` be split into smaller, more focused modules?**
  _Cohesion score 0.07017543859649122 - nodes in this community are weakly interconnected._
- **Why does `Metric` connect `Interfaccia Metric` to `Evaluator`, `Registro metriche`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Metric` (e.g. with `MetricResult` and `MetricRegistry`) actually correct?**
  _`Metric` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.09268292682926829 - nodes in this community are weakly interconnected._
- **Why does `PerturbationDecorator` connect `Decorator perturbazioni` to `Modulo imagecorruptions`, `Modulo _check_image()`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._