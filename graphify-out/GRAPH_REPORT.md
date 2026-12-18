# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- 72 files · ~37,785 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1206 nodes · 2767 edges · 72 communities (46 shown, 26 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 109 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `500009cc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_detectors.py
- PluginRegistry
- cityscapes.py
- Codice di test_class_map, class_map
- test_perturbations.py
- Codice di validation
- Codice di result_set, records
- adapters/__init__.py
- SchemaValidationError
- result_set.py
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- test_registries.py
- test_estrai_metriche.py
- .__init__
- test_metrics.py
- CocoAdapter
- detectors/base.py
- boss_bench/application/__init__.py
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- _immagine
- PluginRegistry
- _yolo_finto
- commands.py
- test_validation.py
- calibration.py
- torchvision_detector.py
- boss_bench/schema/__init__.py
- DetectorAdapter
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
- load_image
- test_adapters.py
- test_inner_applied_before_outer
- ClassMap
- YoloFinto
- _yolo
- Command
- .execute
- miss_rate.py
- MapAt50BySize
- _acdc
- bus
- _carica
- check_inputs
- .__init__
- UnknownComponentError
- ModelloTorchvisionFinto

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

## Communities (72 total, 26 thin omitted)

### Community 0 - "test_detectors.py"
Cohesion: 0.18
Nodes (15): _risultato_yolo(), test_check_weights(), test_parametri_non_validi(), test_predict_immagine_non_valida(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), test_ultralytics_conversione_e_bgr() (+7 more)

### Community 1 - "PluginRegistry"
Cohesion: 0.17
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.14
Nodes (4): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 3 - "Codice di test_class_map, class_map"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "test_perturbations.py"
Cohesion: 0.08
Nodes (22): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+14 more)

### Community 5 - "Codice di validation"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.10
Nodes (6): condition_label(), MetricResult, _check_latency(), _Metric, _Prediction, ResultSet

### Community 7 - "adapters/__init__.py"
Cohesion: 0.15
Nodes (4): DatasetAdapter, Bdd100kAdapter, HomeObjectsAdapter, YoloFormatAdapter

### Community 9 - "result_set.py"
Cohesion: 0.19
Nodes (7): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.09
Nodes (13): BatchRunner, RunLog, RunRecord, check_datasets(), download(), fetch_weights(), _inside(), read_plan() (+5 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.10
Nodes (23): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato() (+15 more)

### Community 13 - "test_registries.py"
Cohesion: 0.07
Nodes (13): Conteggio, RegistroMetriche, test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione() (+5 more)

### Community 15 - "test_estrai_metriche.py"
Cohesion: 0.22
Nodes (8): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), test_run_log_e_batch_runner()

### Community 16 - ".__init__"
Cohesion: 0.19
Nodes (5): boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.13
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "detectors/base.py"
Cohesion: 0.13
Nodes (4): check_weights(), sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "boss_bench/application/__init__.py"
Cohesion: 0.17
Nodes (5): Components, RunExperiment, ConfigLoader, image_rng(), Pipeline

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.14
Nodes (14): test_boxes_from_instance_ids(), digest(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+6 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 35 - "_immagine"
Cohesion: 0.19
Nodes (13): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti() (+5 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.13
Nodes (9): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+1 more)

### Community 37 - "_yolo_finto"
Cohesion: 0.13
Nodes (6): build_parser(), main(), report_generator(), run_experiments(), test_cli_errori_espliciti(), test_cli_reproduce_senza_report_collegato()

### Community 38 - "commands.py"
Cohesion: 0.13
Nodes (4): library_versions(), seed_everything(), DatasetRegistry, DetectorRegistry

### Community 39 - "test_validation.py"
Cohesion: 0.14
Nodes (17): test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_load_image_mancante(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante() (+9 more)

### Community 40 - "calibration.py"
Cohesion: 0.17
Nodes (5): iou(), _greedy_match(), match_detections(), matched_ground_truth(), Detection

### Community 41 - "torchvision_detector.py"
Cohesion: 0.11
Nodes (4): build_model(), coco_categories(), TorchvisionDetector, test_torchvision_architettura_non_supportata()

### Community 42 - "boss_bench/schema/__init__.py"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 44 - "parametrize"
Cohesion: 0.13
Nodes (11): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_exdark_argomenti_non_validi() (+3 more)

### Community 46 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 47 - "test_detectors.py"
Cohesion: 0.17
Nodes (8): ReteFinta, test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_riquadro_non_valido_interrompe(), test_riscaldamento_negativo(), test_sorgente_delle_classi_assente()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (18): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _Conta, _ContaRilevamenti, _meta(), _SoloCani (+10 more)

### Community 49 - "componenti"
Cohesion: 0.28
Nodes (6): componenti(), RegistroPerturbazioni, _config(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati()

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.11
Nodes (16): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+8 more)

### Community 53 - "UltralyticsDetector"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 54 - ".run"
Cohesion: 0.11
Nodes (4): MetricFactory, PerturbationBuilder, Evaluator, Perturbation

### Community 56 - "test_adapters.py"
Cohesion: 0.13
Nodes (23): _adattatore_coco(), _cityscapes(), _coco(), test_boxes_from_instance_ids_errori(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso() (+15 more)

### Community 58 - "ClassMap"
Cohesion: 0.13
Nodes (8): ClassMap, UnmappedClassError, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), image()

### Community 60 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 62 - ".execute"
Cohesion: 0.14
Nodes (4): ComponentNotAvailableError, git_commit(), check_components(), test_check_components_crea_ogni_combinazione_una_volta()

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 65 - "_acdc"
Cohesion: 0.29
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 66 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 67 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `cityscapes.py`, `Codice di test_class_map, class_map`, `_carica`, `.__init__`, `commands.py`, `adapters/__init__.py`, `bus`, `torchvision_detector.py`, `DetectorAdapter`, `.__init__`, `CocoAdapter`, `detectors/base.py`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `HomeObjectsAdapter`) actually correct?**
  _`ClassMap` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1380952380952381 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `.__init__`, `Codice di result_set, records`, `adapters/__init__.py`, `calibration.py`, `result_set.py`, `boss_bench/schema/__init__.py`, `DetectorAdapter`, `Codice di validation`, `RunMetadata`, `CocoAdapter`, `detectors/base.py`, `.from_jsonl`, `load_image`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di test_class_map, class_map` be split into smaller, more focused modules?**
  _Cohesion score 0.056429232192414434 - nodes in this community are weakly interconnected._
- **Why does `ReteFinta` connect `test_pipeline_commands.py` to `componenti`, `DetectorAdapter`, `test_registries.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._