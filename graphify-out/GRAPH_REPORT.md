# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 69 files · ~34,269 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1104 nodes · 2540 edges · 64 communities (42 shown, 22 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 113 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4eacd505`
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
- boss_bench/schema/__init__.py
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
- detectors/base.py
- Metric
- test_perturbations.py
- perturbations/__init__.py
- DetectorAdapter
- config.py
- cli.py
- environment.py
- test_validation.py
- commands.py
- torch
- metrics/coco.py
- Components
- bus
- coco_eval
- RunMetadata
- metrics/__init__.py
- test_pipeline_commands.py
- finti.py
- yaml_esperimento
- .from_jsonl
- MetricRegistry
- json
- PerturbationBuilder
- load_image
- _exdark
- UltralyticsDetector
- ClassMap
- SchemaValidationError
- _adattatore_coco
- .from_file
- componenti
- check_inputs

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `componenti()` - 30 edges
4. `ResultSet` - 28 edges
5. `reproduce()` - 25 edges
6. `Components` - 23 edges
7. `MetricResult` - 22 edges
8. `DetectorAdapter` - 22 edges
9. `DatasetAdapter` - 21 edges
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
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py

## Import Cycles
- None detected.

## Communities (64 total, 22 thin omitted)

### Community 0 - "test_adapters.py"
Cohesion: 0.14
Nodes (19): _adattatore_yolo(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), test_cityscapes_annotazione_mancante() (+11 more)

### Community 1 - "registries.py"
Cohesion: 0.10
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.11
Nodes (19): ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+11 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (19): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+11 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.08
Nodes (20): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+12 more)

### Community 5 - "Codice di validation"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 8 - "SchemaValidationError"
Cohesion: 0.17
Nodes (8): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.24
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "CityscapesFormatAdapter"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.12
Nodes (12): RunLog, RunRecord, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator (+4 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (20): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato(), test_fetch_weights_scarica_solo_i_mancanti() (+12 more)

### Community 13 - "pytest"
Cohesion: 0.12
Nodes (19): test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry(), test_rete_registrata_da_fuori_ed_errori(), test_read_plan_file_mancante(), test_read_plan_yaml_rotto() (+11 more)

### Community 15 - "result_set.py"
Cohesion: 0.18
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 16 - ".__init__"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.08
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "detectors/base.py"
Cohesion: 0.18
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 21 - "Metric"
Cohesion: 0.19
Nodes (3): Metric, MapAt50_95, RelativeDrop

### Community 23 - "test_perturbations.py"
Cohesion: 0.07
Nodes (24): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), digest() (+16 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "DetectorAdapter"
Cohesion: 0.10
Nodes (3): check_image(), DetectorAdapter, TorchvisionDetector

### Community 36 - "config.py"
Cohesion: 0.12
Nodes (9): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+1 more)

### Community 37 - "cli.py"
Cohesion: 0.10
Nodes (7): build_parser(), main(), report_generator(), run_experiments(), BatchRunner, test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

### Community 38 - "environment.py"
Cohesion: 0.19
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.13
Nodes (13): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+5 more)

### Community 40 - "commands.py"
Cohesion: 0.09
Nodes (7): Command, RunExperiment, ConfigLoader, Evaluator, image_rng(), Perturbation, Pipeline

### Community 41 - "torch"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 43 - "Components"
Cohesion: 0.16
Nodes (7): ComponentNotAvailableError, Components, check_components(), test_configurazione_del_repository(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati()

### Community 44 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 45 - "coco_eval"
Cohesion: 0.22
Nodes (3): coco_eval(), MapAt50, _value()

### Community 46 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 47 - "metrics/__init__.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.09
Nodes (17): DatasetFinto, EvaluatorFinto, ReteFinta, _Conta, _ContaRilevamenti, _meta(), _SoloCani, test_ambiente() (+9 more)

### Community 49 - "finti.py"
Cohesion: 0.14
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 50 - "yaml_esperimento"
Cohesion: 0.20
Nodes (9): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_config_loader(), test_run_experiments_e_registro_predefinito() (+1 more)

### Community 53 - "json"
Cohesion: 0.18
Nodes (13): test_run_log_e_batch_runner(), _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante() (+5 more)

### Community 56 - "_exdark"
Cohesion: 0.24
Nodes (10): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+2 more)

### Community 58 - "ClassMap"
Cohesion: 0.13
Nodes (3): ClassMap, UnmappedClassError, test_from_directory()

### Community 60 - "_adattatore_coco"
Cohesion: 0.24
Nodes (11): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto(), test_coco_immagine_mancante() (+3 more)

### Community 61 - ".from_file"
Cohesion: 0.22
Nodes (4): coco_categories(), _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 62 - "componenti"
Cohesion: 0.32
Nodes (7): componenti(), _config(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `test_adapters.py`, `registries.py`, `Codice di test_class_map, class_map`, `DetectorAdapter`, `boss_bench/schema/__init__.py`, `CityscapesFormatAdapter`, `bus`, `Codice di yolo`, `.__init__`, `Codice di coco`, `detectors/base.py`, `load_image`, `UltralyticsDetector`, `.from_file`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14333333333333334 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `DetectorAdapter`, `Codice di validation`, `Codice di result_set, records`, `boss_bench/schema/__init__.py`, `SchemaValidationError`, `Codice di jsonl, errors`, `Codice di yolo`, `result_set.py`, `.__init__`, `RunMetadata`, `Codice di coco`, `detectors/base.py`, `.from_jsonl`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09759759759759759 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `boss_bench/schema/__init__.py`, `SchemaValidationError`, `coco_eval`, `metrics/__init__.py`, `result_set.py`, `test_metrics.py`, `test_pipeline_commands.py`, `check_inputs`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._