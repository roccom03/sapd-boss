# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~9,305 words - fits in a single context window. You may not need a graph.

## Summary
- 226 nodes · 407 edges · 26 communities (4 shown, 22 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Interfaccia Metric
- Decorator perturbazioni
- Evaluator e test metriche
- Test perturbazioni
- Registro metriche
- Metriche COCO TorchMetrics
- Applicazione catena Decorator
- Perturbazioni del gruppo

## God Nodes (most connected - your core abstractions)
1. `MetricResult` - 24 edges
2. `Metric` - 20 edges
3. `PerturbationDecorator` - 15 edges
4. `Perturbation` - 11 edges
5. `coco_eval()` - 10 edges
6. `PerturbationRegistry` - 10 edges
7. `Detection` - 9 edges
8. `det()` - 9 edges
9. `check_inputs()` - 8 edges
10. `MetricRegistry` - 8 edges

## Surprising Connections (you probably didn't know these)
- `det()` --uses--> `Detection`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `gt()` --uses--> `Detection`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `test_map50_and_map50_95_are_different()` --uses--> `MetricResult`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `test_new_metric_without_touching_code()` --uses--> `MetricResult`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py
- `compute()` --calls--> `MetricResult`  [EXTRACTED]
  tests/unit/domain/test_metrics.py → src/boss_bench/_provvisorio.py

## Import Cycles
- None detected.

## Communities (26 total, 22 thin omitted)

### Community 0 - "Interfaccia Metric"
Cohesion: 0.07
Nodes (12): check_inputs(), iou(), Metric, ExpectedCalibrationError, match_detections(), MapAt50, MapAt50_95, RecallBySize (+4 more)

### Community 1 - "Decorator perturbazioni"
Cohesion: 0.08
Nodes (12): Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression, MotionBlur (+4 more)

### Community 2 - "Evaluator e test metriche"
Cohesion: 0.12
Nodes (17): Evaluator, det(), gt(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_input_errors(), test_iou_by_hand() (+9 more)

### Community 3 - "Test perturbazioni"
Cohesion: 0.11
Nodes (17): digest(), image(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+9 more)

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `Interfaccia Metric` to `Evaluator e test metriche`, `Metriche COCO TorchMetrics`?**
  _High betweenness centrality (0.146) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `MetricResult` (e.g. with `Evaluator` and `Metric`) actually correct?**
  _`MetricResult` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `Interfaccia Metric` be split into smaller, more focused modules?**
  _Cohesion score 0.07477288609364081 - nodes in this community are weakly interconnected._
- **Why does `Metric` connect `Interfaccia Metric` to `Evaluator e test metriche`, `Registro metriche`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Metric` (e.g. with `MetricResult` and `MetricRegistry`) actually correct?**
  _`Metric` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.08181818181818182 - nodes in this community are weakly interconnected._
- **Why does `PerturbationDecorator` connect `Decorator perturbazioni` to `Applicazione catena Decorator`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._