# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- 57 files · ~28,527 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 882 nodes · 2096 edges · 61 communities (35 shown, 26 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 88 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8a07b45b`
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
- Codice di records, result_set
- Codice di result_set, records
- Codice di base, bdd100k
- Codice di yolo
- Codice di records, result_set
- adapters/__init__.py
- torchvision_detector.py
- Codice di coco
- adapters/__init__.py
- commands.py
- DetectorAdapter
- config.py
- cli.py
- commands.py
- test_validation.py
- boss_bench/application/__init__.py
- test_reproduce.py
- .__init__
- .from_directory
- _immagine
- json
- test_config.py
- test_records.py
- test_pipeline_commands.py
- detectors/__init__.py
- test_riproducibilita.py
- componenti
- SchemaValidationError
- finti.py
- run_experiments
- UltralyticsDetector
- TorchvisionDetector
- _yolo
- radice

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 28 edges
4. `componenti()` - 27 edges
5. `reproduce()` - 24 edges
6. `DetectorAdapter` - 22 edges
7. `Components` - 21 edges
8. `DatasetAdapter` - 21 edges
9. `ConfigError` - 18 edges
10. `Sample` - 17 edges

## Surprising Connections (you probably didn't know these)
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_configurazione_del_repository()` --uses--> `Components`  [INFERRED]
  tests/unit/application/test_registries.py → src/boss_bench/application/commands.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_espansione_reti_per_dataset_e_valori_predefiniti()` --calls--> `parse_experiments()`  [EXTRACTED]
  tests/unit/application/test_config.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (61 total, 26 thin omitted)

### Community 0 - "_adattatore_coco"
Cohesion: 0.15
Nodes (16): _adattatore_coco(), _coco(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante() (+8 more)

### Community 1 - "registries.py"
Cohesion: 0.09
Nodes (7): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, UnmappedClassError, test_file_di_definizioni()

### Community 2 - "test_detectors.py"
Cohesion: 0.07
Nodes (31): bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights() (+23 more)

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (20): test_bdd100k_etichette_vere(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi() (+12 more)

### Community 4 - "Codice di test_records, test_result_set"
Cohesion: 0.14
Nodes (11): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni() (+3 more)

### Community 5 - "Codice di validation"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 8 - "Codice di records, test_records"
Cohesion: 0.17
Nodes (7): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text()

### Community 9 - "Codice di jsonl, errors"
Cohesion: 0.16
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_run_log_e_batch_runner()

### Community 10 - "Codice di cityscapes, class_map"
Cohesion: 0.16
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 11 - "Codice di records, result_set"
Cohesion: 0.22
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 12 - "Codice di result_set, records"
Cohesion: 0.20
Nodes (3): checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 16 - "adapters/__init__.py"
Cohesion: 0.17
Nodes (5): boxes_from_bdd_label(), boxes_from_bbgt(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "torchvision_detector.py"
Cohesion: 0.17
Nodes (3): build_model(), coco_categories(), test_torchvision_architettura_non_supportata()

### Community 19 - "adapters/__init__.py"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 20 - "commands.py"
Cohesion: 0.10
Nodes (9): Command, Components, RunExperiment, ConfigLoader, Evaluator, image_rng(), Pipeline, DatasetRegistry (+1 more)

### Community 36 - "config.py"
Cohesion: 0.13
Nodes (8): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_hash_stabile_e_sensibile()

### Community 37 - "cli.py"
Cohesion: 0.18
Nodes (5): build_parser(), main(), report_generator(), test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

### Community 38 - "commands.py"
Cohesion: 0.13
Nodes (4): config_hash(), git_commit(), library_versions(), seed_everything()

### Community 39 - "test_validation.py"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 40 - "boss_bench/application/__init__.py"
Cohesion: 0.12
Nodes (11): ComponentNotAvailableError, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce() (+3 more)

### Community 41 - "test_reproduce.py"
Cohesion: 0.12
Nodes (20): Generatore, Scaricatore, _scrivi(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato(), test_fetch_weights_scarica_solo_i_mancanti() (+12 more)

### Community 42 - ".__init__"
Cohesion: 0.25
Nodes (3): Bdd100kAdapter, _check_values(), _check_values()

### Community 43 - ".from_directory"
Cohesion: 0.09
Nodes (4): MetricFactory, PerturbationBuilder, Perturbation, test_configurazione_del_repository()

### Community 44 - "_immagine"
Cohesion: 0.14
Nodes (21): _cityscapes(), _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_cityscapes_annotazione_mancante() (+13 more)

### Community 45 - "json"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 46 - "test_config.py"
Cohesion: 0.22
Nodes (5): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi()

### Community 47 - "test_records.py"
Cohesion: 0.15
Nodes (16): test_bdd100k_cartelle_mancanti(), test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_cityscapes_dimensioni_diverse(), test_load_image_mancante(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida() (+8 more)

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.11
Nodes (14): DatasetFinto, ReteFinta, Rumore, _Conta, _meta(), test_ambiente(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori() (+6 more)

### Community 49 - "detectors/__init__.py"
Cohesion: 0.21
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.20
Nodes (9): _comp(), _due_volte(), test_seme_diverso_file_diversi(), test_stessa_configurazione_stessi_file(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_config_loader(), test_run_experiments_e_registro_predefinito() (+1 more)

### Community 51 - "componenti"
Cohesion: 0.28
Nodes (6): componenti(), RegistroPerturbazioni, _config(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati()

### Community 53 - "finti.py"
Cohesion: 0.10
Nodes (9): Conteggio, EvaluatorFinto, RegistroMetriche, test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry() (+1 more)

### Community 54 - "run_experiments"
Cohesion: 0.13
Nodes (4): run_experiments(), BatchRunner, RunLog, RunRecord

### Community 59 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

## Knowledge Gaps
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di cityscapes, class_map` to `registries.py`, `test_detectors.py`, `Codice di test_class_map, class_map`, `DetectorAdapter`, `Codice di base, bdd100k`, `.__init__`, `Codice di yolo`, `adapters/__init__.py`, `torchvision_detector.py`, `Codice di coco`, `adapters/__init__.py`, `commands.py`, `detectors/__init__.py`, `UltralyticsDetector`, `TorchvisionDetector`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `_adattatore_coco` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `DetectorAdapter`, `Codice di validation`, `Codice di result_set, records`, `Codice di base, bdd100k`, `Codice di records, test_records`, `Codice di jsonl, errors`, `.__init__`, `Codice di records, result_set`, `Codice di result_set, records`, `Codice di yolo`, `Codice di records, result_set`, `adapters/__init__.py`, `Codice di coco`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08571428571428572 - nodes in this community are weakly interconnected._
- **Why does `DetectorAdapter` connect `DetectorAdapter` to `registries.py`, `test_detectors.py`, `Codice di cityscapes, class_map`, `test_pipeline_commands.py`, `detectors/__init__.py`, `torchvision_detector.py`, `UltralyticsDetector`, `.run`, `TorchvisionDetector`, `._describe`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._