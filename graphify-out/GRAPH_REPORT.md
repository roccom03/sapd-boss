# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 70 files · ~34,913 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1134 nodes · 2594 edges · 64 communities (42 shown, 22 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 108 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c7df753b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_adapters.py
- registries.py
- test_detectors.py
- Codice di test_class_map, class_map
- test_perturbations.py
- Codice di validation
- Codice di result_set, records
- pathlib
- SchemaValidationError
- boss_bench/schema/__init__.py
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- test_registries.py
- .from_directory
- test_estrai_metriche.py
- .__init__
- test_metrics.py
- Codice di coco
- ExperimentConfig
- ExperimentConfig
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- .execute
- PluginRegistry
- _yolo_finto
- commands.py
- test_validation.py
- calibration.py
- SchemaValidationError
- pytest
- test_adapters.py
- coco_eval
- DetectorAdapter
- test_detectors.py
- test_pipeline_commands.py
- componenti
- test_riproducibilita.py
- RunRecord
- MetricRegistry
- UltralyticsDetector
- Components
- _carica
- Any
- ClassMap
- DatasetRegistry
- TorchvisionDetector
- componenti
- check_inputs
- _yolo
- _carica
- YoloFinto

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
10. `Components` - 19 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `_perturbata()` --calls--> `image_rng()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/pipeline.py

## Import Cycles
- None detected.

## Communities (64 total, 22 thin omitted)

### Community 0 - "test_adapters.py"
Cohesion: 0.11
Nodes (26): _adattatore_coco(), _cityscapes(), _coco(), test_bdd100k_cartelle_mancanti(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse() (+18 more)

### Community 1 - "registries.py"
Cohesion: 0.17
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.14
Nodes (10): ReteFinta, test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida(), test_predict_riquadro_non_valido_interrompe() (+2 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.05
Nodes (22): UnmappedClassError, test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "test_perturbations.py"
Cohesion: 0.14
Nodes (11): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni() (+3 more)

### Community 5 - "Codice di validation"
Cohesion: 0.11
Nodes (12): checked(), _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate() (+4 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.09
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 7 - "pathlib"
Cohesion: 0.07
Nodes (9): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter, HomeObjectsAdapter, YoloFormatAdapter (+1 more)

### Community 8 - "SchemaValidationError"
Cohesion: 0.11
Nodes (11): SchemaValidationError, _check_keys(), Detection, _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite() (+3 more)

### Community 9 - "boss_bench/schema/__init__.py"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.13
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (25): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_reproduce_senza_report_collegato() (+17 more)

### Community 13 - "test_registries.py"
Cohesion: 0.10
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 15 - "test_estrai_metriche.py"
Cohesion: 0.26
Nodes (7): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio()

### Community 16 - ".__init__"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.18
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 20 - "ExperimentConfig"
Cohesion: 0.13
Nodes (3): RunExperiment, ExperimentConfig, test_hash_stabile_e_sensibile()

### Community 21 - "metrics/__init__.py"
Cohesion: 0.19
Nodes (3): Metric, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.07
Nodes (24): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), digest() (+16 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.17
Nodes (7): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader

### Community 37 - "_yolo_finto"
Cohesion: 0.11
Nodes (6): build_parser(), main(), report_generator(), run_experiments(), BatchRunner, RunLog

### Community 38 - "commands.py"
Cohesion: 0.09
Nodes (8): Command, ComponentNotAvailableError, config_hash(), git_commit(), library_versions(), seed_everything(), DatasetRegistry, DetectorRegistry

### Community 39 - "test_validation.py"
Cohesion: 0.16
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 41 - "SchemaValidationError"
Cohesion: 0.25
Nodes (3): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata()

### Community 42 - "pytest"
Cohesion: 0.17
Nodes (11): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_metric_result_valido_e_andata_ritorno(), test_normalize_perturbations_non_valide(), test_run_metadata_from_dict_campo_mancante() (+3 more)

### Community 44 - "test_adapters.py"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 45 - "coco_eval"
Cohesion: 0.22
Nodes (3): coco_eval(), MapAt50, _value()

### Community 47 - "test_detectors.py"
Cohesion: 0.20
Nodes (13): _risultato_yolo(), test_check_weights(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata() (+5 more)

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (21): DatasetFinto, EvaluatorFinto, ReteFinta, _config(), _Conta, _ContaRilevamenti, _meta(), _SoloCani (+13 more)

### Community 49 - "componenti"
Cohesion: 0.14
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.18
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 53 - "UltralyticsDetector"
Cohesion: 0.22
Nodes (11): test_run_log_e_batch_runner(), _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante() (+3 more)

### Community 54 - "Components"
Cohesion: 0.10
Nodes (6): Components, Evaluator, image_rng(), Perturbation, Pipeline, check_components()

### Community 56 - "_carica"
Cohesion: 0.18
Nodes (14): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+6 more)

### Community 58 - "ClassMap"
Cohesion: 0.13
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 62 - "componenti"
Cohesion: 0.17
Nodes (7): test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice(), test_reproduce_output_dir_fuori_da_results()

### Community 65 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 68 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `registries.py`, `Codice di test_class_map, class_map`, `.execute`, `_carica`, `commands.py`, `pathlib`, `test_adapters.py`, `.__init__`, `test_pipeline_commands.py`, `Codice di coco`, `ExperimentConfig`, `Any`, `TorchvisionDetector`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11491935483870967 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `calibration.py`, `boss_bench/schema/__init__.py`, `SchemaValidationError`, `coco_eval`, `test_pipeline_commands.py`, `test_metrics.py`, `check_inputs`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_detectors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Should `Codice di test_class_map, class_map` be split into smaller, more focused modules?**
  _Cohesion score 0.05272108843537415 - nodes in this community are weakly interconnected._