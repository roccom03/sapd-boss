# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 69 files · ~33,496 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1083 nodes · 2479 edges · 59 communities (38 shown, 21 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 94 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e21ba63c`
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
- Codice di base, bdd100k
- SchemaValidationError
- Codice di jsonl, errors
- ClassMap
- reproduce.py
- test_reproduce.py
- .get
- Codice di yolo
- DetectorAdapter
- adapters/__init__.py
- test_metrics.py
- Codice di coco
- .to_common
- boss_bench/application/__init__.py
- metrics/__init__.py
- numpy
- perturbations/__init__.py
- detectors/base.py
- config.py
- cli.py
- environment.py
- test_validation.py
- .run
- _bdd
- metrics/coco.py
- .from_directory
- _immagine
- coco_eval
- UltralyticsDetector
- calibration.py
- test_pipeline_commands.py
- componenti
- test_riproducibilita.py
- componenti
- MetricRegistry
- radice
- run_experiments
- TorchvisionDetector
- _yolo
- EvaluatorFinto
- check_inputs

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 28 edges
4. `componenti()` - 27 edges
5. `reproduce()` - 24 edges
6. `DetectorAdapter` - 22 edges
7. `Components` - 21 edges
8. `MetricResult` - 21 edges
9. `DatasetAdapter` - 21 edges
10. `Metric` - 19 edges

## Surprising Connections (you probably didn't know these)
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_configurazione_del_repository()` --uses--> `Components`  [INFERRED]
  tests/unit/application/test_registries.py → src/boss_bench/application/commands.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_esempio_valido_si_rilegge_identico()` --calls--> `dumps_record()`  [INFERRED]
  tests/unit/schema/test_result_set.py → src/boss_bench/schema/jsonl.py

## Import Cycles
- None detected.

## Communities (59 total, 21 thin omitted)

### Community 0 - "_adattatore_coco"
Cohesion: 0.10
Nodes (30): _adattatore_coco(), _cityscapes(), _coco(), _exdark_con_lista(), test_bdd100k_cartelle_mancanti(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_cityscapes_annotazione_mancante() (+22 more)

### Community 1 - "registries.py"
Cohesion: 0.20
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.07
Nodes (29): _carica(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi() (+21 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (21): test_yolov8n_su_exdark_vero(), test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze() (+13 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.08
Nodes (22): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+14 more)

### Community 5 - "Codice di validation"
Cohesion: 0.10
Nodes (13): checked(), _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate() (+5 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.09
Nodes (8): condition_label(), Detection, MetricResult, perturbations_to_list(), _check_latency(), _Metric, _Prediction, ResultSet

### Community 7 - "Codice di base, bdd100k"
Cohesion: 0.08
Nodes (7): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter, Sample

### Community 8 - "SchemaValidationError"
Cohesion: 0.10
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), RunMetadata (+1 more)

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.20
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_run_log_e_batch_runner()

### Community 10 - "ClassMap"
Cohesion: 0.17
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 11 - "reproduce.py"
Cohesion: 0.12
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.13
Nodes (20): Generatore, Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato(), test_fetch_weights_scarica_solo_i_mancanti(), test_piano_del_repository_valido() (+12 more)

### Community 16 - "adapters/__init__.py"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.08
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 20 - "boss_bench/application/__init__.py"
Cohesion: 0.18
Nodes (7): Command, Components, RunExperiment, ConfigLoader, Pipeline, DatasetRegistry, DetectorRegistry

### Community 21 - "metrics/__init__.py"
Cohesion: 0.19
Nodes (3): Metric, MapAt50_95, RelativeDrop

### Community 23 - "numpy"
Cohesion: 0.08
Nodes (24): test_condizioni_non_valide(), test_valori_non_validi(), test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), digest() (+16 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "detectors/base.py"
Cohesion: 0.16
Nodes (4): check_image(), check_weights(), sha256_of(), WeightsError

### Community 36 - "config.py"
Cohesion: 0.10
Nodes (11): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_chiavi_mancanti_e_tipo() (+3 more)

### Community 37 - "cli.py"
Cohesion: 0.17
Nodes (4): build_parser(), main(), report_generator(), test_cli_reproduce_senza_report_collegato()

### Community 38 - "environment.py"
Cohesion: 0.10
Nodes (5): ComponentNotAvailableError, config_hash(), git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.16
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - ".run"
Cohesion: 0.15
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 41 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 43 - ".from_directory"
Cohesion: 0.11
Nodes (3): MetricFactory, PerturbationBuilder, test_configurazione_del_repository()

### Community 44 - "_immagine"
Cohesion: 0.24
Nodes (10): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+2 more)

### Community 45 - "coco_eval"
Cohesion: 0.22
Nodes (3): coco_eval(), MapAt50, _value()

### Community 47 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.11
Nodes (13): DatasetFinto, ReteFinta, Rumore, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale() (+5 more)

### Community 49 - "componenti"
Cohesion: 0.11
Nodes (11): componenti(), Conteggio, RegistroMetriche, RegistroPerturbazioni, test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.53
Nodes (4): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file()

### Community 51 - "componenti"
Cohesion: 0.21
Nodes (9): yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati() (+1 more)

### Community 54 - "run_experiments"
Cohesion: 0.13
Nodes (4): run_experiments(), BatchRunner, RunLog, RunRecord

### Community 58 - "TorchvisionDetector"
Cohesion: 0.12
Nodes (3): build_model(), coco_categories(), TorchvisionDetector

### Community 59 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `registries.py`, `test_detectors.py`, `Codice di test_class_map, class_map`, `detectors/base.py`, `Codice di base, bdd100k`, `Codice di yolo`, `DetectorAdapter`, `adapters/__init__.py`, `UltralyticsDetector`, `Codice di coco`, `.to_common`, `numpy`, `TorchvisionDetector`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `_adattatore_coco` be split into smaller, more focused modules?**
  _Cohesion score 0.10317460317460317 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `detectors/base.py`, `config.py`, `Codice di validation`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di jsonl, errors`, `Codice di yolo`, `adapters/__init__.py`, `Codice di coco`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_detectors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0730804810360777 - nodes in this community are weakly interconnected._
- **Why does `DatasetAdapter` connect `Codice di base, bdd100k` to `.run`, `ClassMap`, `.get`, `Codice di yolo`, `adapters/__init__.py`, `test_pipeline_commands.py`, `Codice di coco`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._