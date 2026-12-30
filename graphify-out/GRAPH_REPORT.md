# Graph Report - 44  (2026-12-30)

## Corpus Check
- 84 files · ~50,192 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1533 nodes · 3511 edges · 82 communities (55 shown, 27 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 131 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c199919a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .run_all
- PluginRegistry
- test_bootstrap.py
- test_prepara_consegna.py
- ClassMap
- .from_directory
- ResultSet
- pathlib
- pipeline.py
- .get
- metrics/coco.py
- commands.py
- test_reproduce.py
- test_regioni_folla.py
- boss_bench/schema/__init__.py
- MapAt50BySize
- finti.py
- test_metrics.py
- CocoAdapter
- DetectorAdapter
- pytest
- metrics/__init__.py
- test_perturbations.py
- perturbations/__init__.py
- boss_bench/output/__init__.py
- Path
- parse_experiments
- cli.py
- test_costi.py
- test_adapters.py
- check_inputs
- yaml_esperimento
- validation.py
- test_detectors.py
- coco_eval
- Detection
- miss_rate.py
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- test_records.py
- MetricRegistry
- test_intervalli.py
- .run
- .__init__
- YoloFormatAdapter
- config_hash
- test_report.py
- RunMetadata
- Path
- json
- TorchvisionDetector
- report.py
- test_download_interrotto_non_lascia_il_file_finale
- test_result_set.py
- test_tabella_costi.py
- bus
- numpy
- _yolo
- SchemaValidationError
- ReportBuilder
- LatexReportBuilder
- Any
- RobustnessReport
- MarkdownReportBuilder
- test_inner_applied_before_outer
- test_tabelle_validazione.py
- _carica
- ModelloTorchvisionFinto
- YoloFinto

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
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `test_comando_report_solo_esecuzioni_del_piano()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py

## Import Cycles
- None detected.

## Communities (82 total, 27 thin omitted)

### Community 0 - ".run_all"
Cohesion: 0.24
Nodes (3): ComandoIsolato, test_batch_runner_errore_nel_processo_isolato(), test_batch_runner_esegue_i_comandi_isolati_in_un_processo_nuovo()

### Community 1 - "PluginRegistry"
Cohesion: 0.18
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "test_bootstrap.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.10
Nodes (26): _copie(), _metrica(), _pred(), _script(), _scrivi(), test_differenze_non_numeriche_fermano_lo_script(), test_file_mancante(), test_riproduzione_identica_a_meno_del_commit() (+18 more)

### Community 4 - "ClassMap"
Cohesion: 0.14
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 5 - ".from_directory"
Cohesion: 0.05
Nodes (23): UnmappedClassError, test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero() (+15 more)

### Community 6 - "ResultSet"
Cohesion: 0.11
Nodes (7): condition_label(), MetricResult, perturbations_to_list(), _check_latency(), _Metric, _Prediction, ResultSet

### Community 7 - "pathlib"
Cohesion: 0.08
Nodes (11): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), boxes_from_instance_ids(), CityscapesAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids() (+3 more)

### Community 8 - "pipeline.py"
Cohesion: 0.18
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "commands.py"
Cohesion: 0.07
Nodes (14): BatchRunner, Command, ComponentNotAvailableError, Components, RunExperiment, RunLog, ExperimentConfig, read_experiments() (+6 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.09
Nodes (29): componenti(), _config(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati(), Generatore, Scaricatore, _scrivi() (+21 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.22
Nodes (9): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+1 more)

### Community 14 - "boss_bench/schema/__init__.py"
Cohesion: 0.12
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_esempio_valido_si_rilegge_identico()

### Community 16 - "finti.py"
Cohesion: 0.14
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, ReteFintaMisurata

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (24): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+16 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.06
Nodes (6): MetricFactory, PerturbationBuilder, acdc_base_name(), AcdcAdapter, CityscapesFormatAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.12
Nodes (5): check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.09
Nodes (29): _cityscapes(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_boxes_from_instance_ids_errori(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso() (+21 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_perturbations.py"
Cohesion: 0.15
Nodes (12): digest(), image(), run(), test_change_grows_with_severity(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+4 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.18
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "Path"
Cohesion: 0.13
Nodes (18): _acdc(), _acdc_json(), _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti() (+10 more)

### Community 36 - "parse_experiments"
Cohesion: 0.16
Nodes (7): _names(), _non_negative_int(), parse_conditions(), parse_experiments(), test_config_costo_valori_non_validi(), test_config_measure_cost_e_threads(), test_config_senza_costo_conserva_dizionario_e_hash()

### Community 37 - "cli.py"
Cohesion: 0.07
Nodes (16): _inside(), logged_records(), plan_log(), plan_records(), RunRecord, ConfigError, ConfigLoader, fetch_weights() (+8 more)

### Community 38 - "test_costi.py"
Cohesion: 0.08
Nodes (15): peak_memory_mb(), _peak_working_set_windows(), git_commit(), library_versions(), processor_name(), seed_everything(), _config(), test_memoria_di_picco_in_mb() (+7 more)

### Community 39 - "test_adapters.py"
Cohesion: 0.11
Nodes (31): _adattatore_coco(), _bdd(), _bdd_etichetta(), _coco(), _exdark_con_lista(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine() (+23 more)

### Community 41 - "yaml_esperimento"
Cohesion: 0.07
Nodes (15): build_parser(), main(), report_generator(), run_experiments(), test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti() (+7 more)

### Community 42 - "validation.py"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.12
Nodes (16): ReteFinta, ReteFintaMisurata, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+8 more)

### Community 46 - "Detection"
Cohesion: 0.14
Nodes (5): iou(), _greedy_match(), match_detections(), matched_ground_truth(), Detection

### Community 47 - "miss_rate.py"
Cohesion: 0.19
Nodes (4): box_area(), in_size_range(), MissRate, MissRateLarge

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (18): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _Conta, _ContaRilevamenti, _meta(), _SoloCani (+10 more)

### Community 49 - "test_registries.py"
Cohesion: 0.10
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.17
Nodes (11): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+3 more)

### Community 51 - "test_records.py"
Cohesion: 0.17
Nodes (9): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_non_valido(), test_sample_non_valido() (+1 more)

### Community 54 - "test_intervalli.py"
Cohesion: 0.25
Nodes (11): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+3 more)

### Community 55 - ".run"
Cohesion: 0.08
Nodes (3): latency_summary(), check_image(), test_riassunto_delle_latenze()

### Community 57 - ".__init__"
Cohesion: 0.20
Nodes (4): _check_values(), _check_values(), ExDarkAdapter, read_image_list()

### Community 60 - "test_report.py"
Cohesion: 0.16
Nodes (9): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_comando_report_solo_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali() (+1 more)

### Community 61 - "RunMetadata"
Cohesion: 0.18
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 64 - "json"
Cohesion: 0.28
Nodes (8): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), test_run_log_e_batch_runner()

### Community 66 - "TorchvisionDetector"
Cohesion: 0.15
Nodes (4): build_model(), coco_categories(), TorchvisionDetector, test_torchvision_architettura_non_supportata()

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 71 - "test_result_set.py"
Cohesion: 0.14
Nodes (12): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 72 - "test_tabella_costi.py"
Cohesion: 0.27
Nodes (7): _script(), _serie(), test_macchine_diverse(), test_serie_assente(), test_tabella_con_valori_macchina_e_sorgenti(), test_tabella_della_relazione_rigenerata_identica(), test_valore_mancante()

### Community 73 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 75 - "numpy"
Cohesion: 0.18
Nodes (11): test_boxes_from_instance_ids(), _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), test_backlight_brightest_near_top() (+3 more)

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 79 - "SchemaValidationError"
Cohesion: 0.10
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), Sample (+1 more)

### Community 89 - "test_tabelle_validazione.py"
Cohesion: 0.20
Nodes (10): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora(), _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero() (+2 more)

### Community 90 - "_carica"
Cohesion: 0.27
Nodes (6): _carica(), test_pesi_veri_misurano_tutti_gli_stadi(), test_pesi_veri_trovano_autobus_e_persone(), test_torchvision_architettura_reale_senza_pesi(), test_ultralytics_parametri_non_validi(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 92 - "ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

## Knowledge Gaps
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `TorchvisionDetector`, `.from_directory`, `_carica`, `pathlib`, `bus`, `commands.py`, `CocoAdapter`, `DetectorAdapter`, `.from_file`, `.__init__`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `.__init__()`) actually correct?**
  _`ClassMap` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_bootstrap.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `DatasetAdapter` connect `pathlib` to `ClassMap`, `.from_directory`, `.get`, `Detection`, `SchemaValidationError`, `test_pipeline_commands.py`, `CocoAdapter`, `.run`, `.__init__`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `test_prepara_consegna.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1024390243902439 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `ResultSet` to `check_inputs`, `coco_eval`, `Detection`, `miss_rate.py`, `boss_bench/schema/__init__.py`, `test_metrics.py`, `SchemaValidationError`, `test_pipeline_commands.py`, `.run`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Should `ClassMap` be split into smaller, more focused modules?**
  _Cohesion score 0.1383399209486166 - nodes in this community are weakly interconnected._