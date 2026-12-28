# Graph Report - sapd-boss  (2026-12-27)

## Corpus Check
- 81 files · ~47,233 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1444 nodes · 3280 edges · 79 communities (53 shown, 26 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 113 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7e7178a2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DetectorAdapter
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- ClassMap
- skipif
- ResultSet
- pathlib
- Detection
- _adattatore_coco
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- test_regioni_folla.py
- jsonl.py
- test_class_map.py
- miss_rate.py
- test_metrics.py
- CocoAdapter
- DetectorAdapter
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
- calibration.py
- test_pipeline_commands.py
- validation.py
- test_detectors.py
- Evaluator
- coco_eval
- _acdc
- bus
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- test_map50_and_map50_95_are_different
- MetricRegistry
- test_intervalli.py
- test_adapters.py
- .__init__
- ClassMap
- json
- test_report.py
- PerturbationBuilder
- Path
- MapAt50BySize
- test_result_set.py
- report.py
- test_download_interrotto_non_lascia_il_file_finale
- TorchvisionDetector
- test_result_set.py
- test_tabelle_validazione.py
- parametrize
- _yolo
- test_inner_applied_before_outer
- commands.py
- SchemaValidationError
- ReportBuilder
- LatexReportBuilder
- Any
- RobustnessReport
- MarkdownReportBuilder

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 54 edges
2. `SchemaValidationError` - 42 edges
3. `componenti()` - 37 edges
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
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `finto()` --calls--> `ReproductionResult`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/reproduce.py
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py

## Import Cycles
- None detected.

## Communities (79 total, 26 thin omitted)

### Community 1 - "PluginRegistry"
Cohesion: 0.09
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.13
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.26
Nodes (10): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+2 more)

### Community 4 - "ClassMap"
Cohesion: 0.17
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 5 - "skipif"
Cohesion: 0.10
Nodes (11): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+3 more)

### Community 6 - "ResultSet"
Cohesion: 0.09
Nodes (5): condition_label(), MetricResult, _Metric, ResultSet, test_andata_e_ritorno_jsonl_utf8()

### Community 7 - "pathlib"
Cohesion: 0.09
Nodes (8): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_instance_ids(), CityscapesAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids(), HomeObjectsAdapter

### Community 8 - "Detection"
Cohesion: 0.09
Nodes (3): CityscapesFormatAdapter, Detection, Sample

### Community 9 - "_adattatore_coco"
Cohesion: 0.19
Nodes (13): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+5 more)

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.12
Nodes (10): check_datasets(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionResult, _trial_dir() (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita() (+16 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.22
Nodes (9): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+1 more)

### Community 14 - "jsonl.py"
Cohesion: 0.24
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 15 - "test_class_map.py"
Cohesion: 0.07
Nodes (12): UnmappedClassError, cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_cartella_mancante(), test_from_directory_chiavi_errate(), test_from_directory_senza_file() (+4 more)

### Community 16 - "miss_rate.py"
Cohesion: 0.19
Nodes (4): check_inputs(), box_area(), MissRate, MissRateLarge

### Community 17 - "test_metrics.py"
Cohesion: 0.11
Nodes (18): det(), gt(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_map50_false_positive_ranked_first(), test_map50_large_e_ap_a_iou_050(), test_map50_large_ignora_previsioni_fuori_fascia_non_abbinate(), test_map50_large_non_definita_senza_oggetti_grandi() (+10 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.12
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.11
Nodes (5): check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.12
Nodes (20): test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_non_valido(), test_sample_non_valido(), _metti(), _modifica() (+12 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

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
Cohesion: 0.23
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.08
Nodes (15): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+7 more)

### Community 37 - "cli.py"
Cohesion: 0.07
Nodes (14): build_parser(), _inside(), logged_records(), main(), plan_log(), plan_records(), report_generator(), run_experiments() (+6 more)

### Community 38 - "boss_bench/application/__init__.py"
Cohesion: 0.15
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 39 - "test_tabelle_conclusioni.py"
Cohesion: 0.36
Nodes (4): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora()

### Community 40 - "calibration.py"
Cohesion: 0.16
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.12
Nodes (12): yaml_esperimento(), _config(), _ContaRilevamenti, test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_senza_registri_collegati() (+4 more)

### Community 42 - "validation.py"
Cohesion: 0.12
Nodes (12): checked(), _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate() (+4 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.07
Nodes (30): build_model(), _carica(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore() (+22 more)

### Community 44 - "Evaluator"
Cohesion: 0.15
Nodes (4): Evaluator, test_coco_evaluation_shared_between_metrics(), test_evaluator_with_registry(), test_new_metric_without_touching_code()

### Community 46 - "_acdc"
Cohesion: 0.28
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 47 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (16): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _Conta, _meta(), _SoloCani, test_pipeline_aggiunge_a_un_insieme_esistente() (+8 more)

### Community 49 - "test_registries.py"
Cohesion: 0.07
Nodes (14): Conteggio, RegistroMetriche, RegistroPerturbazioni, test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto() (+6 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+5 more)

### Community 53 - "test_intervalli.py"
Cohesion: 0.25
Nodes (11): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+3 more)

### Community 56 - "test_adapters.py"
Cohesion: 0.16
Nodes (13): _cityscapes(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_cityscapes_non_legge_le_immagini_con_nebbia() (+5 more)

### Community 57 - ".__init__"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 59 - "json"
Cohesion: 0.24
Nodes (8): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), test_run_log_e_batch_runner()

### Community 60 - "test_report.py"
Cohesion: 0.17
Nodes (8): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 71 - "test_result_set.py"
Cohesion: 0.14
Nodes (11): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni() (+3 more)

### Community 72 - "test_tabelle_validazione.py"
Cohesion: 0.46
Nodes (6): _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero(), test_indice_ignora_i_valori_e_rifiuta_confronti_incoerenti(), test_tabelle_complete_su_una_cartella()

### Community 75 - "parametrize"
Cohesion: 0.22
Nodes (8): _exdark_con_lista(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_parametri_non_validi(), test_exdark_argomenti_non_validi(), test_exdark_filtri(), test_exdark_lista_mancante_o_incompleta(), test_read_image_list_errori()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 78 - "commands.py"
Cohesion: 0.08
Nodes (10): Command, ComponentNotAvailableError, Components, RunExperiment, git_commit(), library_versions(), seed_everything(), ConfigLoader (+2 more)

### Community 79 - "SchemaValidationError"
Cohesion: 0.08
Nodes (15): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text() (+7 more)

## Knowledge Gaps
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `skipif`, `TorchvisionDetector`, `pathlib`, `test_detectors.py`, `test_class_map.py`, `test_pipeline_commands.py`, `bus`, `CocoAdapter`, `DetectorAdapter`, `.__init__`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09388335704125178 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `ResultSet` to `check_inputs`, `pathlib`, `Detection`, `calibration.py`, `test_pipeline_commands.py`, `Evaluator`, `coco_eval`, `SchemaValidationError`, `miss_rate.py`, `test_pipeline_commands.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12857142857142856 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `ResultSet` to `report.py`, `boss_bench/application/__init__.py`, `pathlib`, `Detection`, `test_result_set.py`, `validation.py`, `SchemaValidationError`, `test_report.py`, `Path`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._