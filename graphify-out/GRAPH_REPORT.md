# Graph Report - sapd-boss  (2026-12-18)

## Corpus Check
- 75 files · ~39,589 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1278 nodes · 2974 edges · 84 communities (50 shown, 34 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 140 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6d6d3257`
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
- ResultSet
- pathlib
- SchemaValidationError
- Modulo jsonschema
- Modulo registries.py
- Modulo functools
- detectors/__init__.py
- Modulo contextlib
- commands.py
- test_records.py
- Interfaccia Metric
- Modulo bootstrap.py
- Modulo test_detectors.py
- Metriche COCO TorchMetrics
- Modulo .from_file()
- Test perturbazioni
- pipeline.py
- PluginRegistry
- Modulo test_riproducibilita.py
- .__init__
- ModelloTorchvisionFinto
- Modulo boxes_from_bbgt()
- Modulo metrics/coco.py
- test_pipeline_commands.py
- bus
- .ground_truth
- DetectorAdapter
- boss_bench/schema/__init__.py
- _exdark
- RunMetadata
- .from_jsonl
- Modulo .__init__()
- Registro metriche
- _yolo_finto
- CocoAdapter
- torchvision_detector.py
- Modulo finti.py
- test_prepara_consegna.py
- report.py
- Modulo .compute()
- RunRecord
- MarkdownReportBuilder
- Modulo test_inner_applied_before_outer()
- _bdd
- _adattatore_coco
- LatexReportBuilder
- test_pipeline_valuta_solo_le_classi_annotate
- Any
- RobustnessReport
- UltralyticsDetector
- test_registries.py
- registries.py
- environment.py
- YoloFormatAdapter
- check_image
- MetricFactory
- DatasetRegistry
- ExpectedCalibrationError
- git_commit
- radice

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 62 edges
2. `SchemaValidationError` - 52 edges
3. `ResultSet` - 33 edges
4. `componenti()` - 30 edges
5. `MetricResult` - 28 edges
6. `Components` - 26 edges
7. `DatasetAdapter` - 24 edges
8. `Detection` - 24 edges
9. `DetectorAdapter` - 24 edges
10. `reproduce()` - 24 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --uses--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py
- `_config()` --uses--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `_perturbata()` --calls--> `image_rng()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/pipeline.py

## Import Cycles
- None detected.

## Communities (84 total, 34 thin omitted)

### Community 0 - "test_adapters.py"
Cohesion: 0.11
Nodes (23): _adattatore_yolo(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), test_bdd100k_cartelle_mancanti() (+15 more)

### Community 1 - "Decorator perturbazioni"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 3 - "Modulo .annotated_classes()"
Cohesion: 0.06
Nodes (22): UnmappedClassError, test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 4 - "Modulo DatasetFinto"
Cohesion: 0.13
Nodes (12): DatasetFinto, ReteFinta, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale(), __init__() (+4 more)

### Community 5 - "Modulo config.py"
Cohesion: 0.10
Nodes (11): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti() (+3 more)

### Community 6 - "Modulo componenti()"
Cohesion: 0.12
Nodes (22): Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_fetch_weights_elenco_non_valido() (+14 more)

### Community 7 - "Modulo argparse"
Cohesion: 0.11
Nodes (8): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, test_comando_report_dal_registro()

### Community 8 - "Modulo schema/conftest.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 9 - "Evaluator"
Cohesion: 0.09
Nodes (14): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+6 more)

### Community 10 - "json"
Cohesion: 0.11
Nodes (14): config_hash(), dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _repo(), _script() (+6 more)

### Community 11 - "Modulo ComponentNotAvailableError"
Cohesion: 0.11
Nodes (9): ComponentNotAvailableError, Components, library_versions(), check_components(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio() (+1 more)

### Community 12 - "Modulo boss_bench/application/__init__.py"
Cohesion: 0.19
Nodes (7): check_datasets(), download(), _inside(), read_plan(), reproduce(), ReproductionPlan, _trial_dir()

### Community 13 - "ResultSet"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 14 - "pathlib"
Cohesion: 0.17
Nodes (3): DatasetAdapter, load_image(), Sample

### Community 15 - "SchemaValidationError"
Cohesion: 0.18
Nodes (3): SchemaValidationError, _require_finite(), _require_text()

### Community 16 - "Modulo jsonschema"
Cohesion: 0.14
Nodes (16): test_read_plan_file_mancante(), test_read_plan_yaml_rotto(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo() (+8 more)

### Community 17 - "Modulo registries.py"
Cohesion: 0.13
Nodes (4): CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, ClassMap

### Community 18 - "Modulo functools"
Cohesion: 0.14
Nodes (11): checked(), _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate() (+3 more)

### Community 19 - "detectors/__init__.py"
Cohesion: 0.21
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 20 - "Modulo contextlib"
Cohesion: 0.08
Nodes (12): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore(), scrivi_serie() (+4 more)

### Community 21 - "commands.py"
Cohesion: 0.12
Nodes (8): Command, RunExperiment, ExperimentConfig, read_experiments(), ConfigLoader, Pipeline, DetectorRegistry, fetch_weights()

### Community 22 - "test_records.py"
Cohesion: 0.10
Nodes (14): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+6 more)

### Community 23 - "Interfaccia Metric"
Cohesion: 0.19
Nodes (3): Metric, MapAt50_95, RelativeDrop

### Community 24 - "Modulo bootstrap.py"
Cohesion: 0.18
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+1 more)

