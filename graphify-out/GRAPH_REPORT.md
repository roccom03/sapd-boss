# Graph Report - sapd-boss  (2026-12-30)

## Corpus Check
- 84 files · ~50,260 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1535 nodes · 3518 edges · 77 communities (53 shown, 24 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 131 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `52910b01`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_costi.py
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- ClassMap
- skipif
- ResultSet
- adapters/__init__.py
- CityscapesFormatAdapter
- commands.py
- metrics/coco.py
- boss_bench/application/__init__.py
- test_reproduce.py
- .from_jsonl
- jsonl.py
- test_class_map.py
- finti.py
- test_metrics.py
- CocoAdapter
- DetectorAdapter
- pytest
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- boss_bench/output/__init__.py
- test_adapters.py
- config.py
- cli.py
- .execute
- _adattatore_coco
- test_pipeline_commands.py
- validation.py
- test_detectors.py
- _bdd
- coco_eval
- calibration.py
- miss_rate.py
- test_pipeline_commands.py
- test_riproducibilita.py
- Detection
- MetricRegistry
- MetricFactory
- pytest
- pipeline.py
- radice
- YoloFormatAdapter
- ExperimentConfig
- test_report.py
- RunMetadata
- MarkdownReportBuilder
- test_torchvision_architettura_reale_senza_pesi
- report.py
- test_download_interrotto_non_lascia_il_file_finale
- test_result_set.py
- bus
- _yolo_finto
- _yolo
- records.py
- ReportBuilder
- LatexReportBuilder
- RobustnessReport
- test_inner_applied_before_outer
- json
- _carica
- test_torchvision_conversione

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
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_costi.py → src/boss_bench/application/config.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (77 total, 24 thin omitted)

### Community 0 - "test_costi.py"
Cohesion: 0.09
Nodes (14): Command, latency_summary(), ComandoIsolato, _config(), test_batch_runner_errore_nel_processo_isolato(), test_batch_runner_esegue_i_comandi_isolati_in_un_processo_nuovo(), test_config_measure_cost_e_threads(), test_config_senza_costo_conserva_dizionario_e_hash() (+6 more)

### Community 1 - "PluginRegistry"
Cohesion: 0.10
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.19
Nodes (13): _documenti(), _git(), _repo(), _script(), test_commit_diverso_da_head_non_guarda_la_cartella_di_lavoro(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script() (+5 more)

### Community 4 - "ClassMap"
Cohesion: 0.07
Nodes (7): _check_values(), FoggyCityscapesAdapter, _check_values(), ExDarkAdapter, read_image_list(), ClassMap, UnmappedClassError

### Community 5 - "skipif"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 6 - "ResultSet"
Cohesion: 0.11
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 7 - "adapters/__init__.py"
Cohesion: 0.10
Nodes (7): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), CityscapesAdapter, boxes_from_bbgt(), _clip()

### Community 8 - "CityscapesFormatAdapter"
Cohesion: 0.13
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, group_boxes_from_instance_ids()

### Community 9 - "commands.py"
Cohesion: 0.19
Nodes (4): library_versions(), processor_name(), seed_everything(), test_nome_del_processore()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.08
Nodes (14): BatchRunner, ComponentNotAvailableError, Components, RunLog, check_components(), check_datasets(), fetch_weights(), _inside() (+6 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.10
Nodes (26): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita() (+18 more)

### Community 13 - ".from_jsonl"
Cohesion: 0.18
Nodes (4): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 14 - "jsonl.py"
Cohesion: 0.16
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _check_latency(), _Prediction

### Community 16 - "finti.py"
Cohesion: 0.13
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, ReteFintaMisurata

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (24): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+16 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.12
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.06
Nodes (7): check_weights(), DetectorAdapter, sha256_of(), WeightsError, coco_categories(), TorchvisionDetector, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.07
Nodes (30): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+22 more)

### Community 23 - "test_records.py"
Cohesion: 0.11
Nodes (17): test_boxes_from_instance_ids(), digest(), image(), run(), test_backlight_brightest_near_top(), test_change_grows_with_severity(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity() (+9 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.17
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "test_adapters.py"
Cohesion: 0.08
Nodes (37): _acdc(), _acdc_json(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo() (+29 more)

### Community 36 - "config.py"
Cohesion: 0.15
Nodes (9): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader, Pipeline (+1 more)

### Community 37 - "cli.py"
Cohesion: 0.10
Nodes (11): build_parser(), _inside(), logged_records(), main(), plan_log(), plan_records(), report_generator(), run_experiments() (+3 more)

### Community 38 - ".execute"
Cohesion: 0.11
Nodes (6): peak_memory_mb(), _peak_working_set_windows(), RunExperiment, git_commit(), test_memoria_di_picco_in_mb(), test_run_experiment_senza_costo_non_scrive_latenze()

### Community 39 - "_adattatore_coco"
Cohesion: 0.13
Nodes (17): _adattatore_coco(), _coco(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante() (+9 more)

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.11
Nodes (14): yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_commit_sporco_solo_per_modifiche_a_codice_e_configurazioni(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi() (+6 more)

### Community 42 - "validation.py"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.12
Nodes (16): ReteFinta, ReteFintaMisurata, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+8 more)

### Community 44 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 45 - "coco_eval"
Cohesion: 0.17
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 46 - "calibration.py"
Cohesion: 0.18
Nodes (4): iou(), ExpectedCalibrationError, _greedy_match(), match_detections()

### Community 47 - "miss_rate.py"
Cohesion: 0.16
Nodes (6): check_inputs(), matched_ground_truth(), box_area(), in_size_range(), MissRate, MissRateLarge

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (17): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _Conta, _ContaRilevamenti, _meta(), _SoloCani (+9 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+5 more)

### Community 54 - "pytest"
Cohesion: 0.25
Nodes (11): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+3 more)

### Community 55 - "pipeline.py"
Cohesion: 0.10
Nodes (4): Evaluator, image_rng(), Perturbation, check_image()

### Community 59 - "ExperimentConfig"
Cohesion: 0.10
Nodes (6): ExperimentConfig, config_hash(), test_chiavi_mancanti_e_tipo(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_hash_stabile_e_sensibile(), test_lettura_file()

### Community 60 - "test_report.py"
Cohesion: 0.17
Nodes (8): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 61 - "RunMetadata"
Cohesion: 0.19
Nodes (3): read_metrics(), RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6()

### Community 66 - "test_torchvision_architettura_reale_senza_pesi"
Cohesion: 0.20
Nodes (4): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 67 - "report.py"
Cohesion: 0.16
Nodes (4): _dataset(), _fmt(), ReportDirector, _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 71 - "test_result_set.py"
Cohesion: 0.08
Nodes (22): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+14 more)

### Community 73 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 75 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 79 - "records.py"
Cohesion: 0.14
Nodes (8): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), Sample

### Community 89 - "json"
Cohesion: 0.06
Nodes (44): _copie(), _metrica(), _pred(), _script(), _scrivi(), test_differenze_non_numeriche_fermano_lo_script(), test_file_mancante(), test_riproduzione_identica_a_meno_del_commit() (+36 more)

### Community 90 - "_carica"
Cohesion: 0.36
Nodes (5): _carica(), test_pesi_veri_misurano_tutti_gli_stadi(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_parametri_non_validi(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 92 - "test_torchvision_conversione"
Cohesion: 0.67
Nodes (4): test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

## Knowledge Gaps
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `ResultSet` to `test_costi.py`, `.compute`, `coco_eval`, `calibration.py`, `miss_rate.py`, `jsonl.py`, `test_metrics.py`, `records.py`, `Detection`, `test_pipeline_commands.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `.__init__()`) actually correct?**
  _`ClassMap` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_costi.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09359605911330049 - nodes in this community are weakly interconnected._
- **Why does `ReportBuilder` connect `ReportBuilder` to `report.py`, `LatexReportBuilder`, `RobustnessReport`, `boss_bench/output/__init__.py`, `MarkdownReportBuilder`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09759759759759759 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `ResultSet` to `report.py`, `test_result_set.py`, `validation.py`, `.from_jsonl`, `jsonl.py`, `records.py`, `Detection`, `pipeline.py`, `test_report.py`, `RunMetadata`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._