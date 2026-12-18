# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- Corpus is ~38,656 words - fits in a single context window. You may not need a graph.

## Summary
- 1247 nodes · 2923 edges · 71 communities (47 shown, 24 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 142 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Decorator perturbazioni
- Modulo collections_abc
- Modulo matplotlib
- Modulo argparse
- Modulo gzip
- Modulo .run()
- Modulo math
- Modulo DatasetFinto
- Modulo componenti()
- Modulo functools
- Evaluator
- Modulo .from_dict()
- Modulo test_adapters.py
- Evaluator
- Modulo pytest
- Modulo commands.py
- Modulo config.py
- Modulo dataclasses
- Modulo .from_directory()
- Modulo platform
- Modulo bootstrap.py
- Interfaccia Metric
- Modulo test_class_map.py
- Modulo test_detectors.py
- Metriche COCO TorchMetrics
- Test perturbazioni
- Modulo .from_file()
- Modulo .__init__()
- Modulo check_image()
- Modulo test_riproducibilita.py
- Modulo Module
- Modulo subprocess
- Modulo numpy
- Modulo .hash()
- Modulo pipeline.py
- Modulo .create()
- Modulo metrics/coco.py
- Modulo test_bootstrap.py
- Modulo os
- Modulo .annotated_classes()
- Modulo finti.py
- Modulo _distingue_maiuscole()
- Modulo iou()
- Modulo .__init__()
- Modulo MetricFactory
- Modulo boxes_from_instance_ids()
- Modulo .__init__()
- Modulo check_weights()
- Registro metriche
- Modulo _bdd()
- Modulo _check_values()
- Modulo Any
- Modulo check_inputs()
- Modulo ModelloTorchvisionFinto
- Modulo test_report.py
- Modulo _adattatore_yolo()
- Modulo schema/conftest.py
- Modulo bus()
- Modulo _carica()
- Modulo Sostituto di ultralytics.YOLO che registra gli argomenti di predict.
- Modulo test_inner_applied_before_outer()

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 62 edges
2. `SchemaValidationError` - 52 edges
3. `ResultSet` - 34 edges
4. `componenti()` - 30 edges
5. `MetricResult` - 28 edges
6. `Components` - 26 edges
7. `reproduce()` - 24 edges
8. `DatasetAdapter` - 24 edges
9. `DetectorAdapter` - 24 edges
10. `Detection` - 24 edges

## Surprising Connections (you probably didn't know these)
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_cli_collega_il_generatore_del_livello_di_uscita()` --calls--> `report_generator()`  [EXTRACTED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/cli.py
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (71 total, 24 thin omitted)

### Community 0 - "Decorator perturbazioni"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 1 - "Modulo collections_abc"
Cohesion: 0.07
Nodes (11): DatasetAdapter, load_image(), Bdd100kAdapter, CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, boxes_from_bbgt(), ExDarkAdapter (+3 more)

### Community 2 - "Modulo matplotlib"
Cohesion: 0.05
Nodes (10): _dataset(), _fmt(), LatexReportBuilder, MarkdownReportBuilder, ReportBuilder, ReportDirector, ReportGenerator, RobustnessReport (+2 more)

### Community 3 - "Modulo argparse"
Cohesion: 0.08
Nodes (10): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, RunRecord (+2 more)

### Community 4 - "Modulo gzip"
Cohesion: 0.08
Nodes (22): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), test_run_log_e_batch_runner() (+14 more)

### Community 5 - "Modulo .run()"
Cohesion: 0.10
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), RunMetadata (+1 more)

### Community 6 - "Modulo math"
Cohesion: 0.09
Nodes (6): condition_label(), perturbations_to_list(), _check_latency(), _Metric, _Prediction, ResultSet

### Community 7 - "Modulo DatasetFinto"
Cohesion: 0.09
Nodes (20): DatasetFinto, EvaluatorFinto, ReteFinta, _config(), _Conta, _ContaRilevamenti, _meta(), _SoloCani (+12 more)

### Community 8 - "Modulo componenti()"
Cohesion: 0.12
Nodes (23): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita() (+15 more)

### Community 9 - "Modulo functools"
Cohesion: 0.10
Nodes (13): checked(), _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate() (+5 more)

### Community 10 - "Evaluator"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 11 - "Modulo .from_dict()"
Cohesion: 0.08
Nodes (20): metadati(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_metric_result_valido_e_andata_ritorno(), test_normalize_perturbations_non_valide() (+12 more)

### Community 12 - "Modulo test_adapters.py"
Cohesion: 0.11
Nodes (26): _adattatore_coco(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _coco() (+18 more)

### Community 13 - "Evaluator"
Cohesion: 0.10
Nodes (10): ComponentNotAvailableError, Components, Evaluator, Perturbation, check_components(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_exdark_diviso_per_tipo_di_illuminazione() (+2 more)

### Community 14 - "Modulo pytest"
Cohesion: 0.12
Nodes (20): test_ambiente(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry(), test_rete_registrata_da_fuori_ed_errori(), test_read_plan_file_mancante() (+12 more)

### Community 15 - "Modulo commands.py"
Cohesion: 0.11
Nodes (5): Command, RunExperiment, ExperimentConfig, Pipeline, DatasetRegistry

### Community 16 - "Modulo config.py"
Cohesion: 0.17
Nodes (7): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader

### Community 17 - "Modulo dataclasses"
Cohesion: 0.15
Nodes (9): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), reproduce(), ReproductionPlan, ReproductionResult (+1 more)

### Community 18 - "Modulo .from_directory()"
Cohesion: 0.12
Nodes (12): test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze() (+4 more)

### Community 19 - "Modulo platform"
Cohesion: 0.13
Nodes (5): config_hash(), git_commit(), library_versions(), seed_everything(), DetectorRegistry

### Community 20 - "Modulo bootstrap.py"
Cohesion: 0.20
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 21 - "Interfaccia Metric"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 22 - "Modulo test_class_map.py"
Cohesion: 0.12
Nodes (9): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_chiavi_errate(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito(), test_tabella_coco_copre_le_classi_delle_reti() (+1 more)

### Community 23 - "Modulo test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 24 - "Metriche COCO TorchMetrics"
Cohesion: 0.15
Nodes (3): coco_eval(), _value(), MetricResult

### Community 25 - "Test perturbazioni"
Cohesion: 0.17
Nodes (11): digest(), image(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched(), test_invalid_severity() (+3 more)

### Community 26 - "Modulo .from_file()"
Cohesion: 0.21
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 27 - "Modulo .__init__()"
Cohesion: 0.14
Nodes (3): boxes_from_bdd_label(), _check_values(), CocoAdapter

### Community 29 - "Modulo test_riproducibilita.py"
Cohesion: 0.18
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 30 - "Modulo Module"
Cohesion: 0.15
Nodes (4): build_model(), coco_categories(), test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 31 - "Modulo subprocess"
Cohesion: 0.13
Nodes (8): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice(), test_reproduce_output_dir_fuori_da_results()

### Community 32 - "Modulo numpy"
Cohesion: 0.16
Nodes (12): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto() (+4 more)

### Community 33 - "Modulo .hash()"
Cohesion: 0.15
Nodes (6): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_hash_stabile_e_sensibile(), test_lettura_file(), test_valori_non_validi()

### Community 36 - "Modulo metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 37 - "Modulo test_bootstrap.py"
Cohesion: 0.19
Nodes (6): immagini(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_non_definita_senza_oggetti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 38 - "Modulo os"
Cohesion: 0.27
Nodes (5): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records()

### Community 40 - "Modulo finti.py"
Cohesion: 0.18
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 41 - "Modulo _distingue_maiuscole()"
Cohesion: 0.24
Nodes (10): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+2 more)

### Community 42 - "Modulo iou()"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 47 - "Modulo check_weights()"
Cohesion: 0.27
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 49 - "Modulo _bdd()"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 50 - "Modulo _check_values()"
Cohesion: 0.31
Nodes (3): _check_values(), _clip(), read_image_list()

### Community 53 - "Modulo ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 54 - "Modulo test_report.py"
Cohesion: 0.39
Nodes (5): scrivi_serie(), serie(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali()

### Community 55 - "Modulo _adattatore_yolo()"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 57 - "Modulo bus()"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 58 - "Modulo _carica()"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `Metriche COCO TorchMetrics` to `Modulo pipeline.py`, `Modulo metrics/coco.py`, `Modulo .run()`, `Modulo math`, `Modulo iou()`, `Evaluator`, `Modulo .from_dict()`, `Modulo check_inputs()`, `Interfaccia Metric`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.05501165501165501 - nodes in this community are weakly interconnected._
- **Why does `ClassMap` connect `Modulo collections_abc` to `Modulo pipeline.py`, `Modulo _carica()`, `Modulo .annotated_classes()`, `Modulo DatasetFinto`, `Modulo .__init__()`, `Modulo test_adapters.py`, `Modulo boxes_from_instance_ids()`, `Modulo .__init__()`, `Modulo commands.py`, `Modulo _check_values()`, `Modulo .from_directory()`, `Modulo Any`, `Modulo test_class_map.py`, `Modulo bus()`, `Modulo .from_file()`, `Modulo .__init__()`, `Modulo check_image()`, `Modulo Module`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modulo collections_abc` be split into smaller, more focused modules?**
  _Cohesion score 0.07291666666666667 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Modulo math` to `Modulo pipeline.py`, `Modulo matplotlib`, `Modulo .run()`, `Modulo functools`, `Modulo .from_dict()`, `Modulo commands.py`, `Modulo test_report.py`, `Metriche COCO TorchMetrics`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._