# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 70 files · ~34,577 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1119 nodes · 2563 edges · 65 communities (43 shown, 22 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 100 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d1ec467d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- bus
- test_registries.py
- test_detectors.py
- Codice di test_class_map, class_map
- ExperimentConfig
- Codice di validation
- Codice di result_set, records
- boss_bench/schema/__init__.py
- SchemaValidationError
- json
- ClassMap
- reproduce.py
- test_reproduce.py
- ConfigLoader
- Codice di yolo
- detectors/base.py
- adapters/__init__.py
- test_metrics.py
- Codice di coco
- ExperimentConfig
- .from_jsonl
- metrics/__init__.py
- numpy
- perturbations/__init__.py
- Components
- test_result_set.py
- commands.py
- test_validation.py
- pipeline.py
- SchemaValidationError
- metrics/coco.py
- RunRecord
- test_adapters.py
- coco_eval
- DetectorAdapter
- calibration.py
- test_pipeline_commands.py
- componenti
- componenti
- CityscapesFormatAdapter
- MetricRegistry
- UltralyticsDetector
- cli.py
- RunMetadata
- _exdark
- Any
- torchvision_detector.py
- _bdd
- result_set.py
- ModelloTorchvisionFinto
- _cityscapes
- check_inputs
- .__init__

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

## Communities (65 total, 22 thin omitted)

### Community 0 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 1 - "test_registries.py"
Cohesion: 0.05
Nodes (17): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice() (+9 more)

### Community 2 - "test_detectors.py"
Cohesion: 0.11
Nodes (19): ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+11 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "ExperimentConfig"
Cohesion: 0.18
Nodes (3): ExperimentConfig, config_hash(), test_hash_stabile_e_sensibile()

### Community 5 - "Codice di validation"
Cohesion: 0.13
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 7 - "boss_bench/schema/__init__.py"
Cohesion: 0.17
Nodes (3): DatasetAdapter, load_image(), Sample

### Community 8 - "SchemaValidationError"
Cohesion: 0.19
Nodes (5): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list()

### Community 9 - "json"
Cohesion: 0.12
Nodes (12): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _repo(), _script(), test_file_mancante_ferma_lo_script() (+4 more)

### Community 11 - "reproduce.py"
Cohesion: 0.13
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido() (+16 more)

### Community 13 - "ConfigLoader"
Cohesion: 0.14
Nodes (3): RunExperiment, ConfigLoader, Pipeline

### Community 15 - "detectors/base.py"
Cohesion: 0.21
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 16 - "adapters/__init__.py"
Cohesion: 0.16
Nodes (6): boxes_from_bdd_label(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.08
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.16
Nodes (9): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_chiavi_mancanti_e_tipo(), test_espansione_reti_per_dataset_e_valori_predefiniti() (+1 more)

### Community 20 - ".from_jsonl"
Cohesion: 0.20
Nodes (3): checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 23 - "numpy"
Cohesion: 0.05
Nodes (34): test_condizioni_non_valide(), test_valori_non_validi(), test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), digest(), image(), run(), test_backlight_brightest_near_top() (+26 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "Components"
Cohesion: 0.21
Nodes (3): ComponentNotAvailableError, Components, check_components()

### Community 37 - "test_result_set.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 38 - "commands.py"
Cohesion: 0.14
Nodes (5): git_commit(), library_versions(), seed_everything(), DatasetRegistry, DetectorRegistry

### Community 39 - "test_validation.py"
Cohesion: 0.17
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "pipeline.py"
Cohesion: 0.18
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 41 - "SchemaValidationError"
Cohesion: 0.18
Nodes (3): SchemaValidationError, _require_finite(), _require_text()

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 44 - "test_adapters.py"
Cohesion: 0.10
Nodes (30): _adattatore_coco(), _adattatore_yolo(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _coco() (+22 more)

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

### Community 53 - "UltralyticsDetector"
Cohesion: 0.15
Nodes (4): UltralyticsDetector, _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 54 - "cli.py"
Cohesion: 0.10
Nodes (8): build_parser(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

### Community 55 - "RunMetadata"
Cohesion: 0.18
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 56 - "_exdark"
Cohesion: 0.16
Nodes (15): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+7 more)

### Community 58 - "torchvision_detector.py"
Cohesion: 0.11
Nodes (5): build_model(), coco_categories(), TorchvisionDetector, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 59 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 60 - "result_set.py"
Cohesion: 0.18
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 61 - "ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 62 - "_cityscapes"
Cohesion: 0.29
Nodes (7): _cityscapes(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_foggy_cityscapes(), test_foggy_cityscapes_beta_non_valido()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `.__init__`, `test_registries.py`, `bus`, `Codice di test_class_map, class_map`, `boss_bench/schema/__init__.py`, `test_adapters.py`, `Codice di yolo`, `detectors/base.py`, `adapters/__init__.py`, `DetectorAdapter`, `Codice di coco`, `CityscapesFormatAdapter`, `UltralyticsDetector`, `torchvision_detector.py`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053109713487071976 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `Codice di validation`, `SchemaValidationError`, `SchemaValidationError`, `coco_eval`, `calibration.py`, `test_pipeline_commands.py`, `test_metrics.py`, `result_set.py`, `check_inputs`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_detectors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1103448275862069 - nodes in this community are weakly interconnected._
- **Why does `DetectorAdapter` connect `DetectorAdapter` to `test_registries.py`, `test_detectors.py`, `ClassMap`, `detectors/base.py`, `test_pipeline_commands.py`, `UltralyticsDetector`, `RunMetadata`, `torchvision_detector.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._