# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 70 files · ~34,527 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1117 nodes · 2560 edges · 66 communities (43 shown, 23 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 100 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4eacd505`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_detectors.py
- test_registries.py
- ReteFinta
- Codice di test_class_map, class_map
- test_records.py
- Codice di validation
- Codice di result_set, records
- boss_bench/schema/__init__.py
- SchemaValidationError
- json
- ClassMap
- reproduce.py
- test_reproduce.py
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
- ReteFinta
- test_result_set.py
- commands.py
- test_validation.py
- pipeline.py
- SchemaValidationError
- metrics/coco.py
- DatasetRegistry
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
- _adattatore_coco
- .from_file
- _bdd
- result_set.py
- main
- TorchvisionDetector
- check_inputs
- .__init__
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
10. `ConfigError` - 18 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_run_experiments_e_registro_predefinito()` --calls--> `run_experiments()`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/cli.py

## Import Cycles
- None detected.

## Communities (66 total, 23 thin omitted)

### Community 0 - "test_detectors.py"
Cohesion: 0.18
Nodes (16): test_boxes_from_instance_ids(), bus(), cmap(), immagine(), _risultato_yolo(), test_check_weights(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie() (+8 more)

### Community 1 - "test_registries.py"
Cohesion: 0.05
Nodes (17): MetricFactory, PerturbationBuilder, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice() (+9 more)

### Community 2 - "ReteFinta"
Cohesion: 0.14
Nodes (10): ReteFinta, test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida(), test_predict_riquadro_non_valido_interrompe() (+2 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "test_records.py"
Cohesion: 0.23
Nodes (7): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_sample_non_valido(), test_sample_valido()

### Community 5 - "Codice di validation"
Cohesion: 0.18
Nodes (9): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_record() (+1 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 7 - "boss_bench/schema/__init__.py"
Cohesion: 0.12
Nodes (5): DatasetAdapter, load_image(), Bdd100kAdapter, FoggyCityscapesAdapter, boxes_from_bbgt()

### Community 8 - "SchemaValidationError"
Cohesion: 0.16
Nodes (8): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_detection_valida_e_andata_ritorno(), test_metric_result_valido_e_andata_ritorno()

### Community 9 - "json"
Cohesion: 0.10
Nodes (14): config_hash(), dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _repo(), _script() (+6 more)

### Community 10 - "ClassMap"
Cohesion: 0.16
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 11 - "reproduce.py"
Cohesion: 0.12
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido() (+16 more)

### Community 15 - "detectors/base.py"
Cohesion: 0.16
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 16 - "adapters/__init__.py"
Cohesion: 0.24
Nodes (3): _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "ExperimentConfig"
Cohesion: 0.17
Nodes (7): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments()

### Community 20 - ".from_jsonl"
Cohesion: 0.14
Nodes (4): perturbations_to_list(), checked(), validate_file(), test_andata_e_ritorno_jsonl_utf8()

### Community 23 - "numpy"
Cohesion: 0.06
Nodes (23): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_hash_stabile_e_sensibile(), test_lettura_file(), test_valori_non_validi(), digest(), image() (+15 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "ReteFinta"
Cohesion: 0.11
Nodes (11): DatasetFinto, ReteFinta, Rumore, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale(), __init__() (+3 more)

### Community 37 - "test_result_set.py"
Cohesion: 0.13
Nodes (12): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 38 - "commands.py"
Cohesion: 0.09
Nodes (10): Command, ComponentNotAvailableError, Components, RunExperiment, git_commit(), library_versions(), seed_everything(), ConfigLoader (+2 more)

### Community 39 - "test_validation.py"
Cohesion: 0.14
Nodes (17): test_bdd100k_cartelle_mancanti(), test_boxes_from_instance_ids_errori(), test_load_image_mancante(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante() (+9 more)

### Community 40 - "pipeline.py"
Cohesion: 0.16
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 41 - "SchemaValidationError"
Cohesion: 0.12
Nodes (3): boxes_from_bdd_label(), SchemaValidationError, Sample

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 43 - "DatasetRegistry"
Cohesion: 0.12
Nodes (4): DatasetRegistry, DetectorRegistry, UnknownComponentError, UnmappedClassError

### Community 44 - "test_adapters.py"
Cohesion: 0.13
Nodes (22): _adattatore_yolo(), _cityscapes(), _exdark_con_lista(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images() (+14 more)

### Community 45 - "coco_eval"
Cohesion: 0.18
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 47 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.12
Nodes (11): EvaluatorFinto, _config(), _Conta, _ContaRilevamenti, _SoloCani, test_ambiente(), test_pipeline_pulito_con_metriche(), test_pipeline_valuta_solo_le_classi_annotate() (+3 more)

### Community 49 - "componenti"
Cohesion: 0.17
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 50 - "componenti"
Cohesion: 0.15
Nodes (10): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_config_loader(), test_run_experiments_e_registro_predefinito() (+2 more)

### Community 53 - "UltralyticsDetector"
Cohesion: 0.15
Nodes (4): UltralyticsDetector, _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 54 - "cli.py"
Cohesion: 0.09
Nodes (5): report_generator(), run_experiments(), BatchRunner, RunLog, RunRecord

### Community 55 - "RunMetadata"
Cohesion: 0.16
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 56 - "_exdark"
Cohesion: 0.22
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 57 - "_adattatore_coco"
Cohesion: 0.21
Nodes (12): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+4 more)

### Community 58 - ".from_file"
Cohesion: 0.14
Nodes (5): build_model(), coco_categories(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 59 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 60 - "result_set.py"
Cohesion: 0.19
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 61 - "main"
Cohesion: 0.25
Nodes (4): build_parser(), main(), test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `.__init__`, `test_registries.py`, `test_detectors.py`, `Codice di test_class_map, class_map`, `boss_bench/schema/__init__.py`, `Codice di yolo`, `detectors/base.py`, `adapters/__init__.py`, `DetectorAdapter`, `Codice di coco`, `CityscapesFormatAdapter`, `UltralyticsDetector`, `.from_file`, `TorchvisionDetector`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `CityscapesFormatAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05429864253393665 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `SchemaValidationError`, `coco_eval`, `calibration.py`, `test_pipeline_commands.py`, `test_metrics.py`, `metrics/__init__.py`, `result_set.py`, `check_inputs`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `ReteFinta` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `.__init__`, `Codice di validation`, `Codice di result_set, records`, `boss_bench/schema/__init__.py`, `SchemaValidationError`, `json`, `Codice di yolo`, `detectors/base.py`, `DetectorAdapter`, `Codice di coco`, `.from_jsonl`, `metrics/__init__.py`, `RunMetadata`, `result_set.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._