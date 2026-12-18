# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- 75 files · ~39,475 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1273 nodes · 2982 edges · 74 communities (44 shown, 30 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 145 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5b2d4de9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_adapters.py
- Decorator perturbazioni
- ReportBuilder
- Modulo .annotated_classes()
- Modulo DatasetFinto
- Modulo config.py
- Modulo componenti()
- Modulo argparse
- Modulo schema/conftest.py
- Evaluator
- json
- Modulo ComponentNotAvailableError
- Modulo boss_bench/application/__init__.py
- Modulo .run()
- boss_bench/schema/__init__.py
- Modulo Path
- Modulo jsonschema
- Modulo registries.py
- Modulo functools
- Modulo detectors/base.py
- Modulo contextlib
- commands.py
- test_records.py
- Interfaccia Metric
- Modulo bootstrap.py
- Modulo test_detectors.py
- Metriche COCO TorchMetrics
- Modulo .from_file()
- Test perturbazioni
- Evaluator
- Modulo DatasetRegistry
- Modulo test_riproducibilita.py
- .__init__
- Modulo Module
- Modulo boxes_from_bbgt()
- Modulo metrics/coco.py
- test_pipeline_commands.py
- Modulo numpy
- CityscapesFormatAdapter
- Modulo check_inputs()
- _exdark
- Modulo Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6). Tutti i campi…
- jsonl.py
- Modulo .__init__()
- Registro metriche
- YoloFinto
- Modulo CocoAdapter
- Modulo torchvision_detector.py
- Modulo finti.py
- Modulo test_report.py
- report.py
- Modulo .compute()
- Modulo _carica()
- MarkdownReportBuilder
- Modulo test_inner_applied_before_outer()
- _bdd
- parametrize
- LatexReportBuilder
- _yolo
- Any
- RobustnessReport
- Generatore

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

## Communities (74 total, 30 thin omitted)

### Community 0 - "test_adapters.py"
Cohesion: 0.13
Nodes (22): _adattatore_coco(), _cityscapes(), _coco(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_cityscapes_non_legge_le_immagini_con_nebbia() (+14 more)

### Community 1 - "Decorator perturbazioni"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 3 - "Modulo .annotated_classes()"
Cohesion: 0.05
Nodes (22): UnmappedClassError, test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "Modulo DatasetFinto"
Cohesion: 0.09
Nodes (16): DatasetFinto, EvaluatorFinto, ReteFinta, _Conta, _ContaRilevamenti, _meta(), _SoloCani, test_pipeline_aggiunge_a_un_insieme_esistente() (+8 more)

### Community 5 - "Modulo config.py"
Cohesion: 0.09
Nodes (13): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), test_chiavi_mancanti_e_tipo() (+5 more)

### Community 6 - "Modulo componenti()"
Cohesion: 0.15
Nodes (23): componenti(), Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_fetch_weights_elenco_non_valido() (+15 more)

### Community 7 - "Modulo argparse"
Cohesion: 0.08
Nodes (9): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, RunRecord (+1 more)

### Community 8 - "Modulo schema/conftest.py"
Cohesion: 0.13
Nodes (12): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 9 - "Evaluator"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 10 - "json"
Cohesion: 0.11
Nodes (18): config_hash(), _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio() (+10 more)

### Community 11 - "Modulo ComponentNotAvailableError"
Cohesion: 0.12
Nodes (9): ComponentNotAvailableError, Components, Evaluator, check_components(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio() (+1 more)

### Community 12 - "Modulo boss_bench/application/__init__.py"
Cohesion: 0.12
Nodes (10): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan (+2 more)

### Community 13 - "Modulo .run()"
Cohesion: 0.08
Nodes (7): image_rng(), read_metrics(), ReportDirector, condition_label(), _check_latency(), ResultSet, test_andata_e_ritorno_jsonl_utf8()

### Community 14 - "boss_bench/schema/__init__.py"
Cohesion: 0.08
Nodes (6): DatasetAdapter, load_image(), Bdd100kAdapter, ExDarkAdapter, YoloFormatAdapter, Sample

### Community 15 - "Modulo Path"
Cohesion: 0.11
Nodes (11): SchemaValidationError, _check_keys(), Detection, _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite() (+3 more)

### Community 16 - "Modulo jsonschema"
Cohesion: 0.09
Nodes (24): test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry(), test_rete_registrata_da_fuori_ed_errori(), test_read_plan_file_mancante(), test_read_plan_yaml_rotto() (+16 more)

### Community 17 - "Modulo registries.py"
Cohesion: 0.12
Nodes (8): CityscapesAdapter, FoggyCityscapesAdapter, ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 18 - "Modulo functools"
Cohesion: 0.17
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 19 - "Modulo detectors/base.py"
Cohesion: 0.09
Nodes (6): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "Modulo contextlib"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 21 - "commands.py"
Cohesion: 0.10
Nodes (9): Command, RunExperiment, git_commit(), library_versions(), seed_everything(), ConfigLoader, Pipeline, DatasetRegistry (+1 more)

### Community 22 - "test_records.py"
Cohesion: 0.14
Nodes (9): test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_metric_result_valido_e_andata_ritorno(), test_normalize_perturbations_non_valide(), test_sample_non_valido() (+1 more)

### Community 23 - "Interfaccia Metric"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 24 - "Modulo bootstrap.py"
Cohesion: 0.18
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 25 - "Modulo test_detectors.py"
Cohesion: 0.11
Nodes (23): ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+15 more)

