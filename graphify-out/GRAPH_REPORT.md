# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- Corpus is ~39,109 words - fits in a single context window. You may not need a graph.

## Summary
- 1257 nodes · 2944 edges · 67 communities (44 shown, 23 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 145 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Modulo test_adapters.py
- Decorator perturbazioni
- Modulo matplotlib
- Modulo .annotated_classes()
- Modulo DatasetFinto
- Modulo config.py
- Modulo componenti()
- Modulo argparse
- Modulo schema/conftest.py
- Evaluator
- Modulo gzip
- Modulo ComponentNotAvailableError
- Modulo boss_bench/application/__init__.py
- Modulo .run()
- Modulo collections_abc
- Modulo Path
- Modulo jsonschema
- Modulo registries.py
- Modulo functools
- Modulo detectors/base.py
- Modulo contextlib
- Modulo dataclasses
- Modulo math
- Interfaccia Metric
- Modulo bootstrap.py
- Modulo test_detectors.py
- Metriche COCO TorchMetrics
- Modulo .from_file()
- Test perturbazioni
- Evaluator
- Modulo DatasetRegistry
- Modulo test_riproducibilita.py
- Modulo Bdd100kAdapter
- Modulo Module
- Modulo Path
- Modulo boxes_from_bbgt()
- Modulo metrics/coco.py
- Modulo subprocess
- Modulo numpy
- Modulo .ground_truth()
- Modulo check_image()
- Modulo check_inputs()
- Modulo HomeObjectsAdapter
- Modulo Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6). Tutti i campi…
- Modulo Path
- Modulo .__init__()
- Registro metriche
- Modulo Sostituto di ultralytics.YOLO che registra gli argomenti di predict.
- Modulo CocoAdapter
- Modulo torchvision_detector.py
- Modulo finti.py
- Modulo test_report.py
- Modulo pipeline.py
- Modulo _carica()
- Modulo test_inner_applied_before_outer()

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 62 edges
2. `SchemaValidationError` - 52 edges
3. `ResultSet` - 35 edges
4. `MetricResult` - 30 edges
5. `componenti()` - 30 edges
6. `Components` - 26 edges
7. `reproduce()` - 24 edges
8. `DatasetAdapter` - 24 edges
9. `DetectorAdapter` - 24 edges
10. `Detection` - 24 edges

## Surprising Connections (you probably didn't know these)
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_cli_collega_il_generatore_del_livello_di_uscita()` --calls--> `report_generator()`  [EXTRACTED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/cli.py
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `test_comando_report_dal_registro()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (67 total, 23 thin omitted)

### Community 0 - "Modulo test_adapters.py"
Cohesion: 0.06
Nodes (64): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco() (+56 more)

### Community 1 - "Decorator perturbazioni"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 2 - "Modulo matplotlib"
Cohesion: 0.06
Nodes (9): _dataset(), _fmt(), LatexReportBuilder, MarkdownReportBuilder, ReportBuilder, ReportGenerator, RobustnessReport, _slug() (+1 more)

### Community 3 - "Modulo .annotated_classes()"
Cohesion: 0.05
Nodes (22): UnmappedClassError, test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "Modulo DatasetFinto"
Cohesion: 0.08
Nodes (22): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+14 more)

### Community 5 - "Modulo config.py"
Cohesion: 0.10
Nodes (13): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_chiavi_mancanti_e_tipo() (+5 more)

### Community 6 - "Modulo componenti()"
Cohesion: 0.12
Nodes (24): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita() (+16 more)

### Community 7 - "Modulo argparse"
Cohesion: 0.09
Nodes (9): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, RunRecord (+1 more)

### Community 8 - "Modulo schema/conftest.py"
Cohesion: 0.09
Nodes (20): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+12 more)

### Community 9 - "Evaluator"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 10 - "Modulo gzip"
Cohesion: 0.12
Nodes (13): config_hash(), dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _repo(), _script() (+5 more)

