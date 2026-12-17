# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~9,746 words - fits in a single context window. You may not need a graph.

## Summary
- 239 nodes · 414 edges · 31 communities (6 shown, 25 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Decorator perturbazioni
- Evaluator
- Test perturbazioni
- Modulo Metric
- Modulo coco.py
- Interfaccia Metric
- Metriche COCO TorchMetrics
- Registro metriche
- Modulo _check_image()
- Perturbazioni del gruppo
- Modulo .compute()
- Modulo dataclasses
- Modulo ExpectedCalibrationError

## God Nodes (most connected - your core abstractions)
1. `MetricResult` - 23 edges
2. `Metric` - 20 edges
3. `PerturbationDecorator` - 15 edges
4. `Perturbation` - 11 edges
5. `coco_eval()` - 10 edges
6. `RecallBySize` - 10 edges
7. `PerturbationRegistry` - 10 edges
8. `det()` - 10 edges
9. `Detection` - 9 edges
10. `Evaluator` - 8 edges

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

## Communities (31 total, 25 thin omitted)

### Community 0 - "Decorator perturbazioni"
Cohesion: 0.08
Nodes (12): Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression, MotionBlur (+4 more)

### Community 1 - "Evaluator"
Cohesion: 0.09
Nodes (15): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+7 more)

### Community 2 - "Test perturbazioni"
Cohesion: 0.11
Nodes (17): digest(), image(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+9 more)

### Community 3 - "Modulo Metric"
Cohesion: 0.18
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 4 - "Modulo coco.py"
Cohesion: 0.17
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 5 - "Interfaccia Metric"
Cohesion: 0.22
Nodes (4): check_inputs(), iou(), match_detections(), Detection

## Knowledge Gaps
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `Modulo .compute()` to `Evaluator`, `Modulo Metric`, `Modulo coco.py`, `Interfaccia Metric`, `Metriche COCO TorchMetrics`, `Modulo dataclasses`, `Modulo ExpectedCalibrationError`?**
  _High betweenness centrality (0.136) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `MetricResult` (e.g. with `Evaluator` and `Metric`) actually correct?**
  _`MetricResult` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.08181818181818182 - nodes in this community are weakly interconnected._
- **Why does `Metric` connect `Modulo Metric` to `Evaluator`, `Modulo coco.py`, `Interfaccia Metric`, `Registro metriche`, `Modulo .compute()`, `Modulo dataclasses`, `Modulo ExpectedCalibrationError`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Metric` (e.g. with `MetricResult` and `MetricRegistry`) actually correct?**
  _`Metric` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Evaluator` be split into smaller, more focused modules?**
  _Cohesion score 0.0855614973262032 - nodes in this community are weakly interconnected._
- **Why does `PerturbationDecorator` connect `Decorator perturbazioni` to `Modulo _check_image()`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._