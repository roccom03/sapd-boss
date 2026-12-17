# Graph Report - sapd-boss-fix  (2026-12-17)

## Corpus Check
- 69 files · ~33,496 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1087 nodes · 2473 edges · 58 communities (37 shown, 21 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 92 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `307954f6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_adapters.py
- registries.py
- test_detectors.py
- Codice di test_class_map, class_map
- Codice di test_records, test_result_set
- Codice di validation
- Codice di result_set, records
- Codice di base, bdd100k
- SchemaValidationError
- Codice di jsonl, errors
- CityscapesFormatAdapter
- boss_bench/application/__init__.py
- test_reproduce.py
- pytest
- Codice di yolo
- result_set.py
- .__init__
- test_metrics.py
- Codice di coco
- boss_bench/data/__init__.py
- Components
- Metric
- test_perturbations.py
- perturbations/__init__.py
- DetectorAdapter
- config.py
- cli.py
- commands.py
- test_validation.py
- pipeline.py
- torch
- metrics/coco.py
- ComponentNotAvailableError
- numpy
- coco_eval
- RunMetadata
- metrics/__init__.py
- test_pipeline_commands.py
- finti.py
- yaml_esperimento
- .from_jsonl
- MetricRegistry
- _yolo_finto
- run_experiments
- test_inner_applied_before_outer
- ClassMap
- check_inputs

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 28 edges
4. `componenti()` - 27 edges
5. `reproduce()` - 24 edges
6. `DetectorAdapter` - 22 edges
7. `MetricResult` - 21 edges
8. `DatasetAdapter` - 21 edges
9. `Metric` - 19 edges
10. `ConfigError` - 18 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_run_experiments_e_registro_predefinito()` --calls--> `run_experiments()`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/cli.py
- `componenti()` --references--> `Components`  [EXTRACTED]
  tests/unit/application/finti.py → src/boss_bench/application/commands.py

## Import Cycles
- None detected.

## Communities (58 total, 21 thin omitted)

### Community 0 - "test_adapters.py"
Cohesion: 0.06
Nodes (62): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco() (+54 more)

### Community 1 - "registries.py"
Cohesion: 0.10
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.13
Nodes (14): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+6 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.14
Nodes (12): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 5 - "Codice di validation"
Cohesion: 0.20
Nodes (9): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_record() (+1 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.10
Nodes (4): condition_label(), perturbations_to_list(), ResultSet, checked()

### Community 7 - "Codice di base, bdd100k"
Cohesion: 0.13
Nodes (4): DatasetAdapter, load_image(), Bdd100kAdapter, Sample

### Community 8 - "SchemaValidationError"
Cohesion: 0.14
Nodes (7): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "CityscapesFormatAdapter"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.13
Nodes (11): RunRecord, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce() (+3 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (21): componenti(), Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido() (+13 more)

### Community 13 - "pytest"
Cohesion: 0.10
Nodes (19): test_run_log_e_batch_runner(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry(), test_rete_registrata_da_fuori_ed_errori(), test_read_plan_file_mancante() (+11 more)

### Community 15 - "result_set.py"
Cohesion: 0.15
Nodes (5): Detection, MetricResult, _check_latency(), _Metric, _Prediction

### Community 16 - ".__init__"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 20 - "Components"
Cohesion: 0.16
Nodes (4): Components, ConfigLoader, Pipeline, test_configurazione_del_repository()

### Community 23 - "test_perturbations.py"
Cohesion: 0.14
Nodes (13): test_condizioni_non_valide(), test_valori_non_validi(), digest(), image(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image() (+5 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "DetectorAdapter"
Cohesion: 0.08
Nodes (6): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 36 - "config.py"
Cohesion: 0.11
Nodes (11): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_chiavi_mancanti_e_tipo() (+3 more)

### Community 38 - "commands.py"
Cohesion: 0.07
Nodes (8): Command, MetricFactory, PerturbationBuilder, RunExperiment, config_hash(), git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "pipeline.py"
Cohesion: 0.17
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 41 - "torch"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 44 - "numpy"
Cohesion: 0.16
Nodes (9): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code() (+1 more)

### Community 45 - "coco_eval"
Cohesion: 0.18
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 46 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 47 - "metrics/__init__.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (18): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _meta(), test_ambiente() (+10 more)

### Community 49 - "finti.py"
Cohesion: 0.17
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 50 - "yaml_esperimento"
Cohesion: 0.15
Nodes (11): main(), _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti() (+3 more)

### Community 53 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 54 - "run_experiments"
Cohesion: 0.19
Nodes (3): run_experiments(), BatchRunner, RunLog

### Community 58 - "ClassMap"
Cohesion: 0.09
Nodes (4): ClassMap, coco_categories(), TorchvisionDetector, _carica()

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `test_adapters.py`, `registries.py`, `Codice di test_class_map, class_map`, `DetectorAdapter`, `Codice di base, bdd100k`, `CityscapesFormatAdapter`, `numpy`, `Codice di yolo`, `.__init__`, `Codice di coco`, `boss_bench/data/__init__.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.060641627543035995 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `DetectorAdapter`, `Codice di validation`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di jsonl, errors`, `Codice di yolo`, `result_set.py`, `.__init__`, `RunMetadata`, `Codice di coco`, `.from_jsonl`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09759759759759759 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `result_set.py` to `Codice di result_set, records`, `SchemaValidationError`, `Codice di jsonl, errors`, `coco_eval`, `metrics/__init__.py`, `test_pipeline_commands.py`, `test_metrics.py`, `check_inputs`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._