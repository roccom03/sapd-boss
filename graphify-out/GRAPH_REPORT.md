# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- 71 files · ~36,462 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1166 nodes · 2680 edges · 66 communities (49 shown, 17 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 106 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c8848325`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _adattatore_coco
- PluginRegistry
- CityscapesFormatAdapter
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
- load_image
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
- Components
- YoloFormatAdapter
- test_adapters.py
- test_inner_applied_before_outer
- ClassMap
- ExperimentConfig
- numpy
- RunRecord
- componenti
- check_inputs
- schema/conftest.py
- _acdc

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 44 edges
3. `componenti()` - 30 edges
4. `ResultSet` - 28 edges
5. `reproduce()` - 25 edges
6. `DetectorAdapter` - 22 edges
7. `MetricResult` - 22 edges
8. `DatasetAdapter` - 22 edges
9. `Components` - 19 edges
10. `Metric` - 19 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `_perturbata()` --calls--> `image_rng()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/pipeline.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (66 total, 17 thin omitted)

### Community 0 - "_adattatore_coco"
Cohesion: 0.20
Nodes (12): _adattatore_coco(), _coco(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto(), test_coco_immagine_mancante() (+4 more)

### Community 1 - "PluginRegistry"
Cohesion: 0.09
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "CityscapesFormatAdapter"
Cohesion: 0.14
Nodes (4): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "test_perturbations.py"
Cohesion: 0.24
Nodes (9): _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato() (+1 more)

### Community 5 - "Codice di validation"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.12
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 7 - "pathlib"
Cohesion: 0.14
Nodes (5): DatasetAdapter, load_image(), boxes_from_bdd_label(), boxes_from_bbgt(), _clip()

### Community 8 - "SchemaValidationError"
Cohesion: 0.16
Nodes (4): SchemaValidationError, _is_number(), _require_finite(), _require_text()

### Community 9 - "boss_bench/schema/__init__.py"
Cohesion: 0.20
Nodes (5): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.13
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_reproduce_senza_report_collegato() (+16 more)

### Community 13 - "test_registries.py"
Cohesion: 0.10
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 14 - "Perturbation"
Cohesion: 0.15
Nodes (3): MetricFactory, PerturbationBuilder, Perturbation

### Community 15 - "test_estrai_metriche.py"
Cohesion: 0.22
Nodes (8): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), test_run_log_e_batch_runner()

### Community 16 - ".__init__"
Cohesion: 0.20
Nodes (4): _check_values(), _check_values(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.12
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.07
Nodes (6): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "boss_bench/application/__init__.py"
Cohesion: 0.18
Nodes (3): Evaluator, image_rng(), Pipeline

### Community 21 - "metrics/__init__.py"
Cohesion: 0.19
Nodes (3): Metric, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.20
Nodes (9): digest(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched(), test_registry_errors(), test_same_seed_same_image() (+1 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "_immagine"
Cohesion: 0.17
Nodes (15): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+7 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.16
Nodes (8): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader, test_piano_del_repository_valido()

### Community 37 - "_yolo_finto"
Cohesion: 0.11
Nodes (6): build_parser(), main(), report_generator(), run_experiments(), BatchRunner, RunLog

### Community 38 - "environment.py"
Cohesion: 0.12
Nodes (5): Command, RunExperiment, git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.17
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 41 - "Detection"
Cohesion: 0.22
Nodes (3): Detection, _check_latency(), _Prediction

### Community 42 - "pytest"
Cohesion: 0.21
Nodes (8): test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_metric_result_valido_e_andata_ritorno(), test_normalize_perturbations_non_valide(), test_run_metadata_from_dict_campo_mancante(), test_sample_non_valido()

### Community 44 - "parametrize"
Cohesion: 0.14
Nodes (10): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_annotazioni_non_valide() (+2 more)

### Community 45 - "coco_eval"
Cohesion: 0.22
Nodes (3): coco_eval(), MapAt50, _value()

### Community 46 - "RunMetadata"
Cohesion: 0.13
Nodes (5): _check_keys(), _is_int(), normalize_perturbations(), RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6()

### Community 47 - "test_detectors.py"
Cohesion: 0.06
Nodes (34): build_model(), coco_categories(), bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta (+26 more)

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.07
Nodes (22): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+14 more)

### Community 49 - "componenti"
Cohesion: 0.17
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.18
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 51 - ".from_jsonl"
Cohesion: 0.20
Nodes (3): perturbations_to_list(), checked(), test_esempio_valido_si_rilegge_identico()

### Community 53 - "UltralyticsDetector"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 54 - "Components"
Cohesion: 0.16
Nodes (3): ComponentNotAvailableError, Components, check_components()

### Community 56 - "test_adapters.py"
Cohesion: 0.10
Nodes (25): _adattatore_yolo(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), test_acdc_base_name() (+17 more)

### Community 58 - "ClassMap"
Cohesion: 0.09
Nodes (3): ClassMap, UnmappedClassError, TorchvisionDetector

### Community 59 - "ExperimentConfig"
Cohesion: 0.15
Nodes (3): ExperimentConfig, config_hash(), test_hash_stabile_e_sensibile()

### Community 60 - "numpy"
Cohesion: 0.18
Nodes (8): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code(), test_wrong_image_rejected(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_sample_valido()

### Community 62 - "componenti"
Cohesion: 0.14
Nodes (8): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice(), test_reproduce_output_dir_fuori_da_results()

### Community 64 - "schema/conftest.py"
Cohesion: 0.24
Nodes (4): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido()

### Community 65 - "_acdc"
Cohesion: 0.28
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `Codice di test_class_map, class_map`, `pathlib`, `load_image`, `test_detectors.py`, `.__init__`, `CocoAdapter`, `DetectorAdapter`, `YoloFormatAdapter`, `test_adapters.py`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `HomeObjectsAdapter`) actually correct?**
  _`ClassMap` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09206349206349207 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `PluginRegistry`, `Codice di validation`, `Codice di result_set, records`, `pathlib`, `boss_bench/schema/__init__.py`, `Detection`, `load_image`, `RunMetadata`, `.__init__`, `CocoAdapter`, `DetectorAdapter`, `.from_jsonl`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `CityscapesFormatAdapter` be split into smaller, more focused modules?**
  _Cohesion score 0.14166666666666666 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `calibration.py`, `Detection`, `boss_bench/schema/__init__.py`, `SchemaValidationError`, `coco_eval`, `RunMetadata`, `test_pipeline_commands.py`, `test_metrics.py`, `check_inputs`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._