### Community 25 - "Modulo test_detectors.py"
Cohesion: 0.13
Nodes (15): _carica(), ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone(), test_predict_classe_non_mappata_interrompe() (+7 more)

### Community 26 - "Metriche COCO TorchMetrics"
Cohesion: 0.22
Nodes (3): coco_eval(), MapAt50, _value()

### Community 27 - "Modulo .from_file()"
Cohesion: 0.26
Nodes (4): _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 28 - "Test perturbazioni"
Cohesion: 0.12
Nodes (17): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), digest(), image(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity() (+9 more)

### Community 29 - "pipeline.py"
Cohesion: 0.12
Nodes (4): PerturbationBuilder, Evaluator, image_rng(), Perturbation

### Community 31 - "Modulo test_riproducibilita.py"
Cohesion: 0.13
Nodes (12): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+4 more)

### Community 32 - ".__init__"
Cohesion: 0.17
Nodes (3): Bdd100kAdapter, boxes_from_bdd_label(), _check_values()

### Community 33 - "ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 35 - "Modulo boxes_from_bbgt()"
Cohesion: 0.18
Nodes (5): boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 36 - "Modulo metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 37 - "test_pipeline_commands.py"
Cohesion: 0.21
Nodes (10): componenti(), yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_senza_registri_collegati() (+2 more)

### Community 38 - "bus"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 41 - "boss_bench/schema/__init__.py"
Cohesion: 0.12
Nodes (8): iou(), match_detections(), condition_label(), Detection, _is_int(), normalize_perturbations(), _check_latency(), _Prediction

### Community 42 - "_exdark"
Cohesion: 0.18
Nodes (14): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+6 more)

### Community 43 - "RunMetadata"
Cohesion: 0.13
Nodes (5): read_metrics(), _check_keys(), _is_number(), RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6()

### Community 44 - ".from_jsonl"
Cohesion: 0.15
Nodes (4): perturbations_to_list(), test_run_experiment_scrive_risultati_validi(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 47 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 49 - "torchvision_detector.py"
Cohesion: 0.15
Nodes (4): build_model(), coco_categories(), test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 50 - "Modulo finti.py"
Cohesion: 0.18
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 51 - "test_prepara_consegna.py"
Cohesion: 0.26
Nodes (9): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+1 more)

### Community 52 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 54 - "RunRecord"
Cohesion: 0.14
Nodes (3): RunRecord, ReportGenerator, ReproductionResult

### Community 67 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 68 - "_adattatore_coco"
Cohesion: 0.14
Nodes (17): _adattatore_coco(), _coco(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante() (+9 more)

### Community 70 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

### Community 74 - "test_registries.py"
Cohesion: 0.22
Nodes (6): test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_pesi_con_hash_sbagliato(), test_plugin_registry(), test_rete_registrata_da_fuori_ed_errori()

## Knowledge Gaps
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Modulo registries.py` to `.__init__`, `test_adapters.py`, `Modulo boxes_from_bbgt()`, `Modulo .annotated_classes()`, `bus`, `DetectorAdapter`, `boss_bench/schema/__init__.py`, `UltralyticsDetector`, `registries.py`, `YoloFormatAdapter`, `pathlib`, `Modulo .__init__()`, `CocoAdapter`, `torchvision_detector.py`, `detectors/__init__.py`, `commands.py`, `Modulo test_detectors.py`, `Modulo .from_file()`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_adapters.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11494252873563218 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `ResultSet` to `Modulo schema/conftest.py`, `boss_bench/schema/__init__.py`, `RunMetadata`, `.from_jsonl`, `SchemaValidationError`, `Modulo functools`, `report.py`, `commands.py`, `Modulo contextlib`, `pipeline.py`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Decorator perturbazioni` be split into smaller, more focused modules?**
  _Cohesion score 0.05501165501165501 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `.__init__`, `Modulo boxes_from_bbgt()`, `boss_bench/schema/__init__.py`, `json`, `RunMetadata`, `.from_jsonl`, `ResultSet`, `pathlib`, `YoloFormatAdapter`, `CocoAdapter`, `check_image`, `Modulo functools`, `pipeline.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._