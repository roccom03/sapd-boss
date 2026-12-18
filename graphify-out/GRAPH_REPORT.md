# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- 77 files · ~42,400 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1335 nodes · 3035 edges · 76 communities (49 shown, 27 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 112 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fed79624`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_detectors.py
- registries.py
- CityscapesFormatAdapter
- test_validation.py
- test_records.py
- Codice di validation
- Codice di result_set, records
- boss_bench/schema/__init__.py
- result_set.py
- SchemaValidationError
- metrics/coco.py
- reproduce
- test_reproduce.py
- test_registries.py
- .from_directory
- .__init__
- test_metrics.py
- adapters/__init__.py
- DetectorAdapter
- commands.py
- metrics/__init__.py
- test_perturbations.py
- perturbations/__init__.py
- boss_bench/output/__init__.py
- _immagine
- config.py
- cli.py
- boss_bench/application/__init__.py
- json
- Detection
- build_model
- iter_records
- ReteFinta
- pytest
- coco_eval
- RunMetadata
- finti.py
- ReteFinta
- test_pipeline_commands.py
- test_riproducibilita.py
- perturbations_to_list
- MetricRegistry
- report.py
- .run
- Sample
- test_adapters.py
- ReportBuilder
- ClassMap
- check_components
- _yolo
- RunRecord
- Path
- miss_rate.py
- MapAt50BySize
- _bdd
- test_pipeline_valuta_solo_le_classi_annotate
- test_torchvision_architettura_reale_senza_pesi
- check_inputs
- bus
- TorchvisionDetector
- LatexReportBuilder
- MarkdownReportBuilder
- RobustnessReport
- YoloFinto
- test_inner_applied_before_outer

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
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini()` --calls--> `ap50()`  [INFERRED]
  tests/integration/test_intervalli.py → src/boss_bench/output/bootstrap.py
- `test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini()` --calls--> `match_image()`  [INFERRED]
  tests/integration/test_intervalli.py → src/boss_bench/output/bootstrap.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py

## Import Cycles
- None detected.

## Communities (76 total, 27 thin omitted)

### Community 0 - "test_detectors.py"
Cohesion: 0.25
Nodes (11): _risultato_yolo(), test_check_weights(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato() (+3 more)

### Community 1 - "registries.py"
Cohesion: 0.13
Nodes (6): DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError

### Community 2 - "CityscapesFormatAdapter"
Cohesion: 0.15
Nodes (4): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 3 - "test_validation.py"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 4 - "test_records.py"
Cohesion: 0.08
Nodes (21): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+13 more)

### Community 5 - "Codice di validation"
Cohesion: 0.17
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 7 - "boss_bench/schema/__init__.py"
Cohesion: 0.12
Nodes (6): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), boxes_from_bbgt(), _clip()

### Community 8 - "result_set.py"
Cohesion: 0.18
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 9 - "SchemaValidationError"
Cohesion: 0.11
Nodes (8): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce"
Cohesion: 0.13
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.10
Nodes (23): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato(), test_fetch_weights_scarica_solo_i_mancanti() (+15 more)

### Community 13 - "test_registries.py"
Cohesion: 0.10
Nodes (12): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_file_di_definizioni(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio() (+4 more)

### Community 15 - ".from_directory"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 16 - ".__init__"
Cohesion: 0.20
Nodes (4): _check_values(), _check_values(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "adapters/__init__.py"
Cohesion: 0.12
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.07
Nodes (8): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, coco_categories(), UltralyticsDetector, _carica()

### Community 20 - "commands.py"
Cohesion: 0.17
Nodes (6): Command, Components, RunExperiment, ConfigLoader, Pipeline, DatasetRegistry

### Community 23 - "test_perturbations.py"
Cohesion: 0.14
Nodes (14): test_boxes_from_instance_ids(), digest(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+6 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.18
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 35 - "_immagine"
Cohesion: 0.14
Nodes (17): _acdc(), _acdc_json(), _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti() (+9 more)

### Community 36 - "config.py"
Cohesion: 0.11
Nodes (9): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+1 more)

### Community 37 - "cli.py"
Cohesion: 0.10
Nodes (9): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, test_cli_collega_il_generatore_del_livello_di_uscita() (+1 more)

### Community 38 - "boss_bench/application/__init__.py"
Cohesion: 0.17
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 39 - "json"
Cohesion: 0.05
Nodes (30): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), det() (+22 more)

### Community 40 - "Detection"
Cohesion: 0.16
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 41 - "build_model"
Cohesion: 0.25
Nodes (3): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata()

### Community 42 - "iter_records"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 43 - "ReteFinta"
Cohesion: 0.17
Nodes (8): ReteFinta, test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_riquadro_non_valido_interrompe(), test_riscaldamento_negativo(), test_sorgente_delle_classi_assente()

### Community 44 - "pytest"
Cohesion: 0.13
Nodes (18): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), _exdark_con_lista(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti() (+10 more)

### Community 45 - "coco_eval"
Cohesion: 0.17
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 47 - "finti.py"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 48 - "ReteFinta"
Cohesion: 0.10
Nodes (13): DatasetFinto, ReteFinta, Rumore, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale() (+5 more)

### Community 49 - "test_pipeline_commands.py"
Cohesion: 0.18
Nodes (11): componenti(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+5 more)

### Community 51 - "perturbations_to_list"
Cohesion: 0.18
Nodes (3): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8()

### Community 53 - "report.py"
Cohesion: 0.16
Nodes (4): _dataset(), _fmt(), ReportDirector, _slug()

### Community 54 - ".run"
Cohesion: 0.10
Nodes (5): MetricFactory, PerturbationBuilder, Evaluator, image_rng(), Perturbation

### Community 56 - "test_adapters.py"
Cohesion: 0.10
Nodes (28): _adattatore_coco(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _coco() (+20 more)

### Community 58 - "ClassMap"
Cohesion: 0.08
Nodes (4): HomeObjectsAdapter, YoloFormatAdapter, ClassMap, UnmappedClassError

### Community 60 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 65 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

### Community 67 - "test_torchvision_architettura_reale_senza_pesi"
Cohesion: 0.20
Nodes (6): test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone(), test_predict_immagine_non_valida(), test_torchvision_architettura_reale_senza_pesi(), test_ultralytics_parametri_non_validi(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 69 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

## Knowledge Gaps
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `registries.py`, `CityscapesFormatAdapter`, `bus`, `TorchvisionDetector`, `boss_bench/schema/__init__.py`, `test_registries.py`, `.from_directory`, `.__init__`, `adapters/__init__.py`, `DetectorAdapter`, `test_adapters.py`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `HomeObjectsAdapter`) actually correct?**
  _`ClassMap` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `registries.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12698412698412698 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `Codice di validation`, `Codice di result_set, records`, `boss_bench/schema/__init__.py`, `result_set.py`, `iter_records`, `RunMetadata`, `.__init__`, `adapters/__init__.py`, `DetectorAdapter`, `perturbations_to_list`, `Sample`, `ClassMap`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_validation.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12554112554112554 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `test_pipeline_valuta_solo_le_classi_annotate`, `check_inputs`, `result_set.py`, `Detection`, `iter_records`, `SchemaValidationError`, `coco_eval`, `ReteFinta`, `test_metrics.py`, `miss_rate.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._