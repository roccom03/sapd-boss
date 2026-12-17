# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 67 files · ~31,132 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1015 nodes · 2275 edges · 66 communities (44 shown, 22 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 79 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2b1fca67`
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
- Codice di records, test_records
- Codice di jsonl, errors
- Codice di cityscapes, class_map
- result_set.py
- Codice di result_set, records
- Codice di base, bdd100k
- Codice di yolo
- Codice di records, result_set
- adapters/__init__.py
- test_metrics.py
- Codice di coco
- adapters/__init__.py
- boss_bench/application/__init__.py
- metrics/__init__.py
- numpy
- perturbations/__init__.py
- DetectorAdapter
- config.py
- cli.py
- commands.py
- test_validation.py
- .run
- test_reproduce.py
- metrics/coco.py
- .from_directory
- _immagine
- coco_eval
- test_config.py
- calibration.py
- test_pipeline_commands.py
- detectors/__init__.py
- test_riproducibilita.py
- componenti
- MetricRegistry
- finti.py
- run_experiments
- UltralyticsDetector
- .run
- TorchvisionDetector
- ._describe
- _yolo
- radice
- _carica
- .from_directory
- check_inputs
- test_inner_applied_before_outer

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 28 edges
4. `DetectorAdapter` - 22 edges
5. `MetricResult` - 21 edges
6. `DatasetAdapter` - 21 edges
7. `Metric` - 19 edges
8. `Components` - 18 edges
9. `Detection` - 17 edges
10. `Sample` - 17 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_configurazione_del_repository()` --uses--> `Components`  [INFERRED]
  tests/unit/application/test_registries.py → src/boss_bench/application/commands.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_espansione_reti_per_dataset_e_valori_predefiniti()` --calls--> `parse_experiments()`  [EXTRACTED]
  tests/unit/application/test_config.py → src/boss_bench/application/config.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [EXTRACTED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py

## Import Cycles
- None detected.

## Communities (66 total, 22 thin omitted)

### Community 0 - "_adattatore_coco"
Cohesion: 0.11
Nodes (31): _adattatore_coco(), _bdd(), _bdd_etichetta(), _cityscapes(), _coco(), test_bdd100k_argomenti_non_validi(), test_bdd100k_cartelle_mancanti(), test_bdd100k_classe_non_mappata_subito() (+23 more)

### Community 1 - "registries.py"
Cohesion: 0.08
Nodes (9): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, coco_categories() (+1 more)

### Community 2 - "test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.08
Nodes (21): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+13 more)

### Community 5 - "Codice di validation"
Cohesion: 0.17
Nodes (9): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_record() (+1 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.12
Nodes (5): condition_label(), MetricResult, _check_latency(), _Metric, ResultSet

### Community 7 - "Codice di base, bdd100k"
Cohesion: 0.16
Nodes (3): DatasetAdapter, load_image(), Sample

### Community 8 - "Codice di records, test_records"
Cohesion: 0.17
Nodes (4): SchemaValidationError, _is_number(), _require_finite(), _require_text()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 10 - "Codice di cityscapes, class_map"
Cohesion: 0.12
Nodes (8): ClassMap, UnmappedClassError, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), image()

### Community 11 - "result_set.py"
Cohesion: 0.15
Nodes (6): _check_keys(), Detection, _is_int(), normalize_perturbations(), _Prediction, test_metric_result_valido_e_andata_ritorno()

### Community 12 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (4): perturbations_to_list(), checked(), validate_file(), test_andata_e_ritorno_jsonl_utf8()

### Community 16 - "adapters/__init__.py"
Cohesion: 0.13
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 19 - "adapters/__init__.py"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 20 - "boss_bench/application/__init__.py"
Cohesion: 0.20
Nodes (5): Components, RunExperiment, ConfigLoader, image_rng(), Pipeline

### Community 21 - "metrics/__init__.py"
Cohesion: 0.19
Nodes (3): Metric, MapAt50_95, RelativeDrop

### Community 23 - "numpy"
Cohesion: 0.13
Nodes (15): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), digest(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image() (+7 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "DetectorAdapter"
Cohesion: 0.06
Nodes (7): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, TorchvisionDetector, UltralyticsDetector

### Community 36 - "config.py"
Cohesion: 0.23
Nodes (6): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments()

### Community 37 - "cli.py"
Cohesion: 0.14
Nodes (5): build_parser(), main(), run_experiments(), BatchRunner, RunLog

### Community 38 - "commands.py"
Cohesion: 0.17
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.13
Nodes (16): test_run_log_e_batch_runner(), test_coco_elenco_mancante(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo() (+8 more)

### Community 40 - ".run"
Cohesion: 0.12
Nodes (3): ComponentNotAvailableError, Evaluator, Perturbation

### Community 41 - "test_reproduce.py"
Cohesion: 0.18
Nodes (3): ExperimentConfig, config_hash(), test_hash_stabile_e_sensibile()

### Community 42 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 44 - "_immagine"
Cohesion: 0.22
Nodes (12): _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti() (+4 more)

### Community 45 - "coco_eval"
Cohesion: 0.22
Nodes (3): coco_eval(), MapAt50, _value()

### Community 46 - "test_config.py"
Cohesion: 0.14
Nodes (10): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_load_image_restituisce_rgb_uint8() (+2 more)

### Community 47 - "calibration.py"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.19
Nodes (7): DatasetFinto, Rumore, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_perturbata_riproducibile_e_dipendente_dal_seme(), punteggi()

### Community 49 - "detectors/__init__.py"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.24
Nodes (7): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti()

### Community 51 - "componenti"
Cohesion: 0.29
Nodes (8): componenti(), _config(), test_ambiente(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati(), test_run_experiments_e_registro_predefinito()

### Community 53 - "finti.py"
Cohesion: 0.20
Nodes (6): test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry(), test_rete_registrata_da_fuori_ed_errori()

### Community 55 - "UltralyticsDetector"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 56 - ".run"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 57 - "TorchvisionDetector"
Cohesion: 0.22
Nodes (4): ReteFinta, test_pipeline_non_modifica_l_immagine_originale(), __init__(), samples()

### Community 58 - "._describe"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 59 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 60 - "radice"
Cohesion: 0.33
Nodes (3): EvaluatorFinto, _Conta, test_pipeline_pulito_con_metriche()

### Community 61 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di cityscapes, class_map` to `registries.py`, `Codice di test_class_map, class_map`, `DetectorAdapter`, `Codice di base, bdd100k`, `Codice di base, bdd100k`, `Codice di yolo`, `adapters/__init__.py`, `Codice di coco`, `adapters/__init__.py`, `.run`, `_carica`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `_adattatore_coco` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Codice di records, test_records` to `DetectorAdapter`, `Codice di validation`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di jsonl, errors`, `result_set.py`, `Codice di result_set, records`, `Codice di yolo`, `Codice di records, result_set`, `adapters/__init__.py`, `Codice di coco`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07716701902748414 - nodes in this community are weakly interconnected._
- **Why does `DetectorAdapter` connect `DetectorAdapter` to `registries.py`, `test_detectors.py`, `.run`, `Codice di cityscapes, class_map`, `TorchvisionDetector`, `_carica`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._