### Community 26 - "Metriche COCO TorchMetrics"
Cohesion: 0.17
Nodes (3): coco_eval(), _value(), MetricResult

### Community 27 - "Modulo .from_file()"
Cohesion: 0.16
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 28 - "Test perturbazioni"
Cohesion: 0.17
Nodes (11): digest(), image(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched(), test_invalid_severity() (+3 more)

### Community 29 - "Evaluator"
Cohesion: 0.15
Nodes (3): MetricFactory, PerturbationBuilder, Perturbation

### Community 31 - "Modulo test_riproducibilita.py"
Cohesion: 0.13
Nodes (12): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+4 more)

### Community 33 - "Modulo Module"
Cohesion: 0.25
Nodes (3): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata()

### Community 35 - "Modulo boxes_from_bbgt()"
Cohesion: 0.25
Nodes (4): boxes_from_bbgt(), _check_values(), _clip(), read_image_list()

### Community 36 - "Modulo metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 37 - "test_pipeline_commands.py"
Cohesion: 0.14
Nodes (10): yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi(), test_run_experiment_senza_registri_collegati() (+2 more)

### Community 38 - "Modulo numpy"
Cohesion: 0.16
Nodes (9): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code() (+1 more)

### Community 41 - "Modulo check_inputs()"
Cohesion: 0.20
Nodes (3): iou(), ExpectedCalibrationError, match_detections()

### Community 42 - "_exdark"
Cohesion: 0.23
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 43 - "Modulo Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6). Tutti i campi…"
Cohesion: 0.27
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 44 - "jsonl.py"
Cohesion: 0.14
Nodes (7): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_esempio_valido_si_rilegge_identico()

### Community 50 - "Modulo finti.py"
Cohesion: 0.18
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 51 - "Modulo test_report.py"
Cohesion: 0.39
Nodes (5): scrivi_serie(), serie(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali()

### Community 67 - "_bdd"
Cohesion: 0.36
Nodes (9): _bdd(), _bdd_etichetta(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro(), test_bdd100k_nome_e_json_non_validi() (+1 more)

### Community 68 - "parametrize"
Cohesion: 0.22
Nodes (8): _exdark_con_lista(), test_bdd100k_argomenti_non_validi(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_exdark_argomenti_non_validi(), test_exdark_filtri(), test_exdark_lista_mancante_o_incompleta(), test_read_image_list_errori()

### Community 70 - "_yolo"
Cohesion: 0.36
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

## Knowledge Gaps
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Modulo registries.py` to `.__init__`, `Modulo boxes_from_bbgt()`, `Modulo .annotated_classes()`, `Modulo DatasetFinto`, `Modulo numpy`, `CityscapesFormatAdapter`, `Modulo .__init__()`, `boss_bench/schema/__init__.py`, `Modulo CocoAdapter`, `Modulo torchvision_detector.py`, `Modulo detectors/base.py`, `commands.py`, `Modulo .from_file()`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13227513227513227 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Modulo .run()` to `test_pipeline_commands.py`, `Modulo schema/conftest.py`, `Modulo Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6). Tutti i campi…`, `jsonl.py`, `boss_bench/schema/__init__.py`, `Modulo Path`, `Modulo functools`, `Modulo test_report.py`, `report.py`, `commands.py`, `Metriche COCO TorchMetrics`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.05501165501165501 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Modulo Path` to `.__init__`, `Modulo boxes_from_bbgt()`, `Modulo Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6). Tutti i campi…`, `jsonl.py`, `Modulo .run()`, `boss_bench/schema/__init__.py`, `Modulo CocoAdapter`, `Modulo functools`, `Modulo detectors/base.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._