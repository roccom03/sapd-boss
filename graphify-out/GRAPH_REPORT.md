# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- Corpus is ~39,223 words - fits in a single context window. You may not need a graph.

## Summary
- 1259 nodes · 2951 edges · 67 communities (39 shown, 28 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 145 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Decorator perturbazioni
- Modulo matplotlib
- Modulo test_detectors.py
- Modulo gzip
- Modulo DatasetFinto
- Modulo config.py
- Modulo argparse
- Modulo math
- Modulo componenti()
- Test perturbazioni
- Modulo ComponentNotAvailableError
- Modulo .run()
- Modulo .create()
- Modulo pytest
- Evaluator
- Modulo test_adapters.py
- Modulo collections_abc
- Interfaccia Metric
- Modulo dataclasses
- Modulo .from_directory()
- Modulo functools
- Modulo os
- Modulo reproduce.py
- Modulo bootstrap.py
- Modulo contextlib
- Modulo schema/conftest.py
- Evaluator
- Modulo test_class_map.py
- Modulo .ground_truth()
- Modulo Path
- Modulo test_riproducibilita.py
- Modulo .annotated_classes()
- Modulo .from_dict()
- Modulo .__init__()
- Modulo boxes_from_bbgt()
- Modulo metrics/coco.py
- Metriche COCO TorchMetrics
- Modulo skipif
- Modulo registries.py
- Modulo check_inputs()
- Modulo _distingue_maiuscole()
- Modulo Module
- Modulo .__init__()
- Modulo boxes_from_instance_ids()
- Modulo check_weights()
- Registro metriche
- Modulo CocoAdapter
- Modulo check_image()
- Modulo boss_bench/data/__init__.py
- Modulo detectors/base.py
- Modulo Any
- Modulo Restituisce i nomi dei campi, nell'ordine in cui si scrivono nel file. Returns:…
- Modulo test_report.py
- Modulo .evaluate()
- Modulo pipeline.py
- Modulo RegistroPerturbazioni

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

## Communities (67 total, 28 thin omitted)

### Community 0 - "Decorator perturbazioni"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 1 - "Modulo matplotlib"
Cohesion: 0.05
Nodes (10): _dataset(), _fmt(), LatexReportBuilder, MarkdownReportBuilder, ReportBuilder, ReportDirector, ReportGenerator, RobustnessReport (+2 more)

### Community 2 - "Modulo test_detectors.py"
Cohesion: 0.08
Nodes (28): _carica(), ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone() (+20 more)

### Community 3 - "Modulo gzip"
Cohesion: 0.08
Nodes (23): config_hash(), _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio() (+15 more)

### Community 4 - "Modulo DatasetFinto"
Cohesion: 0.08
Nodes (21): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+13 more)

### Community 5 - "Modulo config.py"
Cohesion: 0.09
Nodes (14): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), condition_label() (+6 more)

### Community 6 - "Modulo argparse"
Cohesion: 0.08
Nodes (10): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, RunRecord (+2 more)

### Community 7 - "Modulo math"
Cohesion: 0.10
Nodes (13): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text() (+5 more)

### Community 8 - "Modulo componenti()"
Cohesion: 0.11
Nodes (25): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita() (+17 more)

### Community 9 - "Test perturbazioni"
Cohesion: 0.09
Nodes (22): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), digest(), image(), run() (+14 more)