### Community 11 - "Modulo ComponentNotAvailableError"
Cohesion: 0.10
Nodes (12): ComponentNotAvailableError, Components, check_components(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione() (+4 more)

### Community 12 - "Modulo boss_bench/application/__init__.py"
Cohesion: 0.13
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 13 - "Modulo .run()"
Cohesion: 0.09
Nodes (3): read_metrics(), ReportDirector, ResultSet

### Community 14 - "Modulo collections_abc"
Cohesion: 0.16
Nodes (3): DatasetAdapter, Sample, samples()

### Community 15 - "Modulo Path"
Cohesion: 0.14
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text() (+1 more)

### Community 16 - "Modulo jsonschema"
Cohesion: 0.14
Nodes (17): test_rete_registrata_da_fuori_ed_errori(), test_read_plan_file_mancante(), test_read_plan_yaml_rotto(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante() (+9 more)

### Community 17 - "Modulo registries.py"
Cohesion: 0.13
Nodes (5): CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, ClassMap, __init__()

### Community 18 - "Modulo functools"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 19 - "Modulo detectors/base.py"
Cohesion: 0.14
Nodes (5): check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "Modulo contextlib"
Cohesion: 0.13
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 21 - "Modulo dataclasses"
Cohesion: 0.12
Nodes (4): Command, git_commit(), library_versions(), seed_everything()

### Community 22 - "Modulo math"
Cohesion: 0.16
Nodes (4): Detection, _check_latency(), _Metric, _Prediction

### Community 23 - "Interfaccia Metric"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 24 - "Modulo bootstrap.py"
Cohesion: 0.18
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 25 - "Modulo test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 26 - "Metriche COCO TorchMetrics"
Cohesion: 0.15
Nodes (3): coco_eval(), _value(), MetricResult

### Community 27 - "Modulo .from_file()"
Cohesion: 0.19
Nodes (6): DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 28 - "Test perturbazioni"
Cohesion: 0.17
Nodes (11): digest(), image(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched(), test_invalid_severity() (+3 more)

### Community 29 - "Evaluator"
Cohesion: 0.12
Nodes (4): MetricFactory, PerturbationBuilder, Evaluator, Perturbation

### Community 31 - "Modulo test_riproducibilita.py"
Cohesion: 0.18
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 32 - "Modulo Bdd100kAdapter"
Cohesion: 0.14
Nodes (4): Bdd100kAdapter, boxes_from_bdd_label(), _check_values(), boxes_from_instance_ids()

### Community 33 - "Modulo Module"
Cohesion: 0.15
Nodes (8): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 35 - "Modulo boxes_from_bbgt()"
Cohesion: 0.18
Nodes (5): boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 36 - "Modulo metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 37 - "Modulo subprocess"
Cohesion: 0.14
Nodes (7): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice()

### Community 38 - "Modulo numpy"
Cohesion: 0.16
Nodes (9): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code() (+1 more)

### Community 41 - "Modulo check_inputs()"
Cohesion: 0.18
Nodes (4): check_inputs(), iou(), ExpectedCalibrationError, match_detections()

### Community 43 - "Modulo Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6). Tutti i campi…"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 44 - "Modulo Path"
Cohesion: 0.20
Nodes (3): checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 47 - "Modulo Sostituto di ultralytics.YOLO che registra gli argomenti di predict."
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 50 - "Modulo finti.py"
Cohesion: 0.25
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 51 - "Modulo test_report.py"
Cohesion: 0.36
Nodes (6): scrivi_serie(), serie(), test_comando_report_dal_registro(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali()

### Community 54 - "Modulo _carica()"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Modulo registries.py` to `Modulo Bdd100kAdapter`, `Modulo test_adapters.py`, `Modulo boxes_from_bbgt()`, `Modulo .annotated_classes()`, `Modulo numpy`, `Modulo HomeObjectsAdapter`, `Modulo .__init__()`, `Modulo collections_abc`, `Modulo CocoAdapter`, `Modulo torchvision_detector.py`, `Modulo detectors/base.py`, `Modulo dataclasses`, `Modulo _carica()`, `Modulo Path`, `Modulo .from_file()`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modulo test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05765765765765766 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Metriche COCO TorchMetrics` to `Modulo matplotlib`, `Modulo metrics/coco.py`, `Evaluator`, `Modulo check_inputs()`, `Modulo .run()`, `Modulo Path`, `Modulo functools`, `Modulo pipeline.py`, `Modulo .compute()`, `Modulo math`, `Interfaccia Metric`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.05501165501165501 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Modulo .run()` to `Modulo matplotlib`, `Modulo schema/conftest.py`, `Modulo Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6). Tutti i campi…`, `Modulo Path`, `Modulo Path`, `Modulo functools`, `Modulo test_report.py`, `Modulo pipeline.py`, `Modulo dataclasses`, `Modulo math`, `Metriche COCO TorchMetrics`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._