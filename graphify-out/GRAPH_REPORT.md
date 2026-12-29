# Graph Report - sapd-boss  (2026-12-29)

## Corpus Check
- 83 files · ~49,426 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1510 nodes · 3458 edges · 82 communities (57 shown, 25 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 135 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e69f1c95`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_costi.py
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
- pipeline.py
- _adattatore_coco
- check_inputs
- yaml_esperimento
- validation.py
- test_detectors.py
- test_records.py
- coco_eval
- boss_bench/schema/__init__.py
- miss_rate.py
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- test_map50_and_map50_95_are_different
- MetricRegistry
- json
- finti.py
- .run
- test_adapters.py
- .__init__
- YoloFormatAdapter
- test_records.py
- test_report.py
- RunRecord
- Path
- _acdc
- MapAt50BySize
- test_result_set.py
- ModelloTorchvisionFinto
- report.py
- test_download_interrotto_non_lascia_il_file_finale
- .from_file
- test_result_set.py
- .records
- bus
- parametrize
- _yolo
- SchemaValidationError
- ReportBuilder
- LatexReportBuilder
- Any
- RobustnessReport
- MarkdownReportBuilder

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
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `finto()` --calls--> `ReproductionResult`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/reproduce.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `test_comando_report_solo_esecuzioni_del_piano()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py

## Import Cycles
- None detected.

## Communities (82 total, 25 thin omitted)

### Community 0 - "test_costi.py"
Cohesion: 0.08
Nodes (16): Command, peak_memory_mb(), _peak_working_set_windows(), ComandoIsolato, _config(), test_batch_runner_errore_nel_processo_isolato(), test_batch_runner_esegue_i_comandi_isolati_in_un_processo_nuovo(), test_config_measure_cost_e_threads() (+8 more)

### Community 1 - "PluginRegistry"
Cohesion: 0.17
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.13
Nodes (15): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+7 more)

### Community 4 - "test_adapters.py"
Cohesion: 0.13
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 5 - "skipif"
Cohesion: 0.11
Nodes (13): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+5 more)

### Community 6 - "ResultSet"
Cohesion: 0.11
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 7 - "adapters/__init__.py"
Cohesion: 0.08
Nodes (8): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), boxes_from_bbgt(), _clip(), ExDarkAdapter, HomeObjectsAdapter

### Community 8 - "Detection"
Cohesion: 0.12
Nodes (5): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids()

