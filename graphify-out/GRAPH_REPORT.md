# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 70 files · ~34,866 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1131 nodes · 2586 edges · 62 communities (37 shown, 25 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 104 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `aeef042a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- numpy
- pytest
- test_detectors.py
- Codice di test_class_map, class_map
- test_perturbations.py
- Codice di validation
- Codice di result_set, records
- pathlib
- SchemaValidationError
- boss_bench/schema/__init__.py
- ClassMap
- reproduce.py
- test_reproduce.py
- commands.py
- Codice di yolo
- detectors/base.py
- .__init__
- test_metrics.py
- Codice di coco
- ExperimentConfig
- .from_jsonl
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- .execute
- PluginRegistry
- _yolo_finto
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
- test_riproducibilita.py
- UnknownComponentError
- MetricRegistry
- UltralyticsDetector
- cli.py
- RunMetadata
- _carica
- Any
- torchvision_detector.py
- test_inner_applied_before_outer
- ModelloTorchvisionFinto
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
- `_due_volte()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_yolov8n_su_exdark_vero()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `_perturbata()` --calls--> `image_rng()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/pipeline.py

## Import Cycles
- None detected.

## Communities (62 total, 25 thin omitted)

### Community 0 - "numpy"
Cohesion: 0.18
Nodes (8): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code()

### Community 1 - "pytest"
Cohesion: 0.11
Nodes (12): test_run_log_e_batch_runner(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio() (+4 more)

### Community 2 - "test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (21): UnmappedClassError, test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze() (+13 more)

### Community 4 - "test_perturbations.py"
Cohesion: 0.14
Nodes (14): test_condizioni_non_valide(), test_valori_non_validi(), digest(), image(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image() (+6 more)

### Community 5 - "Codice di validation"
Cohesion: 0.18
Nodes (9): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_record() (+1 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.09
Nodes (6): Detection, MetricResult, _check_latency(), _Metric, _Prediction, ResultSet

### Community 7 - "pathlib"
Cohesion: 0.11
Nodes (8): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), FoggyCityscapesAdapter, boxes_from_bbgt(), _clip(), HomeObjectsAdapter

### Community 8 - "SchemaValidationError"
Cohesion: 0.17
Nodes (7): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text()

### Community 9 - "boss_bench/schema/__init__.py"
Cohesion: 0.16
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), condition_label(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "ClassMap"
Cohesion: 0.15
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 11 - "reproduce.py"
Cohesion: 0.12
Nodes (11): ConfigError, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce() (+3 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.11
Nodes (27): componenti(), Generatore, radice(), Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto() (+19 more)

### Community 13 - "commands.py"
Cohesion: 0.14
Nodes (5): Command, Components, RunExperiment, ConfigLoader, Pipeline

### Community 15 - "detectors/base.py"
Cohesion: 0.18
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 16 - ".__init__"
Cohesion: 0.08
Nodes (6): _check_values(), boxes_from_instance_ids(), CityscapesFormatAdapter, _check_values(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.12
Nodes (8): _names(), _non_negative_int(), parse_conditions(), parse_experiments(), test_chiavi_mancanti_e_tipo(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_hash_stabile_e_sensibile(), test_lettura_file()

### Community 20 - ".from_jsonl"
Cohesion: 0.15
Nodes (3): checked(), validate_file(), test_andata_e_ritorno_jsonl_utf8()

### Community 23 - "test_records.py"
Cohesion: 0.08
Nodes (21): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+13 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.17
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 37 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 38 - "commands.py"
Cohesion: 0.10
Nodes (7): ExperimentConfig, read_experiments(), library_versions(), seed_everything(), DatasetRegistry, DetectorRegistry, check_components()

### Community 39 - "test_validation.py"
Cohesion: 0.08
Nodes (21): config_hash(), _repo(), _script(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), _metti() (+13 more)

### Community 40 - "pipeline.py"
Cohesion: 0.17
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 44 - "test_adapters.py"
Cohesion: 0.07
Nodes (57): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), _coco(), _distingue_maiuscole(), _exdark() (+49 more)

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

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.11
Nodes (16): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+8 more)

### Community 54 - "cli.py"
Cohesion: 0.11
Nodes (6): build_parser(), main(), report_generator(), run_experiments(), BatchRunner, RunLog

### Community 55 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 56 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 61 - "ModelloTorchvisionFinto"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

## Knowledge Gaps
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `numpy`, `Codice di test_class_map, class_map`, `PluginRegistry`, `pathlib`, `commands.py`, `Codice di yolo`, `detectors/base.py`, `.__init__`, `DetectorAdapter`, `Codice di coco`, `test_pipeline_commands.py`, `UltralyticsDetector`, `_carica`, `torchvision_detector.py`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.11333333333333333 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `Codice di validation`, `Codice di result_set, records`, `pathlib`, `SchemaValidationError`, `boss_bench/schema/__init__.py`, `reproduce.py`, `Codice di yolo`, `detectors/base.py`, `.__init__`, `DetectorAdapter`, `Codice di coco`, `.from_jsonl`, `RunMetadata`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_class_map, class_map` be split into smaller, more focused modules?**
  _Cohesion score 0.05550416281221091 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di result_set, records` to `Codice di validation`, `pipeline.py`, `boss_bench/schema/__init__.py`, `SchemaValidationError`, `.from_jsonl`, `test_records.py`, `RunMetadata`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._