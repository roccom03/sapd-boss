# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- 72 files · ~37,631 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1200 nodes · 2756 edges · 68 communities (44 shown, 24 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 109 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3d3e96f6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- torch
- PluginRegistry
- Sample
- Codice di test_class_map, class_map
- test_perturbations.py
- Codice di validation
- Codice di result_set, records
- pathlib
- SchemaValidationError
- result_set.py
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- test_registries.py
- Perturbation
- test_estrai_metriche.py
- .__init__
- test_metrics.py
- CocoAdapter
- DetectorAdapter
- boss_bench/application/__init__.py
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- _immagine
- PluginRegistry
- _yolo_finto
- environment.py
- test_validation.py
- calibration.py
- Detection
- pytest
- registries.py
- parametrize
- coco_eval
- RunMetadata
- test_detectors.py
- test_pipeline_commands.py
- componenti
- test_riproducibilita.py
- .from_jsonl
- MetricRegistry
- UltralyticsDetector
- .run
- YoloFormatAdapter
- test_adapters.py
- test_inner_applied_before_outer
- ClassMap
- _yolo_finto
- _yolo
- commands.py
- componenti
- miss_rate.py
- MapAt50BySize
- _acdc
- bus
- _carica

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 44 edges
3. `componenti()` - 30 edges
4. `ResultSet` - 28 edges
5. `reproduce()` - 25 edges
6. `MetricResult` - 24 edges
7. `DetectorAdapter` - 22 edges
8. `Metric` - 22 edges
9. `DatasetAdapter` - 22 edges
10. `Detection` - 20 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (68 total, 24 thin omitted)

### Community 0 - "torch"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 1 - "PluginRegistry"
Cohesion: 0.09
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "Sample"
Cohesion: 0.12
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, Sample

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "test_perturbations.py"
Cohesion: 0.13
Nodes (13): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni() (+5 more)

### Community 5 - "Codice di validation"
Cohesion: 0.13
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 9 - "result_set.py"
Cohesion: 0.14
Nodes (10): _check_keys(), _is_int(), _is_number(), MetricResult, normalize_perturbations(), perturbations_to_list(), _require_finite(), _check_latency() (+2 more)

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.14
Nodes (8): download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan, _trial_dir()

### Community 12 - "test_reproduce.py"
Cohesion: 0.13
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato() (+16 more)

### Community 13 - "test_registries.py"
Cohesion: 0.10
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 15 - "test_estrai_metriche.py"
Cohesion: 0.11
Nodes (14): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive() (+6 more)

### Community 16 - ".__init__"
Cohesion: 0.11
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.08
Nodes (20): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+12 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.12
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.05
Nodes (8): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, coco_categories(), TorchvisionDetector, UltralyticsDetector

### Community 20 - "boss_bench/application/__init__.py"
Cohesion: 0.18
Nodes (6): Components, RunExperiment, ConfigLoader, image_rng(), Pipeline, check_datasets()

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.13
Nodes (15): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), digest(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image() (+7 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "_immagine"
Cohesion: 0.17
Nodes (15): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+7 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.12
Nodes (9): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+1 more)

### Community 37 - "_yolo_finto"
Cohesion: 0.13
Nodes (6): build_parser(), main(), report_generator(), run_experiments(), test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

### Community 38 - "environment.py"
Cohesion: 0.19
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.16
Nodes (15): test_bdd100k_cartelle_mancanti(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto() (+7 more)

### Community 40 - "calibration.py"
Cohesion: 0.16
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 42 - "pytest"
Cohesion: 0.17
Nodes (9): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_from_dict_campo_mancante(), test_sample_non_valido() (+1 more)

### Community 43 - "registries.py"
Cohesion: 0.13
Nodes (4): Bdd100kAdapter, CityscapesAdapter, FoggyCityscapesAdapter, UnmappedClassError

### Community 44 - "parametrize"
Cohesion: 0.15
Nodes (9): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_read_image_list_errori() (+1 more)

### Community 47 - "test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (22): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+14 more)

### Community 49 - "componenti"
Cohesion: 0.17
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.18
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 53 - "UltralyticsDetector"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 54 - ".run"
Cohesion: 0.12
Nodes (4): Evaluator, Perturbation, check_components(), test_check_components_crea_ogni_combinazione_una_volta()

### Community 56 - "test_adapters.py"
Cohesion: 0.09
Nodes (30): _adattatore_coco(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _coco() (+22 more)

### Community 59 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 60 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 61 - "commands.py"
Cohesion: 0.10
Nodes (6): BatchRunner, Command, ComponentNotAvailableError, RunLog, RunRecord, ReproductionResult

### Community 62 - "componenti"
Cohesion: 0.17
Nodes (6): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice()

### Community 63 - "miss_rate.py"
Cohesion: 0.11
Nodes (4): check_inputs(), box_area(), MissRate, MissRateLarge

### Community 65 - "_acdc"
Cohesion: 0.28
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 66 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 67 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `bus`, `Codice di test_class_map, class_map`, `_carica`, `pathlib`, `registries.py`, `.__init__`, `CocoAdapter`, `DetectorAdapter`, `YoloFormatAdapter`, `test_adapters.py`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `HomeObjectsAdapter`) actually correct?**
  _`ClassMap` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09206349206349207 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `Sample`, `Codice di validation`, `Codice di result_set, records`, `pathlib`, `result_set.py`, `Detection`, `RunMetadata`, `test_estrai_metriche.py`, `.__init__`, `CocoAdapter`, `DetectorAdapter`, `.from_jsonl`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Sample` be split into smaller, more focused modules?**
  _Cohesion score 0.11578947368421053 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `result_set.py` to `Codice di validation`, `Codice di result_set, records`, `calibration.py`, `Detection`, `coco_eval`, `test_metrics.py`, `miss_rate.py`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._