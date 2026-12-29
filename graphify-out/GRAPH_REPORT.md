# Graph Report - sapd-boss  (2026-12-30)

## Corpus Check
- 84 files · ~50,100 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1530 nodes · 3511 edges · 96 communities (64 shown, 32 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 136 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7cde49b4`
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
- test_costi.py
- _adattatore_coco
- .compute
- test_pipeline_commands.py
- validation.py
- test_detectors.py
- SchemaValidationError
- coco_eval
- boss_bench/schema/__init__.py
- miss_rate.py
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- test_records.py
- MetricRegistry
- test_confronta_riproduzione.py
- pytest
- .run
- test_adapters.py
- .__init__
- YoloFormatAdapter
- ExperimentConfig
- test_report.py
- RunMetadata
- Path
- _acdc
- test_estrai_metriche.py
- test_result_set.py
- .from_file
- report.py
- RunExperiment
- test_download_interrotto_non_lascia_il_file_finale
- TorchvisionDetector
- test_result_set.py
- test_tabella_costi.py
- bus
- parametrize
- numpy
- _yolo
- test_pipeline_valuta_solo_le_classi_annotate
- records.py
- ReportBuilder
- LatexReportBuilder
- Any
- Generatore
- RobustnessReport
- MarkdownReportBuilder
- test_inner_applied_before_outer
- UltralyticsDetector
- test_cli_passa_le_opzioni_a_reproduce
- importlib_util
- _carica
- test_tabelle_validazione.py
- ModelloTorchvisionFinto
- .records
- YoloFinto
- radice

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
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py

## Import Cycles
- None detected.

## Communities (96 total, 32 thin omitted)

### Community 0 - "BatchRunner"
Cohesion: 0.15
Nodes (5): BatchRunner, Command, ComandoIsolato, test_batch_runner_errore_nel_processo_isolato(), test_batch_runner_esegue_i_comandi_isolati_in_un_processo_nuovo()

### Community 1 - "PluginRegistry"
Cohesion: 0.10
Nodes (8): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.25
Nodes (11): _documenti(), _git(), _repo(), _script(), test_commit_diverso_da_head_non_guarda_la_cartella_di_lavoro(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script() (+3 more)

### Community 4 - "test_adapters.py"
Cohesion: 0.09
Nodes (9): FoggyCityscapesAdapter, ClassMap, UnmappedClassError, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo() (+1 more)

### Community 5 - "skipif"
Cohesion: 0.12
Nodes (11): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+3 more)

### Community 6 - "ResultSet"
Cohesion: 0.10
Nodes (6): condition_label(), MetricResult, _check_latency(), _Metric, ResultSet, test_andata_e_ritorno_jsonl_utf8()

### Community 7 - "adapters/__init__.py"
Cohesion: 0.08
Nodes (10): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), boxes_from_instance_ids(), CityscapesAdapter, group_boxes_from_instance_ids(), boxes_from_bbgt() (+2 more)

### Community 9 - "commands.py"
Cohesion: 0.10
Nodes (7): MetricFactory, PerturbationBuilder, git_commit(), library_versions(), processor_name(), seed_everything(), test_nome_del_processore()

### Community 10 - "metrics/coco.py"
Cohesion: 0.12
Nodes (8): MapAt50, MapAt50_95, MapAt50BySize, MapAt50Large, RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.09
Nodes (13): ComponentNotAvailableError, Components, RunLog, check_components(), check_datasets(), fetch_weights(), _inside(), read_plan() (+5 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.13
Nodes (24): componenti(), Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_fetch_weights_elenco_non_valido() (+16 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.16
Nodes (11): _riga(), D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla() (+3 more)

### Community 14 - "jsonl.py"
Cohesion: 0.16
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _Prediction, test_esempio_valido_si_rilegge_identico()

### Community 15 - "test_class_map.py"
Cohesion: 0.11
Nodes (13): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory_cartella_mancante() (+5 more)

### Community 16 - "finti.py"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (24): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+16 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "pathlib"
Cohesion: 0.11
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 20 - "pytest"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 23 - "test_records.py"
Cohesion: 0.15
Nodes (12): digest(), image(), run(), test_change_grows_with_severity(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+4 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.18
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "_immagine"
Cohesion: 0.23
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 36 - "config.py"
Cohesion: 0.22
Nodes (7): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_config_costo_valori_non_validi()

### Community 37 - "cli.py"
Cohesion: 0.11
Nodes (11): build_parser(), _inside(), logged_records(), main(), plan_log(), plan_records(), report_generator(), run_experiments() (+3 more)

### Community 38 - "test_costi.py"
Cohesion: 0.13
Nodes (12): peak_memory_mb(), _peak_working_set_windows(), _config(), test_config_measure_cost_e_threads(), test_config_senza_costo_conserva_dizionario_e_hash(), test_memoria_di_picco_in_mb(), test_rete_che_non_misura_il_modello_si_ferma(), test_run_experiment_fissa_i_thread() (+4 more)

### Community 39 - "_adattatore_coco"
Cohesion: 0.19
Nodes (13): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+5 more)

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.13
Nodes (12): yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_commit_sporco_solo_per_modifiche_a_codice_e_configurazioni(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi() (+4 more)

### Community 42 - "validation.py"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.12
Nodes (16): ReteFinta, ReteFintaMisurata, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+8 more)

### Community 46 - "boss_bench/schema/__init__.py"
Cohesion: 0.13
Nodes (6): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth(), Detection

### Community 47 - "miss_rate.py"
Cohesion: 0.19
Nodes (4): box_area(), in_size_range(), MissRate, MissRateLarge

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.09
Nodes (14): DatasetFinto, ReteFinta, ReteFintaMisurata, Rumore, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori() (+6 more)

### Community 49 - "test_registries.py"
Cohesion: 0.10
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.11
Nodes (14): image_rng(), _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo() (+6 more)

### Community 51 - "test_records.py"
Cohesion: 0.13
Nodes (11): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide() (+3 more)

### Community 53 - "test_confronta_riproduzione.py"
Cohesion: 0.45
Nodes (10): _copie(), _metrica(), _pred(), _script(), _scrivi(), test_differenze_non_numeriche_fermano_lo_script(), test_file_mancante(), test_riproduzione_identica_a_meno_del_commit() (+2 more)

### Community 54 - "pytest"
Cohesion: 0.28
Nodes (10): det(), gt(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione(), test_mancati_per_immagine_come_missrate() (+2 more)

### Community 55 - ".run"
Cohesion: 0.08
Nodes (6): Evaluator, latency_summary(), Perturbation, check_image(), DetectorAdapter, test_riassunto_delle_latenze()

### Community 56 - "test_adapters.py"
Cohesion: 0.16
Nodes (13): _cityscapes(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_cityscapes_non_legge_le_immagini_con_nebbia() (+5 more)

### Community 57 - ".__init__"
Cohesion: 0.12
Nodes (6): _check_values(), _check_values(), ExDarkAdapter, read_image_list(), test_from_directory(), test_tabella_coco_copre_le_classi_delle_reti()

### Community 59 - "ExperimentConfig"
Cohesion: 0.15
Nodes (3): ExperimentConfig, config_hash(), test_hash_stabile_e_sensibile()

### Community 60 - "test_report.py"
Cohesion: 0.17
Nodes (8): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 61 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 63 - "_acdc"
Cohesion: 0.29
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 64 - "test_estrai_metriche.py"
Cohesion: 0.40
Nodes (7): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio()

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - ".from_file"
Cohesion: 0.20
Nodes (4): build_model(), coco_categories(), test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 68 - "RunExperiment"
Cohesion: 0.19
Nodes (3): RunExperiment, ConfigLoader, Pipeline

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 71 - "test_result_set.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 72 - "test_tabella_costi.py"
Cohesion: 0.33
Nodes (6): _script(), _serie(), test_macchine_diverse(), test_serie_assente(), test_tabella_con_valori_macchina_e_sorgenti(), test_valore_mancante()

### Community 73 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 74 - "parametrize"
Cohesion: 0.22
Nodes (8): _exdark_con_lista(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_parametri_non_validi(), test_exdark_argomenti_non_validi(), test_exdark_filtri(), test_exdark_lista_mancante_o_incompleta(), test_read_image_list_errori()

### Community 75 - "numpy"
Cohesion: 0.15
Nodes (13): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_group_boxes_from_instance_ids(), _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato() (+5 more)

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 78 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

### Community 79 - "records.py"
Cohesion: 0.13
Nodes (9): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text(), test_detection_valida_e_andata_ritorno() (+1 more)

### Community 89 - "importlib_util"
Cohesion: 0.36
Nodes (4): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora()

### Community 90 - "_carica"
Cohesion: 0.36
Nodes (5): _carica(), test_pesi_veri_misurano_tutti_gli_stadi(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_parametri_non_validi(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 91 - "test_tabelle_validazione.py"
Cohesion: 0.46
Nodes (6): _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero(), test_indice_ignora_i_valori_e_rifiuta_confronti_incoerenti(), test_tabelle_complete_su_una_cartella()

### Community 92 - "ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

## Knowledge Gaps
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `test_adapters.py` to `PluginRegistry`, `.from_file`, `skipif`, `TorchvisionDetector`, `adapters/__init__.py`, `_carica`, `bus`, `CocoAdapter`, `pathlib`, `UltralyticsDetector`, `.__init__`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `.__init__()`) actually correct?**
  _`ClassMap` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `BatchRunner` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `ResultSet` to `.compute`, `coco_eval`, `boss_bench/schema/__init__.py`, `miss_rate.py`, `records.py`, `test_metrics.py`, `jsonl.py`, `test_pipeline_commands.py`, `test_pipeline_valuta_solo_le_classi_annotate`, `metrics/__init__.py`, `.run`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.09759759759759759 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `ResultSet` to `report.py`, `test_costi.py`, `test_result_set.py`, `validation.py`, `SchemaValidationError`, `jsonl.py`, `boss_bench/schema/__init__.py`, `.records`, `metrics/__init__.py`, `.run`, `test_report.py`, `RunMetadata`, `Path`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._