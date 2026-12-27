# Graph Report - sapd-boss  (2026-12-27)

## Corpus Check
- 81 files · ~46,837 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1441 nodes · 3262 edges · 86 communities (54 shown, 32 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 116 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `14fbcb28`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DetectorAdapter
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- numpy
- skipif
- ResultSet
- pathlib
- Detection
- _adattatore_coco
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- test_regioni_folla.py
- RunRecord
- test_class_map.py
- .from_directory
- test_metrics.py
- CocoAdapter
- detectors/base.py
- pytest
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- boss_bench/output/__init__.py
- _immagine
- PluginRegistry
- cli.py
- boss_bench/application/__init__.py
- test_tabelle_conclusioni.py
- Detection
- test_pipeline_commands.py
- boss_bench/schema/__init__.py
- test_detectors.py
- .get
- coco_eval
- environment.py
- finti.py
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- MetricResult
- MetricRegistry
- test_intervalli.py
- check_components
- Sample
- test_adapters.py
- ClassMap
- ClassMap
- json
- test_report.py
- PerturbationBuilder
- Path
- perturbations_to_list
- MapAt50BySize
- test_result_set.py
- RunMetadata
- report.py
- test_download_interrotto_non_lascia_il_file_finale
- TorchvisionDetector
- test_result_set.py
- test_tabelle_validazione.py
- test_pipeline_valuta_solo_le_classi_annotate
- UltralyticsDetector
- parametrize
- _yolo
- test_inner_applied_before_outer
- commands.py
- records.py
- ReportBuilder
- LatexReportBuilder
- Any
- .from_dict
- RobustnessReport
- MarkdownReportBuilder

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 54 edges
2. `SchemaValidationError` - 42 edges
3. `componenti()` - 36 edges
4. `ResultSet` - 31 edges
5. `Detection` - 24 edges
6. `MetricResult` - 24 edges
7. `reproduce()` - 24 edges
8. `DetectorAdapter` - 22 edges
9. `Metric` - 22 edges
10. `DatasetAdapter` - 22 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `test_comando_report_solo_esecuzioni_del_piano()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (86 total, 32 thin omitted)

### Community 1 - "PluginRegistry"
Cohesion: 0.17
Nodes (7): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.31
Nodes (9): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+1 more)

### Community 4 - "numpy"
Cohesion: 0.14
Nodes (10): meta(), metadati(), righe_esempio(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_from_dict_campo_mancante() (+2 more)

### Community 5 - "skipif"
Cohesion: 0.12
Nodes (8): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero()

### Community 7 - "pathlib"
Cohesion: 0.10
Nodes (7): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), boxes_from_bbgt(), _clip(), ExDarkAdapter

### Community 8 - "Detection"
Cohesion: 0.12
Nodes (5): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids()

### Community 9 - "_adattatore_coco"
Cohesion: 0.17
Nodes (14): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+6 more)

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.13
Nodes (12): main(), plan_records(), fetch_weights(), _inside(), read_plan(), reproduce(), ReproductionPlan, ReproductionResult (+4 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.11
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita() (+16 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.19
Nodes (10): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+2 more)

### Community 14 - "RunRecord"
Cohesion: 0.13
Nodes (4): logged_records(), RunRecord, ReportGenerator, test_registro_con_righe_senza_protocollo_della_rete()

### Community 15 - "test_class_map.py"
Cohesion: 0.13
Nodes (8): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_chiavi_errate(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito(), test_tabelle_non_valide()

### Community 16 - ".from_directory"
Cohesion: 0.15
Nodes (8): test_exdark_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_exdark_copre_le_classi(), test_tabella_homeobjects_copre_tutte_le_classi(), test_from_directory_cartella_mancante(), test_from_directory_senza_file(), test_tabella_coco_copre_le_classi_delle_reti()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "detectors/base.py"
Cohesion: 0.27
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 20 - "pytest"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.10
Nodes (9): check_inputs(), iou(), Metric, _greedy_match(), matched_ground_truth(), box_area(), MissRate, MissRateLarge (+1 more)

### Community 23 - "test_records.py"
Cohesion: 0.09
Nodes (21): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_group_boxes_from_instance_ids(), digest(), image(), run(), test_backlight_brightest_near_top(), test_change_grows_with_severity() (+13 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.17
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "_immagine"
Cohesion: 0.15
Nodes (16): _acdc(), _acdc_json(), _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id() (+8 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.12
Nodes (9): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+1 more)

### Community 37 - "cli.py"
Cohesion: 0.10
Nodes (6): build_parser(), _inside(), report_generator(), run_experiments(), BatchRunner, RunLog

### Community 39 - "test_tabelle_conclusioni.py"
Cohesion: 0.36
Nodes (4): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora()

### Community 40 - "Detection"
Cohesion: 0.17
Nodes (3): ExpectedCalibrationError, match_detections(), Detection

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.12
Nodes (13): yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_commit_sporco_solo_per_modifiche_a_codice_e_configurazioni(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi() (+5 more)

### Community 42 - "boss_bench/schema/__init__.py"
Cohesion: 0.08
Nodes (19): SchemaValidationError, dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _check_latency(), checked() (+11 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.07
Nodes (31): bus(), _carica(), cmap(), immagine(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights() (+23 more)

### Community 45 - "coco_eval"
Cohesion: 0.17
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 46 - "environment.py"
Cohesion: 0.17
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 47 - "finti.py"
Cohesion: 0.17
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.10
Nodes (13): DatasetFinto, ReteFinta, Rumore, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale() (+5 more)

### Community 49 - "test_registries.py"
Cohesion: 0.09
Nodes (16): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice() (+8 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.17
Nodes (11): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+3 more)

### Community 53 - "test_intervalli.py"
Cohesion: 0.23
Nodes (11): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+3 more)

### Community 56 - "test_adapters.py"
Cohesion: 0.11
Nodes (22): _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _exdark_con_lista(), test_acdc_base_name() (+14 more)

### Community 57 - "ClassMap"
Cohesion: 0.09
Nodes (5): _check_values(), _check_values(), read_image_list(), ClassMap, UnmappedClassError

### Community 59 - "json"
Cohesion: 0.36
Nodes (7): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio()

### Community 60 - "test_report.py"
Cohesion: 0.17
Nodes (8): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 63 - "perturbations_to_list"
Cohesion: 0.22
Nodes (3): condition_label(), perturbations_to_list(), test_andata_e_ritorno_jsonl_utf8()

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 70 - "TorchvisionDetector"
Cohesion: 0.11
Nodes (4): build_model(), coco_categories(), TorchvisionDetector, test_torchvision_architettura_non_supportata()

### Community 71 - "test_result_set.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 72 - "test_tabelle_validazione.py"
Cohesion: 0.46
Nodes (6): _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero(), test_indice_ignora_i_valori_e_rifiuta_confronti_incoerenti(), test_tabelle_complete_su_una_cartella()

### Community 73 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

### Community 75 - "parametrize"
Cohesion: 0.33
Nodes (5): test_acdc_argomenti_non_validi(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_load_image_restituisce_rgb_uint8(), test_read_image_list_errori()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 78 - "commands.py"
Cohesion: 0.14
Nodes (7): Command, Components, RunExperiment, ConfigLoader, image_rng(), Pipeline, check_datasets()

### Community 79 - "records.py"
Cohesion: 0.20
Nodes (7): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

## Knowledge Gaps
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `DetectorAdapter`, `PluginRegistry`, `TorchvisionDetector`, `pathlib`, `Detection`, `UltralyticsDetector`, `test_detectors.py`, `test_class_map.py`, `.from_directory`, `CocoAdapter`, `test_adapters.py`, `ClassMap`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `DetectorAdapter` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `ResultSet` to `RunMetadata`, `report.py`, `boss_bench/application/__init__.py`, `test_result_set.py`, `Detection`, `boss_bench/schema/__init__.py`, `MetricResult`, `test_report.py`, `Path`, `perturbations_to_list`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `boss_bench/schema/__init__.py` to `DetectorAdapter`, `RunMetadata`, `ResultSet`, `pathlib`, `Detection`, `records.py`, `CocoAdapter`, `MetricResult`, `Sample`, `ClassMap`, `boss_bench/output/__init__.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._