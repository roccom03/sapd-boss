# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 69 files · ~34,229 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1102 nodes · 2532 edges · 59 communities (36 shown, 23 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 108 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d4d9f905`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _adattatore_coco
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
- DatasetRegistry
- metrics/__init__.py
- numpy
- perturbations/__init__.py
- detectors/base.py
- load_image
- environment.py
- test_validation.py
- commands.py
- UltralyticsDetector
- metrics/coco.py
- Any
- test_adapters.py
- coco_eval
- _bdd
- calibration.py
- test_pipeline_commands.py
- componenti
- componenti
- CityscapesFormatAdapter
- MetricRegistry
- boss_bench/data/__init__.py
- run_experiments
- RunMetadata
- TorchvisionDetector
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
9. `Components` - 20 edges
10. `Metric` - 19 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_run_experiments_e_registro_predefinito()` --calls--> `run_experiments()`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/cli.py
- `test_cli_errori_espliciti()` --calls--> `main()`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/cli.py

## Import Cycles
- None detected.

## Communities (59 total, 23 thin omitted)

### Community 0 - "_adattatore_coco"
Cohesion: 0.16
Nodes (15): _adattatore_coco(), _coco(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_file_o_cartella_mancanti() (+7 more)

### Community 1 - "registries.py"
Cohesion: 0.20
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.08
Nodes (28): _carica(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone() (+20 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.08
Nodes (20): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+12 more)

### Community 5 - "Codice di validation"
Cohesion: 0.17
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.10
Nodes (5): condition_label(), MetricResult, _Metric, ResultSet, test_andata_e_ritorno_jsonl_utf8()

### Community 8 - "SchemaValidationError"
Cohesion: 0.14
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text() (+1 more)

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.13
Nodes (8): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_run_experiment_scrive_risultati_validi(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "ClassMap"
Cohesion: 0.15
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 11 - "reproduce.py"
Cohesion: 0.13
Nodes (11): RunRecord, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce() (+3 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (25): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_reproduce_senza_report_collegato() (+17 more)

### Community 13 - "Components"
Cohesion: 0.10
Nodes (6): ComponentNotAvailableError, Components, check_components(), test_configurazione_del_repository(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati()

### Community 16 - "adapters/__init__.py"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.08
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.10
Nodes (12): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+4 more)

### Community 20 - "DatasetRegistry"
Cohesion: 0.14
Nodes (3): DatasetRegistry, DetectorRegistry, UnknownComponentError

### Community 23 - "numpy"
Cohesion: 0.08
Nodes (23): test_condizioni_non_valide(), test_valori_non_validi(), test_boxes_from_instance_ids(), bus(), cmap(), immagine(), digest(), image() (+15 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "detectors/base.py"
Cohesion: 0.19
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 38 - "environment.py"
Cohesion: 0.18
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.11
Nodes (20): test_run_log_e_batch_runner(), test_bdd100k_cartelle_mancanti(), test_bdd100k_nome_e_json_non_validi(), test_boxes_from_instance_ids_errori(), test_coco_elenco_mancante(), test_check_weights(), _metti(), _modifica() (+12 more)

### Community 40 - "commands.py"
Cohesion: 0.09
Nodes (7): Command, RunExperiment, ConfigLoader, Evaluator, image_rng(), Perturbation, Pipeline

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 44 - "test_adapters.py"
Cohesion: 0.11
Nodes (30): _adattatore_yolo(), _cityscapes(), _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt() (+22 more)

### Community 45 - "coco_eval"
Cohesion: 0.18
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 46 - "_bdd"
Cohesion: 0.36
Nodes (9): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+1 more)

### Community 47 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.07
Nodes (21): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+13 more)

### Community 49 - "componenti"
Cohesion: 0.11
Nodes (9): Conteggio, RegistroMetriche, RegistroPerturbazioni, test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry() (+1 more)

### Community 50 - "componenti"
Cohesion: 0.14
Nodes (11): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader() (+3 more)

### Community 51 - "CityscapesFormatAdapter"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 54 - "run_experiments"
Cohesion: 0.11
Nodes (6): build_parser(), main(), report_generator(), run_experiments(), BatchRunner, RunLog

### Community 55 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 58 - "TorchvisionDetector"
Cohesion: 0.12
Nodes (3): build_model(), coco_categories(), TorchvisionDetector

### Community 60 - "result_set.py"
Cohesion: 0.21
Nodes (3): Detection, _check_latency(), _Prediction

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `registries.py`, `test_detectors.py`, `Codice di test_class_map, class_map`, `load_image`, `detectors/base.py`, `boss_bench/schema/__init__.py`, `UltralyticsDetector`, `Codice di yolo`, `DetectorAdapter`, `adapters/__init__.py`, `Codice di coco`, `CityscapesFormatAdapter`, `boss_bench/data/__init__.py`, `numpy`, `TorchvisionDetector`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_detectors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07536231884057971 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `detectors/base.py`, `Codice di validation`, `Codice di result_set, records`, `boss_bench/schema/__init__.py`, `Codice di jsonl, errors`, `Codice di yolo`, `DetectorAdapter`, `adapters/__init__.py`, `Codice di coco`, `RunMetadata`, `result_set.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_class_map, class_map` be split into smaller, more focused modules?**
  _Cohesion score 0.06504065040650407 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `boss_bench/schema/__init__.py`, `SchemaValidationError`, `coco_eval`, `calibration.py`, `test_pipeline_commands.py`, `test_metrics.py`, `result_set.py`, `check_inputs`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._