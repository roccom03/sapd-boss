# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 69 files · ~33,981 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1092 nodes · 2515 edges · 65 communities (43 shown, 22 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 104 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `307954f6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _adattatore_coco
- PluginRegistry
- test_detectors.py
- Codice di test_class_map, class_map
- Codice di test_records, test_result_set
- Codice di validation
- Codice di result_set, records
- Codice di base, bdd100k
- SchemaValidationError
- Codice di jsonl, errors
- fixture
- reproduce.py
- test_reproduce.py
- Components
- Codice di yolo
- DetectorAdapter
- adapters/__init__.py
- test_metrics.py
- Codice di coco
- ExperimentConfig
- RunExperiment
- metrics/__init__.py
- numpy
- perturbations/__init__.py
- detectors/base.py
- config.py
- cli.py
- commands.py
- test_validation.py
- .run
- test_records.py
- metrics/coco.py
- Any
- _immagine
- coco_eval
- torch
- calibration.py
- test_pipeline_commands.py
- componenti
- componenti
- CityscapesFormatAdapter
- MetricRegistry
- numpy
- run_experiments
- RunMetadata
- .from_jsonl
- _yolo_finto
- ClassMap
- _yolo
- result_set.py
- _cityscapes
- test_run_log_e_batch_runner
- check_inputs
- test_inner_applied_before_outer

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `componenti()` - 30 edges
4. `ResultSet` - 28 edges
5. `reproduce()` - 25 edges
6. `DetectorAdapter` - 22 edges
7. `MetricResult` - 21 edges
8. `DatasetAdapter` - 21 edges
9. `Components` - 20 edges
10. `Metric` - 19 edges

## Surprising Connections (you probably didn't know these)
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_espansione_reti_per_dataset_e_valori_predefiniti()` --calls--> `parse_experiments()`  [EXTRACTED]
  tests/unit/application/test_config.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (65 total, 22 thin omitted)

### Community 0 - "_adattatore_coco"
Cohesion: 0.13
Nodes (27): _adattatore_coco(), _bdd(), _bdd_etichetta(), _coco(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri() (+19 more)

### Community 1 - "PluginRegistry"
Cohesion: 0.10
Nodes (4): PluginRegistry, _read_definitions(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.13
Nodes (14): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+6 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.14
Nodes (11): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni() (+3 more)

### Community 5 - "Codice di validation"
Cohesion: 0.18
Nodes (9): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_record() (+1 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.10
Nodes (5): condition_label(), MetricResult, _Metric, ResultSet, test_andata_e_ritorno_jsonl_utf8()

### Community 7 - "Codice di base, bdd100k"
Cohesion: 0.09
Nodes (5): DatasetAdapter, load_image(), Bdd100kAdapter, ExDarkAdapter, Sample

### Community 8 - "SchemaValidationError"
Cohesion: 0.13
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text() (+1 more)

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "fixture"
Cohesion: 0.33
Nodes (5): cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 11 - "reproduce.py"
Cohesion: 0.13
Nodes (11): RunRecord, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce() (+3 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.11
Nodes (21): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato(), test_fetch_weights_scarica_solo_i_mancanti() (+13 more)

### Community 13 - "Components"
Cohesion: 0.14
Nodes (6): ComponentNotAvailableError, Components, check_components(), test_configurazione_del_repository(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati()

### Community 16 - "adapters/__init__.py"
Cohesion: 0.17
Nodes (6): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.11
Nodes (6): ExperimentConfig, config_hash(), test_chiavi_mancanti_e_tipo(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_hash_stabile_e_sensibile(), test_lettura_file()

### Community 23 - "numpy"
Cohesion: 0.14
Nodes (13): test_condizioni_non_valide(), test_valori_non_validi(), digest(), image(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image() (+5 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "detectors/base.py"
Cohesion: 0.11
Nodes (5): UnmappedClassError, check_weights(), sha256_of(), WeightsError, coco_categories()

### Community 36 - "config.py"
Cohesion: 0.16
Nodes (8): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader, Pipeline

### Community 37 - "cli.py"
Cohesion: 0.15
Nodes (5): build_parser(), main(), report_generator(), test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

### Community 38 - "commands.py"
Cohesion: 0.11
Nodes (6): Command, git_commit(), library_versions(), seed_everything(), DatasetRegistry, DetectorRegistry

### Community 39 - "test_validation.py"
Cohesion: 0.15
Nodes (16): test_bdd100k_cartelle_mancanti(), test_load_image_mancante(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo() (+8 more)

### Community 40 - ".run"
Cohesion: 0.15
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 41 - "test_records.py"
Cohesion: 0.17
Nodes (9): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_non_valido(), test_sample_non_valido() (+1 more)

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 44 - "_immagine"
Cohesion: 0.18
Nodes (13): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti() (+5 more)

### Community 45 - "coco_eval"
Cohesion: 0.18
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 46 - "torch"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 47 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.09
Nodes (19): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _meta(), test_ambiente() (+11 more)

### Community 49 - "componenti"
Cohesion: 0.10
Nodes (9): Conteggio, RegistroMetriche, RegistroPerturbazioni, test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry() (+1 more)

### Community 50 - "componenti"
Cohesion: 0.15
Nodes (13): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), componenti(), yaml_esperimento(), test_config_loader() (+5 more)

### Community 51 - "CityscapesFormatAdapter"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 53 - "numpy"
Cohesion: 0.16
Nodes (9): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code() (+1 more)

### Community 54 - "run_experiments"
Cohesion: 0.19
Nodes (3): run_experiments(), BatchRunner, RunLog

### Community 55 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 57 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 58 - "ClassMap"
Cohesion: 0.08
Nodes (7): _torchvision(), _ultralytics(), ClassMap, DetectorAdapter, TorchvisionDetector, UltralyticsDetector, _carica()

### Community 59 - "_yolo"
Cohesion: 0.33
Nodes (8): _adattatore_yolo(), _immagine(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 60 - "result_set.py"
Cohesion: 0.28
Nodes (3): Detection, _check_latency(), _Prediction

### Community 61 - "_cityscapes"
Cohesion: 0.29
Nodes (7): _cityscapes(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_foggy_cityscapes(), test_foggy_cityscapes_beta_non_valido()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `detectors/base.py`, `Codice di test_class_map, class_map`, `Codice di base, bdd100k`, `fixture`, `Codice di yolo`, `adapters/__init__.py`, `Codice di coco`, `CityscapesFormatAdapter`, `numpy`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `_adattatore_coco` be split into smaller, more focused modules?**
  _Cohesion score 0.13012477718360071 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `detectors/base.py`, `Codice di validation`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di jsonl, errors`, `Codice di yolo`, `DetectorAdapter`, `adapters/__init__.py`, `Codice di coco`, `RunMetadata`, `.from_jsonl`, `result_set.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09655172413793103 - nodes in this community are weakly interconnected._
- **Why does `DetectorAdapter` connect `ClassMap` to `PluginRegistry`, `test_detectors.py`, `detectors/base.py`, `.run`, `DetectorAdapter`, `test_pipeline_commands.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._