### Community 9 - "commands.py"
Cohesion: 0.11
Nodes (6): config_hash(), git_commit(), library_versions(), processor_name(), seed_everything(), test_nome_del_processore()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.10
Nodes (16): BatchRunner, Components, RunExperiment, RunLog, ConfigLoader, Pipeline, check_components(), check_datasets() (+8 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.09
Nodes (24): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_cli_passa_le_opzioni_a_reproduce(), finto() (+16 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.22
Nodes (9): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+1 more)

### Community 14 - "jsonl.py"
Cohesion: 0.16
Nodes (8): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _check_latency(), _Prediction, test_esempio_valido_si_rilegge_identico()

### Community 15 - "test_class_map.py"
Cohesion: 0.12
Nodes (8): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory_chiavi_errate(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito(), test_tabella_coco_copre_le_classi_delle_reti(), test_tabelle_non_valide()

### Community 16 - "finti.py"
Cohesion: 0.15
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, ReteFintaMisurata

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "pathlib"
Cohesion: 0.09
Nodes (6): check_weights(), DetectorAdapter, sha256_of(), WeightsError, TorchvisionDetector, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.14
Nodes (15): test_predict_timed_errore_della_rete_si_propaga(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto() (+7 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.08
Nodes (23): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_group_boxes_from_instance_ids(), digest(), image(), run(), test_backlight_brightest_near_top(), test_change_grows_with_severity() (+15 more)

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
Cohesion: 0.14
Nodes (9): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_hash_stabile_e_sensibile() (+1 more)

### Community 37 - "cli.py"
Cohesion: 0.16
Nodes (3): build_parser(), _inside(), plan_log()

### Community 38 - "pipeline.py"
Cohesion: 0.08
Nodes (6): ComponentNotAvailableError, MetricFactory, PerturbationBuilder, Evaluator, image_rng(), Perturbation

### Community 39 - "_adattatore_coco"
Cohesion: 0.19
Nodes (13): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+5 more)

### Community 41 - "yaml_esperimento"
Cohesion: 0.11
Nodes (12): main(), report_generator(), run_experiments(), test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader() (+4 more)

### Community 42 - "validation.py"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.08
Nodes (27): _carica(), ReteFinta, ReteFintaMisurata, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi() (+19 more)

### Community 44 - "test_records.py"
Cohesion: 0.12
Nodes (4): DatasetRegistry, DetectorRegistry, UnknownComponentError, UnmappedClassError

### Community 46 - "boss_bench/schema/__init__.py"
Cohesion: 0.21
Nodes (5): iou(), _greedy_match(), match_detections(), matched_ground_truth(), Detection

### Community 47 - "miss_rate.py"
Cohesion: 0.21
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.07
Nodes (22): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+14 more)

### Community 49 - "test_registries.py"
Cohesion: 0.10
Nodes (13): componenti(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio() (+5 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.17
Nodes (11): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+3 more)

### Community 51 - "test_map50_and_map50_95_are_different"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 53 - "json"
Cohesion: 0.07
Nodes (35): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), det() (+27 more)

### Community 55 - ".run"
Cohesion: 0.08
Nodes (3): latency_summary(), check_image(), test_riassunto_delle_latenze()

### Community 56 - "test_adapters.py"
Cohesion: 0.13
Nodes (17): _cityscapes(), _exdark_con_lista(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso() (+9 more)

### Community 57 - ".__init__"
Cohesion: 0.14
Nodes (4): _check_values(), _check_values(), read_image_list(), test_from_directory()

### Community 59 - "test_records.py"
Cohesion: 0.27
Nodes (6): test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_non_valido(), test_sample_non_valido()

### Community 60 - "test_report.py"
Cohesion: 0.12
Nodes (12): logged_records(), plan_records(), scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_comando_report_solo_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti() (+4 more)

### Community 63 - "_acdc"
Cohesion: 0.29
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - "ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 70 - ".from_file"
Cohesion: 0.22
Nodes (4): build_model(), coco_categories(), test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 71 - "test_result_set.py"
Cohesion: 0.14
Nodes (12): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 73 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 74 - "parametrize"
Cohesion: 0.40
Nodes (4): test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_parametri_non_validi(), test_read_image_list_errori()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 79 - "SchemaValidationError"
Cohesion: 0.13
Nodes (9): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text(), test_detection_valida_e_andata_ritorno() (+1 more)

## Knowledge Gaps
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `test_adapters.py` to `PluginRegistry`, `skipif`, `.from_file`, `adapters/__init__.py`, `Detection`, `bus`, `test_detectors.py`, `test_class_map.py`, `CocoAdapter`, `pathlib`, `.__init__`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `.__init__()`) actually correct?**
  _`ClassMap` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_costi.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08067226890756303 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `finti.py` to `test_costi.py`, `ResultSet`, `adapters/__init__.py`, `.records`, `validation.py`, `boss_bench/schema/__init__.py`, `jsonl.py`, `SchemaValidationError`, `CocoAdapter`, `test_map50_and_map50_95_are_different`, `.__init__`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `ResultSet` to `check_inputs`, `coco_eval`, `boss_bench/schema/__init__.py`, `miss_rate.py`, `SchemaValidationError`, `test_metrics.py`, `jsonl.py`, `test_pipeline_commands.py`, `.run`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Should `test_prepara_consegna.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1339031339031339 - nodes in this community are weakly interconnected._