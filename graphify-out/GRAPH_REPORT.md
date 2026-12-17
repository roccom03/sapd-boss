# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 70 files · ~34,866 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1133 nodes · 2590 edges · 72 communities (43 shown, 29 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 108 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fbb9b742`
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
- ClassMap
- reproduce.py
- test_reproduce.py
- test_registries.py
- Codice di yolo
- json
- .__init__
- test_metrics.py
- Codice di coco
- ExperimentConfig
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- .execute
- PluginRegistry
- _yolo_finto
- commands.py
- test_validation.py
- boss_bench/application/__init__.py
- SchemaValidationError
- pytest
- check_components
- test_adapters.py
- coco_eval
- DetectorAdapter
- numpy
- test_pipeline_commands.py
- componenti
- test_riproducibilita.py
- RunRecord
- MetricRegistry
- UltralyticsDetector
- .run
- RunMetadata
- _carica
- Any
- torchvision_detector.py
- DatasetRegistry
- .from_file
- TorchvisionDetector
- componenti
- test_config.py
- _yolo
- _cityscapes
- DetectorRegistry
- _carica
- YoloFinto
- test_inner_applied_before_outer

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
- `_due_volte()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_yolov8n_su_exdark_vero()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `_perturbata()` --calls--> `image_rng()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/pipeline.py

## Import Cycles
- None detected.

## Communities (72 total, 29 thin omitted)

### Community 0 - "test_adapters.py"
Cohesion: 0.11
Nodes (26): _adattatore_coco(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _coco(), _exdark_con_lista() (+18 more)

### Community 1 - "registries.py"
Cohesion: 0.21
Nodes (3): PluginRegistry, _torchvision(), _ultralytics()

### Community 2 - "test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (22): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "test_perturbations.py"
Cohesion: 0.14
Nodes (11): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni() (+3 more)

### Community 5 - "Codice di validation"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.08
Nodes (10): condition_label(), Detection, MetricResult, perturbations_to_list(), _check_latency(), _Metric, _Prediction, ResultSet (+2 more)

### Community 7 - "pathlib"
Cohesion: 0.14
Nodes (3): DatasetAdapter, Bdd100kAdapter, boxes_from_bdd_label()

### Community 8 - "SchemaValidationError"
Cohesion: 0.12
Nodes (7): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text()

### Community 9 - "boss_bench/schema/__init__.py"
Cohesion: 0.13
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_run_experiment_scrive_risultati_validi(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "ClassMap"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 11 - "reproduce.py"
Cohesion: 0.14
Nodes (9): download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan, ReproductionResult (+1 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.11
Nodes (22): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_cli_reproduce_senza_report_collegato(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato() (+14 more)

### Community 13 - "test_registries.py"
Cohesion: 0.10
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 15 - "json"
Cohesion: 0.13
Nodes (9): config_hash(), _repo(), _script(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), test_hash_stabile_e_sensibile() (+1 more)

### Community 16 - ".__init__"
Cohesion: 0.21
Nodes (4): boxes_from_bbgt(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.08
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.19
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 21 - "metrics/__init__.py"
Cohesion: 0.08
Nodes (12): check_inputs(), iou(), Metric, ExpectedCalibrationError, match_detections(), MapAt50, MapAt50_95, RecallBySize (+4 more)

### Community 23 - "test_records.py"
Cohesion: 0.12
Nodes (16): test_condizioni_non_valide(), test_valori_non_validi(), digest(), image(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity() (+8 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.16
Nodes (7): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments()

### Community 37 - "_yolo_finto"
Cohesion: 0.13
Nodes (6): build_parser(), main(), report_generator(), run_experiments(), BatchRunner, RunLog

### Community 38 - "commands.py"
Cohesion: 0.13
Nodes (4): Command, git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "boss_bench/application/__init__.py"
Cohesion: 0.18
Nodes (6): Components, RunExperiment, ConfigLoader, image_rng(), Pipeline, check_datasets()

### Community 41 - "SchemaValidationError"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 42 - "pytest"
Cohesion: 0.16
Nodes (13): test_bdd100k_cartelle_mancanti(), test_load_image_mancante(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_metric_result_valido_e_andata_ritorno() (+5 more)

### Community 43 - "check_components"
Cohesion: 0.22
Nodes (3): ComponentNotAvailableError, check_components(), test_check_components_crea_ogni_combinazione_una_volta()

### Community 44 - "test_adapters.py"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 47 - "numpy"
Cohesion: 0.21
Nodes (9): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto() (+1 more)

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.07
Nodes (21): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+13 more)

### Community 49 - "componenti"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.18
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 53 - "UltralyticsDetector"
Cohesion: 0.36
Nodes (9): _bdd(), _bdd_etichetta(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro(), test_bdd100k_nome_e_json_non_validi() (+1 more)

### Community 54 - ".run"
Cohesion: 0.11
Nodes (4): MetricFactory, PerturbationBuilder, Evaluator, Perturbation

### Community 56 - "_carica"
Cohesion: 0.22
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 58 - "torchvision_detector.py"
Cohesion: 0.11
Nodes (4): _check_values(), _check_values(), ClassMap, UnmappedClassError

### Community 62 - "componenti"
Cohesion: 0.21
Nodes (8): componenti(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), test_check_datasets(), test_reproduce_metrica_sconosciuta_si_ferma_prima_degli_esperimenti(), test_reproduce_output_dir_fuori_da_results()

### Community 64 - "test_config.py"
Cohesion: 0.29
Nodes (3): test_chiavi_mancanti_e_tipo(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file()

### Community 65 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 66 - "_cityscapes"
Cohesion: 0.29
Nodes (7): _cityscapes(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_foggy_cityscapes(), test_foggy_cityscapes_beta_non_valido()

### Community 68 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `torchvision_detector.py` to `test_adapters.py`, `registries.py`, `Codice di test_class_map, class_map`, `.execute`, `_carica`, `.from_file`, `pathlib`, `ClassMap`, `test_adapters.py`, `Codice di yolo`, `.__init__`, `Codice di coco`, `ExperimentConfig`, `Any`, `.from_file`, `TorchvisionDetector`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11363636363636363 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `.execute`, `PluginRegistry`, `Codice di validation`, `Codice di result_set, records`, `pathlib`, `boss_bench/schema/__init__.py`, `Codice di yolo`, `DetectorAdapter`, `Codice di coco`, `ExperimentConfig`, `RunMetadata`, `torchvision_detector.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_class_map, class_map` be split into smaller, more focused modules?**
  _Cohesion score 0.059800664451827246 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `SchemaValidationError`, `boss_bench/schema/__init__.py`, `coco_eval`, `test_pipeline_commands.py`, `test_metrics.py`, `metrics/__init__.py`, `check_inputs`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._