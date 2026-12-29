# Graph Report - sapd-boss  (2026-12-29)

## Corpus Check
- 84 files · ~49,792 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1522 nodes · 3498 edges · 89 communities (56 shown, 33 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 135 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `597d891a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BatchRunner
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- test_adapters.py
- skipif
- ResultSet
- adapters/__init__.py
- Detection
- commands.py
- metrics/coco.py
- boss_bench/application/__init__.py
- test_reproduce.py
- test_regioni_folla.py
- jsonl.py
- test_class_map.py
- finti.py
- test_metrics.py
- CocoAdapter
- pathlib
- pytest
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- boss_bench/output/__init__.py
- _immagine
- config.py
- cli.py
- PerturbationBuilder
- _adattatore_coco
- yaml_esperimento
- validation.py
- test_detectors.py
- .to_common
- coco_eval
- boss_bench/schema/__init__.py
- miss_rate.py
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- test_records.py
- MetricRegistry
- json
- pytest
- .run
- test_adapters.py
- .__init__
- YoloFormatAdapter
- ExperimentConfig
- test_report.py
- ReportGenerator
- Path
- _acdc
- MapAt50BySize
- test_result_set.py
- .from_file
- report.py
- RunExperiment
- test_download_interrotto_non_lascia_il_file_finale
- TorchvisionDetector
- test_result_set.py
- AcdcAdapter
- bus
- parametrize
- _yolo_finto
- _yolo
- SchemaValidationError
- ReportBuilder
- LatexReportBuilder
- Any
- Generatore
- RobustnessReport
- MarkdownReportBuilder
- test_inner_applied_before_outer
- test_cli_passa_le_opzioni_a_reproduce

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 51 edges
2. `componenti()` - 44 edges
3. `SchemaValidationError` - 40 edges
4. `ResultSet` - 31 edges
5. `DetectorAdapter` - 25 edges
6. `MetricResult` - 25 edges
7. `Detection` - 24 edges
8. `reproduce()` - 24 edges
9. `Metric` - 22 edges
10. `DatasetAdapter` - 22 edges

## Surprising Connections (you probably didn't know these)
- `finto()` --calls--> `ReproductionResult`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/reproduce.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `test_run_experiment_thread_cambiati_durante_le_misure()` --uses--> `Pipeline`  [INFERRED]
  tests/unit/application/test_costi.py → src/boss_bench/application/pipeline.py

## Import Cycles
- None detected.

## Communities (89 total, 33 thin omitted)

### Community 0 - "BatchRunner"
Cohesion: 0.15
Nodes (5): BatchRunner, Command, ComandoIsolato, test_batch_runner_errore_nel_processo_isolato(), test_batch_runner_esegue_i_comandi_isolati_in_un_processo_nuovo()

### Community 1 - "PluginRegistry"
Cohesion: 0.09
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.21
Nodes (12): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+4 more)

### Community 4 - "test_adapters.py"
Cohesion: 0.12
Nodes (7): CityscapesAdapter, ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 5 - "skipif"
Cohesion: 0.11
Nodes (13): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+5 more)

### Community 6 - "ResultSet"
Cohesion: 0.10
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 7 - "adapters/__init__.py"
Cohesion: 0.09
Nodes (5): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), FoggyCityscapesAdapter

### Community 8 - "Detection"
Cohesion: 0.17
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, group_boxes_from_instance_ids()

### Community 9 - "commands.py"
Cohesion: 0.09
Nodes (16): peak_memory_mb(), _peak_working_set_windows(), git_commit(), library_versions(), processor_name(), seed_everything(), _config(), test_config_measure_cost_e_threads() (+8 more)

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.12
Nodes (11): ComponentNotAvailableError, Components, RunLog, check_components(), check_datasets(), fetch_weights(), _inside(), read_plan() (+3 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.13
Nodes (24): componenti(), Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_fetch_weights_elenco_non_valido() (+16 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.22
Nodes (9): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+1 more)

### Community 14 - "jsonl.py"
Cohesion: 0.12
Nodes (8): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_run_experiment_scrive_risultati_validi(), test_esempio_valido_si_rilegge_identico()

### Community 15 - "test_class_map.py"
Cohesion: 0.12
Nodes (8): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory_chiavi_errate(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito(), test_tabella_coco_copre_le_classi_delle_reti(), test_tabelle_non_valide()

### Community 16 - "finti.py"
Cohesion: 0.11
Nodes (5): Conteggio, RegistroMetriche, RegistroPerturbazioni, ReteFintaMisurata, Rumore

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 19 - "pathlib"
Cohesion: 0.10
Nodes (5): check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.10
Nodes (19): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_group_boxes_from_instance_ids(), digest(), image(), run(), test_backlight_brightest_near_top(), test_change_grows_with_severity() (+11 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.17
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "_immagine"
Cohesion: 0.23
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 36 - "config.py"
Cohesion: 0.13
Nodes (11): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_chiavi_mancanti_e_tipo(), test_espansione_reti_per_dataset_e_valori_predefiniti() (+3 more)

### Community 37 - "cli.py"
Cohesion: 0.09
Nodes (14): build_parser(), _inside(), logged_records(), main(), plan_log(), plan_records(), report_generator(), run_experiments() (+6 more)

### Community 39 - "_adattatore_coco"
Cohesion: 0.19
Nodes (13): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+5 more)

### Community 41 - "yaml_esperimento"
Cohesion: 0.15
Nodes (7): yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), test_run_experiments_percorsi_relativi_alla_radice(), test_run_serie_del_piano_nel_registro_del_piano(), radice()

### Community 42 - "validation.py"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.10
Nodes (21): _carica(), ReteFinta, ReteFintaMisurata, test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_misurano_tutti_gli_stadi(), test_pesi_veri_trovano_autobus_e_persone() (+13 more)

### Community 46 - "boss_bench/schema/__init__.py"
Cohesion: 0.16
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 47 - "miss_rate.py"
Cohesion: 0.19
Nodes (4): check_inputs(), box_area(), MissRate, MissRateLarge

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (20): DatasetFinto, EvaluatorFinto, ReteFinta, _config(), _Conta, _ContaRilevamenti, _meta(), _SoloCani (+12 more)

### Community 49 - "test_registries.py"
Cohesion: 0.10
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+5 more)

### Community 51 - "test_records.py"
Cohesion: 0.10
Nodes (12): RunMetadata, test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_metric_result_valido_e_andata_ritorno(), test_normalize_perturbations_non_valide() (+4 more)

### Community 53 - "json"
Cohesion: 0.08
Nodes (34): _copie(), _metrica(), _pred(), _script(), _scrivi(), test_differenze_non_numeriche_fermano_lo_script(), test_file_mancante(), test_riproduzione_identica_a_meno_del_commit() (+26 more)

### Community 54 - "pytest"
Cohesion: 0.27
Nodes (12): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+4 more)

### Community 55 - ".run"
Cohesion: 0.09
Nodes (6): Evaluator, image_rng(), latency_summary(), Perturbation, check_image(), test_riassunto_delle_latenze()

### Community 56 - "test_adapters.py"
Cohesion: 0.13
Nodes (17): _cityscapes(), _exdark_con_lista(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso() (+9 more)

### Community 57 - ".__init__"
Cohesion: 0.13
Nodes (6): _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 59 - "ExperimentConfig"
Cohesion: 0.15
Nodes (3): ExperimentConfig, config_hash(), test_hash_stabile_e_sensibile()

### Community 60 - "test_report.py"
Cohesion: 0.18
Nodes (6): serie(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 63 - "_acdc"
Cohesion: 0.29
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - ".from_file"
Cohesion: 0.12
Nodes (8): build_model(), coco_categories(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 68 - "RunExperiment"
Cohesion: 0.18
Nodes (3): RunExperiment, ConfigLoader, Pipeline

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 71 - "test_result_set.py"
Cohesion: 0.13
Nodes (13): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni() (+5 more)

### Community 73 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 74 - "parametrize"
Cohesion: 0.40
Nodes (4): test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_parametri_non_validi(), test_read_image_list_errori()

### Community 75 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 79 - "SchemaValidationError"
Cohesion: 0.10
Nodes (12): SchemaValidationError, _check_keys(), Detection, _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite() (+4 more)

## Knowledge Gaps
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `test_adapters.py` to `PluginRegistry`, `.from_file`, `skipif`, `TorchvisionDetector`, `adapters/__init__.py`, `AcdcAdapter`, `bus`, `test_detectors.py`, `.to_common`, `test_class_map.py`, `test_pipeline_commands.py`, `pathlib`, `boss_bench/data/__init__.py`, `.__init__`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `.__init__()`) actually correct?**
  _`ClassMap` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `BatchRunner` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._
- **Why does `Detection` connect `SchemaValidationError` to `ResultSet`, `adapters/__init__.py`, `Detection`, `boss_bench/schema/__init__.py`, `miss_rate.py`, `jsonl.py`, `CocoAdapter`, `test_records.py`, `.run`, `boss_bench/output/__init__.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09388335704125178 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `ResultSet` to `.compute`, `coco_eval`, `boss_bench/schema/__init__.py`, `SchemaValidationError`, `miss_rate.py`, `test_metrics.py`, `jsonl.py`, `test_pipeline_commands.py`, `.run`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._