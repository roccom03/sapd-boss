# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 69 files · ~34,269 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1105 nodes · 2527 edges · 58 communities (34 shown, 24 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 100 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `783f1547`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_registries.py
- registries.py
- test_detectors.py
- Codice di test_class_map, class_map
- Codice di test_records, test_result_set
- Codice di validation
- Codice di result_set, records
- boss_bench/schema/__init__.py
- SchemaValidationError
- Codice di jsonl, errors
- ClassMap
- reproduce.py
- test_reproduce.py
- Components
- Codice di yolo
- DetectorAdapter
- adapters/__init__.py
- test_metrics.py
- Codice di coco
- ExperimentConfig
- .from_jsonl
- metrics/__init__.py
- numpy
- perturbations/__init__.py
- RunRecord
- load_image
- test_result_set.py
- environment.py
- test_validation.py
- pipeline.py
- Command
- metrics/coco.py
- Any
- test_adapters.py
- coco_eval
- Bdd100kAdapter
- calibration.py
- test_pipeline_commands.py
- componenti
- componenti
- CityscapesFormatAdapter
- MetricRegistry
- cli.py
- RunMetadata
- .from_file
- result_set.py
- check_inputs

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `componenti()` - 30 edges
4. `ResultSet` - 28 edges
5. `reproduce()` - 25 edges
6. `DetectorAdapter` - 22 edges
7. `MetricResult` - 22 edges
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
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `test_run_experiments_e_registro_predefinito()` --calls--> `run_experiments()`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/cli.py

## Import Cycles
- None detected.

## Communities (58 total, 24 thin omitted)

### Community 0 - "test_registries.py"
Cohesion: 0.11
Nodes (10): test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati(), test_pesi_con_hash_sbagliato() (+2 more)

### Community 1 - "registries.py"
Cohesion: 0.09
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.10
Nodes (22): _carica(), ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone() (+14 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.11
Nodes (14): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+6 more)

### Community 5 - "Codice di validation"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.13
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 8 - "SchemaValidationError"
Cohesion: 0.12
Nodes (7): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.20
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_run_log_e_batch_runner()

### Community 11 - "reproduce.py"
Cohesion: 0.12
Nodes (13): BatchRunner, ComponentNotAvailableError, RunLog, check_components(), check_datasets(), download(), fetch_weights(), _inside() (+5 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido() (+16 more)

### Community 13 - "Components"
Cohesion: 0.13
Nodes (5): run_experiments(), Components, RunExperiment, ConfigLoader, Pipeline

### Community 15 - "DetectorAdapter"
Cohesion: 0.06
Nodes (7): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, TorchvisionDetector, UltralyticsDetector

### Community 16 - "adapters/__init__.py"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.08
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.09
Nodes (12): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+4 more)

### Community 20 - ".from_jsonl"
Cohesion: 0.18
Nodes (4): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 23 - "numpy"
Cohesion: 0.08
Nodes (23): test_condizioni_non_valide(), test_valori_non_validi(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), digest(), image() (+15 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 37 - "test_result_set.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 38 - "environment.py"
Cohesion: 0.13
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.16
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "pipeline.py"
Cohesion: 0.17
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 44 - "test_adapters.py"
Cohesion: 0.06
Nodes (63): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco() (+55 more)

### Community 45 - "coco_eval"
Cohesion: 0.18
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 47 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (21): DatasetFinto, EvaluatorFinto, ReteFinta, _config(), _Conta, _ContaRilevamenti, _meta(), _SoloCani (+13 more)

### Community 49 - "componenti"
Cohesion: 0.14
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 50 - "componenti"
Cohesion: 0.15
Nodes (10): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_config_loader(), test_run_experiments_e_registro_predefinito() (+2 more)

### Community 51 - "CityscapesFormatAdapter"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 54 - "cli.py"
Cohesion: 0.15
Nodes (5): build_parser(), main(), report_generator(), test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

### Community 58 - ".from_file"
Cohesion: 0.12
Nodes (9): build_model(), coco_categories(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto() (+1 more)

### Community 60 - "result_set.py"
Cohesion: 0.18
Nodes (3): Detection, _check_latency(), _Prediction

## Knowledge Gaps
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `registries.py`, `test_detectors.py`, `Codice di test_class_map, class_map`, `boss_bench/schema/__init__.py`, `test_adapters.py`, `Bdd100kAdapter`, `Codice di yolo`, `adapters/__init__.py`, `DetectorAdapter`, `Codice di coco`, `CityscapesFormatAdapter`, `numpy`, `.from_file`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `Codice di validation`, `Codice di result_set, records`, `boss_bench/schema/__init__.py`, `Codice di jsonl, errors`, `Codice di yolo`, `DetectorAdapter`, `adapters/__init__.py`, `Codice di coco`, `.from_jsonl`, `RunMetadata`, `result_set.py`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09388335704125178 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `SchemaValidationError`, `coco_eval`, `calibration.py`, `test_pipeline_commands.py`, `test_metrics.py`, `result_set.py`, `check_inputs`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._