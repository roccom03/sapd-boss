# Graph Report - sapd-boss  (2026-12-20)

## Corpus Check
- 79 files · ~43,339 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1362 nodes · 3107 edges · 80 communities (51 shown, 29 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 114 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3555b457`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- componenti
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- numpy
- Codice di validation
- Codice di result_set, records
- pathlib
- CityscapesFormatAdapter
- result_set.py
- metrics/coco.py
- reproduce
- test_reproduce.py
- test_registries.py
- ExperimentConfig
- .from_directory
- .__init__
- test_metrics.py
- CocoAdapter
- detectors/__init__.py
- pytest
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
- .records
- SchemaValidationError
- test_detectors.py
- ClassMap
- coco_eval
- environment.py
- finti.py
- test_pipeline_commands.py
- yaml_esperimento
- test_riproducibilita.py
- perturbations_to_list
- MetricRegistry
- report.py
- Components
- Sample
- test_adapters.py
- ReportBuilder
- ClassMap
- Evaluator
- test_config.py
- PerturbationBuilder
- MarkdownReportBuilder
- miss_rate.py
- MapAt50BySize
- test_result_set.py
- RunMetadata
- SchemaValidationError
- check_inputs
- YoloFormatAdapter
- build_model
- LatexReportBuilder
- Any
- RobustnessReport
- _acdc
- fixture
- _yolo
- parametrize
- test_map50_and_map50_95_are_different
- test_map50_false_positive_ranked_first

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 56 edges
2. `SchemaValidationError` - 44 edges
3. `ResultSet` - 31 edges
4. `componenti()` - 30 edges
5. `reproduce()` - 25 edges
6. `MetricResult` - 24 edges
7. `DetectorAdapter` - 22 edges
8. `Metric` - 22 edges
9. `DatasetAdapter` - 22 edges
10. `Detection` - 21 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (80 total, 29 thin omitted)

### Community 0 - "componenti"
Cohesion: 0.32
Nodes (7): componenti(), _config(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets()

### Community 1 - "PluginRegistry"
Cohesion: 0.10
Nodes (6): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.31
Nodes (9): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+1 more)

### Community 4 - "numpy"
Cohesion: 0.10
Nodes (14): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+6 more)

### Community 5 - "Codice di validation"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.11
Nodes (6): condition_label(), Detection, _check_latency(), _Prediction, ResultSet, test_andata_e_ritorno_jsonl_utf8()

### Community 8 - "CityscapesFormatAdapter"
Cohesion: 0.14
Nodes (4): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter

### Community 9 - "result_set.py"
Cohesion: 0.13
Nodes (8): _check_keys(), _is_int(), _is_number(), MetricResult, normalize_perturbations(), perturbations_to_list(), _require_finite(), _Metric

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce"
Cohesion: 0.12
Nodes (11): RunRecord, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce() (+3 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (21): Generatore, Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido(), test_fetch_weights_hash_sbagliato(), test_fetch_weights_scarica_solo_i_mancanti(), test_piano_del_repository_valido() (+13 more)

### Community 13 - "test_registries.py"
Cohesion: 0.11
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 15 - ".from_directory"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 16 - ".__init__"
Cohesion: 0.11
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.13
Nodes (17): det(), gt(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_map50_large_e_ap_a_iou_050(), test_map50_large_ignora_previsioni_fuori_fascia_non_abbinate(), test_map50_large_non_definita_senza_oggetti_grandi(), test_map50_mean_over_classes() (+9 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "detectors/__init__.py"
Cohesion: 0.05
Nodes (8): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, coco_categories(), TorchvisionDetector, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.13
Nodes (18): test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_load_image_mancante(), test_check_weights(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi() (+10 more)

### Community 23 - "test_records.py"
Cohesion: 0.11
Nodes (18): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_cityscapes_dimensioni_diverse(), digest(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity() (+10 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.18
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 35 - "_immagine"
Cohesion: 0.18
Nodes (14): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+6 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.17
Nodes (7): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader

### Community 37 - "cli.py"
Cohesion: 0.09
Nodes (9): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, test_cli_collega_il_generatore_del_livello_di_uscita() (+1 more)

### Community 38 - "boss_bench/application/__init__.py"
Cohesion: 0.14
Nodes (6): Command, RunExperiment, image_rng(), Pipeline, DatasetRegistry, DetectorRegistry

### Community 39 - "json"
Cohesion: 0.07
Nodes (30): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), det() (+22 more)

### Community 40 - "calibration.py"
Cohesion: 0.16
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 42 - "SchemaValidationError"
Cohesion: 0.19
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 43 - "test_detectors.py"
Cohesion: 0.09
Nodes (22): _carica(), ReteFinta, _risultato_yolo(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone(), test_predict_classe_non_mappata_interrompe() (+14 more)

### Community 45 - "coco_eval"
Cohesion: 0.17
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 46 - "environment.py"
Cohesion: 0.14
Nodes (4): config_hash(), git_commit(), library_versions(), seed_everything()

### Community 47 - "finti.py"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (18): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _Conta, _ContaRilevamenti, _meta(), _SoloCani (+10 more)

### Community 49 - "yaml_esperimento"
Cohesion: 0.15
Nodes (8): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice(), test_reproduce_output_dir_fuori_da_results()

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.20
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 51 - "perturbations_to_list"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 53 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 54 - "Components"
Cohesion: 0.12
Nodes (5): ComponentNotAvailableError, Components, Evaluator, Perturbation, check_components()

### Community 56 - "test_adapters.py"
Cohesion: 0.14
Nodes (21): _adattatore_coco(), _cityscapes(), _coco(), test_cityscapes_annotazione_mancante(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_cityscapes_non_legge_le_immagini_con_nebbia(), test_cityscapes_senza_nebbia() (+13 more)

### Community 59 - "Evaluator"
Cohesion: 0.15
Nodes (4): Evaluator, test_coco_evaluation_shared_between_metrics(), test_evaluator_with_registry(), test_new_metric_without_touching_code()

### Community 60 - "test_config.py"
Cohesion: 0.22
Nodes (5): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi()

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - "RunMetadata"
Cohesion: 0.19
Nodes (3): read_metrics(), RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6()

### Community 69 - "YoloFormatAdapter"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 70 - "build_model"
Cohesion: 0.18
Nodes (7): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 74 - "_acdc"
Cohesion: 0.29
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 75 - "fixture"
Cohesion: 0.29
Nodes (6): cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), image()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 77 - "parametrize"
Cohesion: 0.33
Nodes (5): test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_load_image_restituisce_rgb_uint8(), test_read_image_list_errori(), test_invalid_severity()

## Knowledge Gaps
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `YoloFormatAdapter`, `pathlib`, `fixture`, `test_detectors.py`, `.from_directory`, `.__init__`, `CocoAdapter`, `detectors/__init__.py`, `Sample`, `ClassMap`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `HomeObjectsAdapter`) actually correct?**
  _`ClassMap` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.0967741935483871 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `result_set.py` to `check_inputs`, `Codice di result_set, records`, `calibration.py`, `SchemaValidationError`, `coco_eval`, `test_pipeline_commands.py`, `Evaluator`, `miss_rate.py`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `RunMetadata`, `PluginRegistry`, `Codice di validation`, `Codice di result_set, records`, `pathlib`, `result_set.py`, `SchemaValidationError`, `.records`, `.__init__`, `CocoAdapter`, `detectors/__init__.py`, `Sample`, `ClassMap`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._