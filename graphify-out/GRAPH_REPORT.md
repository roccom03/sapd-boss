# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 55 files · ~26,163 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 815 nodes · 1892 edges · 62 communities (40 shown, 22 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 73 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `28ad670a`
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
- Codice di base, bdd100k
- Codice di records, test_records
- Codice di jsonl, errors
- Codice di cityscapes, class_map
- Codice di records, result_set
- Codice di result_set, records
- Codice di base, bdd100k
- Codice di yolo
- Codice di records, result_set
- adapters/__init__.py
- torchvision_detector.py
- Codice di coco
- adapters/__init__.py
- boss_bench/application/__init__.py
- DetectorAdapter
- config.py
- cli.py
- commands.py
- test_validation.py
- Components
- ExperimentConfig
- Bdd100kAdapter
- Perturbation
- _immagine
- json
- test_config.py
- test_records.py
- DatasetFinto
- finti.py
- test_riproducibilita.py
- test_pipeline_commands.py
- adapters/__init__.py
- test_registries.py
- RunRecord
- _yolo_finto
- numpy
- ReteFinta
- ModelloTorchvisionFinto
- _yolo
- test_pipeline_pulito_con_metriche
- _carica

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 28 edges
4. `DetectorAdapter` - 22 edges
5. `DatasetAdapter` - 21 edges
6. `Components` - 18 edges
7. `componenti()` - 17 edges
8. `Sample` - 17 edges
9. `Detection` - 16 edges
10. `load_image()` - 16 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_espansione_reti_per_dataset_e_valori_predefiniti()` --calls--> `parse_experiments()`  [EXTRACTED]
  tests/unit/application/test_config.py → src/boss_bench/application/config.py
- `_due_volte()` --calls--> `run_experiments()`  [EXTRACTED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_yolov8n_su_exdark_vero()` --calls--> `run_experiments()`  [EXTRACTED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py

## Import Cycles
- None detected.

## Communities (62 total, 22 thin omitted)

### Community 0 - "test_adapters.py"
Cohesion: 0.11
Nodes (26): _adattatore_coco(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _coco() (+18 more)

### Community 1 - "registries.py"
Cohesion: 0.09
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.13
Nodes (12): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 5 - "Codice di validation"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.11
Nodes (3): MetricResult, _Metric, ResultSet

### Community 8 - "Codice di records, test_records"
Cohesion: 0.15
Nodes (8): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 11 - "Codice di records, result_set"
Cohesion: 0.18
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 12 - "Codice di result_set, records"
Cohesion: 0.18
Nodes (3): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8()

### Community 15 - "Codice di records, result_set"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 16 - "adapters/__init__.py"
Cohesion: 0.17
Nodes (4): _check_values(), _check_values(), ExDarkAdapter, read_image_list()

### Community 17 - "torchvision_detector.py"
Cohesion: 0.18
Nodes (4): build_model(), coco_categories(), test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 20 - "boss_bench/application/__init__.py"
Cohesion: 0.18
Nodes (3): Evaluator, image_rng(), Pipeline

### Community 35 - "DetectorAdapter"
Cohesion: 0.06
Nodes (7): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, TorchvisionDetector, UltralyticsDetector

### Community 36 - "config.py"
Cohesion: 0.18
Nodes (7): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader

### Community 37 - "cli.py"
Cohesion: 0.14
Nodes (5): build_parser(), main(), run_experiments(), BatchRunner, RunLog

### Community 38 - "commands.py"
Cohesion: 0.13
Nodes (4): Command, config_hash(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.17
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "Components"
Cohesion: 0.12
Nodes (4): ComponentNotAvailableError, Components, git_commit(), test_configurazione_del_repository()

### Community 41 - "ExperimentConfig"
Cohesion: 0.13
Nodes (3): RunExperiment, ExperimentConfig, test_hash_stabile_e_sensibile()

### Community 43 - "Perturbation"
Cohesion: 0.15
Nodes (3): MetricFactory, PerturbationBuilder, Perturbation

### Community 44 - "_immagine"
Cohesion: 0.20
Nodes (13): _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti() (+5 more)

### Community 45 - "json"
Cohesion: 0.22
Nodes (11): test_run_log_e_batch_runner(), _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante() (+3 more)

### Community 46 - "test_config.py"
Cohesion: 0.15
Nodes (9): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_annotazioni_non_valide() (+1 more)

### Community 47 - "test_records.py"
Cohesion: 0.20
Nodes (7): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_sample_non_valido()

### Community 48 - "DatasetFinto"
Cohesion: 0.19
Nodes (7): DatasetFinto, Rumore, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_perturbata_riproducibile_e_dipendente_dal_seme(), punteggi()

### Community 49 - "finti.py"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.24
Nodes (7): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti()

### Community 51 - "test_pipeline_commands.py"
Cohesion: 0.29
Nodes (8): componenti(), _config(), test_ambiente(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati(), test_run_experiments_e_registro_predefinito()

### Community 52 - "adapters/__init__.py"
Cohesion: 0.20
Nodes (4): boxes_from_bdd_label(), boxes_from_instance_ids(), boxes_from_bbgt(), _clip()

### Community 53 - "test_registries.py"
Cohesion: 0.20
Nodes (6): test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry(), test_rete_registrata_da_fuori_ed_errori()

### Community 55 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 56 - "numpy"
Cohesion: 0.28
Nodes (6): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), test_sample_valido()

### Community 57 - "ReteFinta"
Cohesion: 0.22
Nodes (4): ReteFinta, test_pipeline_non_modifica_l_immagine_originale(), __init__(), samples()

### Community 58 - "ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 59 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 60 - "test_pipeline_pulito_con_metriche"
Cohesion: 0.33
Nodes (3): EvaluatorFinto, _Conta, test_pipeline_pulito_con_metriche()

### Community 61 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di cityscapes, class_map` to `test_adapters.py`, `registries.py`, `Codice di test_class_map, class_map`, `DetectorAdapter`, `Codice di base, bdd100k`, `Bdd100kAdapter`, `Codice di yolo`, `adapters/__init__.py`, `torchvision_detector.py`, `Codice di coco`, `adapters/__init__.py`, `numpy`, `_carica`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10887096774193548 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Codice di records, test_records` to `DetectorAdapter`, `Codice di validation`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di jsonl, errors`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di yolo`, `Codice di records, result_set`, `adapters/__init__.py`, `Codice di coco`, `adapters/__init__.py`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09176788124156546 - nodes in this community are weakly interconnected._
- **Why does `DetectorAdapter` connect `DetectorAdapter` to `registries.py`, `test_detectors.py`, `Codice di cityscapes, class_map`, `boss_bench/application/__init__.py`, `ReteFinta`, `_carica`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._