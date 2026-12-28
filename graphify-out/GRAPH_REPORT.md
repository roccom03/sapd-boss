# Graph Report - sapd-boss  (2026-12-28)

## Corpus Check
- 81 files · ~47,488 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1457 nodes · 3292 edges · 84 communities (57 shown, 27 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 122 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `25cf5c01`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ExperimentConfig
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- test_adapters.py
- skipif
- ResultSet
- pathlib
- Detection
- commands.py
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
- test_records.py
- coco_eval
- _acdc
- ClassMap
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- test_map50_and_map50_95_are_different
- MetricRegistry
- test_intervalli.py
- finti.py
- ModelloTorchvisionFinto
- _adattatore_coco
- .__init__
- YoloFormatAdapter
- json
- test_report.py
- PerturbationBuilder
- perturbations_to_list
- test_pipeline_valuta_solo_le_classi_annotate
- MapAt50BySize
- test_result_set.py
- _acdc
- report.py
- check_inputs
- test_download_interrotto_non_lascia_il_file_finale
- TorchvisionDetector
- test_result_set.py
- test_tabelle_validazione.py
- bus
- meta
- YoloFinto
- _yolo
- test_inner_applied_before_outer
- SchemaValidationError
- ReportBuilder
- LatexReportBuilder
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
- `finto()` --calls--> `ReproductionResult`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/reproduce.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (84 total, 27 thin omitted)

### Community 1 - "PluginRegistry"
Cohesion: 0.10
Nodes (6): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.20
Nodes (13): _documenti(), _git(), _repo(), _script(), test_commit_diverso_da_head_non_guarda_la_cartella_di_lavoro(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script() (+5 more)

### Community 4 - "test_adapters.py"
Cohesion: 0.12
Nodes (18): _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti() (+10 more)

### Community 5 - "skipif"
Cohesion: 0.12
Nodes (11): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+3 more)

### Community 6 - "ResultSet"
Cohesion: 0.11
Nodes (5): condition_label(), MetricResult, _check_latency(), _Metric, ResultSet

### Community 7 - "pathlib"
Cohesion: 0.10
Nodes (4): DatasetAdapter, load_image(), Bdd100kAdapter, Sample

### Community 8 - "Detection"
Cohesion: 0.15
Nodes (4): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, group_boxes_from_instance_ids()

### Community 9 - "commands.py"
Cohesion: 0.09
Nodes (8): Command, RunExperiment, config_hash(), git_commit(), library_versions(), seed_everything(), DatasetRegistry, DetectorRegistry

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.11
Nodes (12): ComponentNotAvailableError, Components, RunLog, check_components(), check_datasets(), fetch_weights(), _inside(), read_plan() (+4 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.10
Nodes (26): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita() (+18 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.15
Nodes (11): match_image(), _riga(), D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente() (+3 more)

### Community 14 - "jsonl.py"
Cohesion: 0.16
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_run_experiment_scrive_risultati_validi(), test_esempio_valido_si_rilegge_identico()

### Community 15 - "test_class_map.py"
Cohesion: 0.10
Nodes (11): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_cartella_mancante(), test_from_directory_chiavi_errate(), test_from_directory_senza_file(), test_from_directory_source_diverso_dal_file() (+3 more)

### Community 16 - "miss_rate.py"
Cohesion: 0.19
Nodes (4): box_area(), in_size_range(), MissRate, MissRateLarge

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (24): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+16 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.07
Nodes (6): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.17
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
Cohesion: 0.19
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), paired_drop_interval(), drop() (+1 more)

### Community 35 - "_immagine"
Cohesion: 0.17
Nodes (15): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+7 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.12
Nodes (11): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader, Pipeline (+3 more)

### Community 37 - "cli.py"
Cohesion: 0.07
Nodes (13): build_parser(), _inside(), logged_records(), main(), plan_log(), plan_records(), report_generator(), run_experiments() (+5 more)

### Community 39 - "test_tabelle_conclusioni.py"
Cohesion: 0.36
Nodes (4): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora()

### Community 40 - "calibration.py"
Cohesion: 0.14
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.09
Nodes (14): yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_commit_sporco_solo_per_modifiche_a_codice_e_configurazioni(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_senza_registri_collegati() (+6 more)

### Community 42 - "validation.py"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.10
Nodes (22): _carica(), ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone() (+14 more)

### Community 44 - "test_records.py"
Cohesion: 0.19
Nodes (9): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_from_dict_campo_mancante(), test_sample_non_valido() (+1 more)

### Community 47 - "ClassMap"
Cohesion: 0.11
Nodes (3): FoggyCityscapesAdapter, ClassMap, UnmappedClassError

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.10
Nodes (13): DatasetFinto, ReteFinta, Rumore, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale() (+5 more)

### Community 49 - "test_registries.py"
Cohesion: 0.11
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.11
Nodes (14): image_rng(), _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo() (+6 more)

### Community 53 - "test_intervalli.py"
Cohesion: 0.28
Nodes (10): det(), gt(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione(), test_mancati_per_immagine_come_missrate() (+2 more)

### Community 54 - "finti.py"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 55 - "ModelloTorchvisionFinto"
Cohesion: 0.25
Nodes (6): ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 56 - "_adattatore_coco"
Cohesion: 0.13
Nodes (17): _adattatore_coco(), _coco(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante() (+9 more)

### Community 57 - ".__init__"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 59 - "json"
Cohesion: 0.33
Nodes (7): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio()

### Community 60 - "test_report.py"
Cohesion: 0.17
Nodes (8): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 62 - "perturbations_to_list"
Cohesion: 0.29
Nodes (3): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8()

### Community 63 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - "_acdc"
Cohesion: 0.29
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 67 - "report.py"
Cohesion: 0.16
Nodes (4): _dataset(), _fmt(), ReportDirector, _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 70 - "TorchvisionDetector"
Cohesion: 0.14
Nodes (3): build_model(), coco_categories(), TorchvisionDetector

### Community 71 - "test_result_set.py"
Cohesion: 0.20
Nodes (10): metadati(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table() (+2 more)

### Community 72 - "test_tabelle_validazione.py"
Cohesion: 0.46
Nodes (6): _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero(), test_indice_ignora_i_valori_e_rifiuta_confronti_incoerenti(), test_tabelle_complete_su_una_cartella()

### Community 73 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 79 - "SchemaValidationError"
Cohesion: 0.13
Nodes (8): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), test_metric_result_valido_e_andata_ritorno()

### Community 85 - "MarkdownReportBuilder"
Cohesion: 0.15
Nodes (3): MarkdownReportBuilder, read_metrics(), ReportGenerator

## Knowledge Gaps
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `test_adapters.py`, `skipif`, `TorchvisionDetector`, `pathlib`, `bus`, `test_detectors.py`, `test_class_map.py`, `CocoAdapter`, `DetectorAdapter`, `.__init__`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `ExperimentConfig` be split into smaller, more focused modules?**
  _Cohesion score 0.13970588235294118 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `ResultSet`, `pathlib`, `validation.py`, `_acdc`, `jsonl.py`, `CocoAdapter`, `DetectorAdapter`, `test_map50_and_map50_95_are_different`, `.__init__`, `boss_bench/output/__init__.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.0967741935483871 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `ResultSet` to `check_inputs`, `boss_bench/application/__init__.py`, `pathlib`, `calibration.py`, `coco_eval`, `_acdc`, `SchemaValidationError`, `miss_rate.py`, `test_metrics.py`, `test_pipeline_commands.py`, `test_pipeline_valuta_solo_le_classi_annotate`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._