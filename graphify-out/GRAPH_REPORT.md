# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- 76 files · ~41,712 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1321 nodes · 2997 edges · 77 communities (46 shown, 31 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 110 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `99a56b74`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_detectors.py
- PluginRegistry
- cityscapes.py
- test_class_map.py
- numpy
- Codice di validation
- Codice di result_set, records
- boss_bench/schema/__init__.py
- test_bootstrap.py
- result_set.py
- metrics/coco.py
- reproduce
- test_reproduce.py
- test_registries.py
- .from_directory
- .__init__
- test_metrics.py
- CocoAdapter
- detectors/__init__.py
- commands.py
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- boss_bench/output/__init__.py
- _immagine
- PluginRegistry
- cli.py
- boss_bench/application/__init__.py
- json
- calibration.py
- torchvision_detector.py
- boss_bench/schema/__init__.py
- DetectorAdapter
- parametrize
- coco_eval
- RunMetadata
- finti.py
- test_pipeline_commands.py
- test_pipeline_commands.py
- test_riproducibilita.py
- perturbations_to_list
- MetricRegistry
- report.py
- .run
- load_image
- test_adapters.py
- ReportBuilder
- ClassMap
- UltralyticsDetector
- _yolo
- RunRecord
- Path
- miss_rate.py
- MapAt50BySize
- test_result_set.py
- test_pipeline_valuta_solo_le_classi_annotate
- DetectorAdapter
- check_inputs
- YoloFormatAdapter
- TorchvisionDetector
- LatexReportBuilder
- MarkdownReportBuilder
- RobustnessReport
- meta

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 44 edges
3. `ResultSet` - 31 edges
4. `componenti()` - 30 edges
5. `reproduce()` - 25 edges
6. `MetricResult` - 24 edges
7. `Metric` - 22 edges
8. `DetectorAdapter` - 22 edges
9. `DatasetAdapter` - 22 edges
10. `Detection` - 21 edges

## Surprising Connections (you probably didn't know these)
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `_due_volte()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_yolov8n_perturbata_con_metriche_su_exdark_vero()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_yolov8n_su_exdark_vero()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py

## Import Cycles
- None detected.

## Communities (77 total, 31 thin omitted)

### Community 0 - "test_detectors.py"
Cohesion: 0.07
Nodes (29): _carica(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi() (+21 more)

### Community 1 - "PluginRegistry"
Cohesion: 0.09
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.15
Nodes (4): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 3 - "test_class_map.py"
Cohesion: 0.11
Nodes (10): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_chiavi_errate(), test_from_directory_senza_file(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito() (+2 more)

### Community 4 - "numpy"
Cohesion: 0.11
Nodes (15): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), metadati(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu() (+7 more)

### Community 5 - "Codice di validation"
Cohesion: 0.17
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.12
Nodes (6): condition_label(), MetricResult, _check_latency(), _Metric, _Prediction, ResultSet

### Community 8 - "test_bootstrap.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 9 - "result_set.py"
Cohesion: 0.13
Nodes (8): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce"
Cohesion: 0.15
Nodes (8): download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan, _trial_dir()

### Community 12 - "test_reproduce.py"
Cohesion: 0.10
Nodes (23): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato(), test_fetch_weights_scarica_solo_i_mancanti() (+15 more)

### Community 13 - "test_registries.py"
Cohesion: 0.11
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 15 - ".from_directory"
Cohesion: 0.12
Nodes (12): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+4 more)

### Community 16 - ".__init__"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "detectors/__init__.py"
Cohesion: 0.27
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 20 - "commands.py"
Cohesion: 0.12
Nodes (8): ComponentNotAvailableError, Components, RunExperiment, ConfigLoader, Pipeline, check_components(), check_datasets(), test_check_components_crea_ogni_combinazione_una_volta()

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.10
Nodes (16): digest(), image(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+8 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.18
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 35 - "_immagine"
Cohesion: 0.13
Nodes (18): _acdc(), _acdc_json(), _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti() (+10 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.13
Nodes (8): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_hash_stabile_e_sensibile()

### Community 37 - "cli.py"
Cohesion: 0.11
Nodes (8): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, test_cli_collega_il_generatore_del_livello_di_uscita()

### Community 38 - "boss_bench/application/__init__.py"
Cohesion: 0.11
Nodes (5): config_hash(), git_commit(), library_versions(), seed_everything(), image_rng()

### Community 39 - "json"
Cohesion: 0.07
Nodes (28): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), test_run_log_e_batch_runner() (+20 more)

### Community 40 - "calibration.py"
Cohesion: 0.17
Nodes (5): iou(), _greedy_match(), match_detections(), matched_ground_truth(), Detection

### Community 42 - "boss_bench/schema/__init__.py"
Cohesion: 0.16
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 44 - "parametrize"
Cohesion: 0.14
Nodes (16): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), _exdark_con_lista(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti() (+8 more)

### Community 46 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 47 - "finti.py"
Cohesion: 0.14
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.12
Nodes (12): DatasetFinto, ReteFinta, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale(), __init__() (+4 more)

### Community 49 - "test_pipeline_commands.py"
Cohesion: 0.19
Nodes (10): componenti(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati() (+2 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+5 more)

### Community 51 - "perturbations_to_list"
Cohesion: 0.29
Nodes (3): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8()

### Community 53 - "report.py"
Cohesion: 0.16
Nodes (4): _dataset(), _fmt(), ReportDirector, _slug()

### Community 54 - ".run"
Cohesion: 0.11
Nodes (4): MetricFactory, PerturbationBuilder, Evaluator, Perturbation

### Community 56 - "test_adapters.py"
Cohesion: 0.11
Nodes (32): _adattatore_coco(), _bdd(), _bdd_etichetta(), _cityscapes(), _coco(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine() (+24 more)

### Community 58 - "ClassMap"
Cohesion: 0.12
Nodes (7): ClassMap, UnmappedClassError, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 60 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 61 - "RunRecord"
Cohesion: 0.15
Nodes (3): Command, RunRecord, ReproductionResult

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 65 - "test_result_set.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 66 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

## Knowledge Gaps
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ResultSet` connect `Codice di result_set, records` to `test_result_set.py`, `Codice di validation`, `boss_bench/schema/__init__.py`, `calibration.py`, `result_set.py`, `boss_bench/schema/__init__.py`, `json`, `RunMetadata`, `perturbations_to_list`, `report.py`, `.run`, `Path`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `HomeObjectsAdapter`) actually correct?**
  _`ClassMap` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_detectors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0730804810360777 - nodes in this community are weakly interconnected._
- **Why does `ClassMap` connect `ClassMap` to `test_detectors.py`, `PluginRegistry`, `cityscapes.py`, `test_class_map.py`, `DetectorAdapter`, `YoloFormatAdapter`, `TorchvisionDetector`, `boss_bench/schema/__init__.py`, `numpy`, `torchvision_detector.py`, `.from_directory`, `.__init__`, `CocoAdapter`, `load_image`, `UltralyticsDetector`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09388335704125178 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `test_pipeline_valuta_solo_le_classi_annotate`, `check_inputs`, `boss_bench/schema/__init__.py`, `calibration.py`, `result_set.py`, `.to_dict`, `coco_eval`, `test_pipeline_commands.py`, `test_metrics.py`, `miss_rate.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._