### Community 10 - "Modulo ComponentNotAvailableError"
Cohesion: 0.09
Nodes (14): ComponentNotAvailableError, Components, check_components(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto() (+6 more)

### Community 11 - "Modulo .run()"
Cohesion: 0.09
Nodes (3): read_metrics(), ResultSet, test_run_experiment_scrive_risultati_validi()

### Community 12 - "Modulo .create()"
Cohesion: 0.09
Nodes (7): DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 13 - "Modulo pytest"
Cohesion: 0.10
Nodes (30): _adattatore_coco(), _cityscapes(), _coco(), _exdark_con_lista(), test_bdd100k_cartelle_mancanti(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_cityscapes_annotazione_mancante() (+22 more)

### Community 14 - "Evaluator"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 15 - "Modulo test_adapters.py"
Cohesion: 0.13
Nodes (24): _adattatore_yolo(), _bdd(), _bdd_etichetta(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo() (+16 more)

### Community 17 - "Interfaccia Metric"
Cohesion: 0.15
Nodes (5): iou(), Metric, match_detections(), RelativeDrop, MetricResult

### Community 18 - "Modulo dataclasses"
Cohesion: 0.13
Nodes (5): Command, git_commit(), library_versions(), seed_everything(), DatasetRegistry

### Community 19 - "Modulo .from_directory()"
Cohesion: 0.12
Nodes (12): test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze() (+4 more)

### Community 20 - "Modulo functools"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 21 - "Modulo os"
Cohesion: 0.14
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_esempio_valido_si_rilegge_identico()

### Community 22 - "Modulo reproduce.py"
Cohesion: 0.16
Nodes (9): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), reproduce(), ReproductionPlan, ReproductionResult (+1 more)

### Community 23 - "Modulo bootstrap.py"
Cohesion: 0.19
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 24 - "Modulo contextlib"
Cohesion: 0.13
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 25 - "Modulo schema/conftest.py"
Cohesion: 0.14
Nodes (12): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 26 - "Evaluator"
Cohesion: 0.11
Nodes (4): MetricFactory, PerturbationBuilder, Evaluator, Perturbation

### Community 27 - "Modulo test_class_map.py"
Cohesion: 0.12
Nodes (9): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_chiavi_errate(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito(), test_tabella_coco_copre_le_classi_delle_reti() (+1 more)

### Community 29 - "Modulo Path"
Cohesion: 0.16
Nodes (3): RunExperiment, ConfigLoader, Pipeline

### Community 30 - "Modulo test_riproducibilita.py"
Cohesion: 0.18
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 31 - "Modulo .annotated_classes()"
Cohesion: 0.14
Nodes (3): boxes_from_bdd_label(), _check_values(), UnmappedClassError

### Community 32 - "Modulo .from_dict()"
Cohesion: 0.17
Nodes (9): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_non_valido(), test_sample_non_valido() (+1 more)

### Community 34 - "Modulo boxes_from_bbgt()"
Cohesion: 0.18
Nodes (5): boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 35 - "Modulo metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 36 - "Metriche COCO TorchMetrics"
Cohesion: 0.18
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 37 - "Modulo skipif"
Cohesion: 0.14
Nodes (8): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice(), test_reproduce_output_dir_fuori_da_results()

### Community 38 - "Modulo registries.py"
Cohesion: 0.19
Nodes (4): Bdd100kAdapter, CityscapesAdapter, FoggyCityscapesAdapter, HomeObjectsAdapter

### Community 40 - "Modulo _distingue_maiuscole()"
Cohesion: 0.22
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 44 - "Modulo check_weights()"
Cohesion: 0.27
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 52 - "Modulo test_report.py"
Cohesion: 0.39
Nodes (5): scrivi_serie(), serie(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali()

## Knowledge Gaps
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `Interfaccia Metric` to `Modulo matplotlib`, `Modulo metrics/coco.py`, `Metriche COCO TorchMetrics`, `Modulo DatasetFinto`, `Modulo check_inputs()`, `Modulo math`, `Modulo .run()`, `Evaluator`, `Modulo .evaluate()`, `Modulo pipeline.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.05501165501165501 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Modulo .run()` to `Modulo matplotlib`, `Modulo math`, `Interfaccia Metric`, `Modulo dataclasses`, `Modulo functools`, `Modulo .evaluate()`, `Modulo pipeline.py`, `Modulo os`, `Modulo test_report.py`, `Modulo schema/conftest.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modulo matplotlib` be split into smaller, more focused modules?**
  _Cohesion score 0.05254237288135593 - nodes in this community are weakly interconnected._
- **Why does `ClassMap` connect `Modulo .__init__()` to `Modulo test_detectors.py`, `Test perturbazioni`, `Modulo .create()`, `Modulo test_adapters.py`, `Modulo collections_abc`, `Modulo dataclasses`, `Modulo .from_directory()`, `Modulo test_class_map.py`, `Modulo .ground_truth()`, `Modulo .annotated_classes()`, `Modulo boxes_from_bbgt()`, `Modulo registries.py`, `Modulo Module`, `Modulo .__init__()`, `Modulo boxes_from_instance_ids()`, `Modulo CocoAdapter`, `Modulo boss_bench/data/__init__.py`, `Modulo detectors/base.py`, `Modulo Any`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._