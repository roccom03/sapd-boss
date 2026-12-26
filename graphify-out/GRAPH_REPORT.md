# Graph Report - sapd-boss  (2026-12-26)

## Corpus Check
- 81 files · ~45,009 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1399 nodes · 3200 edges · 85 communities (53 shown, 32 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 106 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `de8d97a8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DetectorAdapter
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- numpy
- Codice di validation
- Codice di result_set, records
- pathlib
- Detection
- result_set.py
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- test_regioni_folla.py
- RunRecord
- test_class_map.py
- .__init__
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
- json
- calibration.py
- .from_file
- SchemaValidationError
- test_detectors.py
- .get
- coco_eval
- commands.py
- finti.py
- test_pipeline_commands.py
- .from_directory
- test_riproducibilita.py
- .from_jsonl
- MetricRegistry
- _adattatore_coco
- commands.py
- load_image
- test_adapters.py
- ClassMap
- ClassMap
- test_config.py
- test_report.py
- PerturbationBuilder
- MarkdownReportBuilder
- miss_rate.py
- MapAt50BySize
- test_result_set.py
- RunMetadata
- report.py
- check_inputs
- YoloFormatAdapter
- TorchvisionDetector
- test_result_set.py
- parametrize
- _acdc
- UltralyticsDetector
- build_model
- _yolo
- test_inner_applied_before_outer
- RunExperiment
- Detection
- ReportBuilder
- LatexReportBuilder
- Any
- bootstrap.py
- RobustnessReport

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 54 edges
2. `SchemaValidationError` - 42 edges
3. `ResultSet` - 31 edges
4. `componenti()` - 30 edges
5. `MetricResult` - 24 edges
6. `Detection` - 24 edges
7. `reproduce()` - 24 edges
8. `DatasetAdapter` - 23 edges
9. `DetectorAdapter` - 22 edges
10. `Metric` - 22 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `ConfigLoader`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/loader.py

## Import Cycles
- None detected.

## Communities (85 total, 32 thin omitted)

### Community 1 - "PluginRegistry"
Cohesion: 0.21
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.26
Nodes (10): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+2 more)

### Community 4 - "numpy"
Cohesion: 0.13
Nodes (11): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_non_valida(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_from_dict_campo_mancante() (+3 more)

### Community 5 - "Codice di validation"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.11
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 7 - "pathlib"
Cohesion: 0.11
Nodes (4): DatasetAdapter, Bdd100kAdapter, boxes_from_bdd_label(), HomeObjectsAdapter

### Community 8 - "Detection"
Cohesion: 0.12
Nodes (5): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids()

### Community 9 - "result_set.py"
Cohesion: 0.13
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), Sample (+1 more)

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.14
Nodes (8): download(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce(), ReproductionPlan, _trial_dir()

### Community 12 - "test_reproduce.py"
Cohesion: 0.10
Nodes (26): componenti(), Generatore, radice(), Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto() (+18 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.22
Nodes (9): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+1 more)

### Community 15 - "test_class_map.py"
Cohesion: 0.10
Nodes (11): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory(), test_from_directory_cartella_mancante(), test_from_directory_chiavi_errate(), test_from_directory_senza_file(), test_from_directory_source_diverso_dal_file() (+3 more)

### Community 16 - ".__init__"
Cohesion: 0.14
Nodes (6): _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "detectors/base.py"
Cohesion: 0.22
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 20 - "pytest"
Cohesion: 0.07
Nodes (27): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+19 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.13
Nodes (15): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), digest(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image() (+7 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.19
Nodes (9): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), paired_drop_interval(), drop() (+1 more)

### Community 35 - "_immagine"
Cohesion: 0.18
Nodes (14): _distingue_maiuscole(), _exdark(), _exdark_con_lista(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_argomenti_non_validi(), test_exdark_classe_non_mappata_e_riquadro_fuori() (+6 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.15
Nodes (7): ConfigError, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), ConfigLoader

### Community 37 - "cli.py"
Cohesion: 0.12
Nodes (8): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, test_comando_report_dal_registro()

### Community 38 - "boss_bench/application/__init__.py"
Cohesion: 0.11
Nodes (6): Evaluator, image_rng(), Perturbation, Pipeline, DatasetRegistry, DetectorRegistry

### Community 39 - "json"
Cohesion: 0.08
Nodes (29): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), det() (+21 more)

### Community 40 - "calibration.py"
Cohesion: 0.18
Nodes (4): ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 42 - "SchemaValidationError"
Cohesion: 0.15
Nodes (8): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _check_latency(), _Prediction, test_esempio_valido_si_rilegge_identico()

### Community 43 - "test_detectors.py"
Cohesion: 0.09
Nodes (26): _carica(), ReteFinta, _risultato_yolo(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone(), test_predict_classe_non_mappata_interrompe() (+18 more)

### Community 46 - "commands.py"
Cohesion: 0.19
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 47 - "finti.py"
Cohesion: 0.17
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (22): DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, _config(), _Conta, _ContaRilevamenti, _meta() (+14 more)

### Community 49 - ".from_directory"
Cohesion: 0.12
Nodes (11): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.11
Nodes (17): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+9 more)

### Community 51 - ".from_jsonl"
Cohesion: 0.18
Nodes (3): perturbations_to_list(), checked(), test_andata_e_ritorno_jsonl_utf8()

### Community 53 - "_adattatore_coco"
Cohesion: 0.19
Nodes (13): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+5 more)

### Community 54 - "commands.py"
Cohesion: 0.13
Nodes (5): ComponentNotAvailableError, Components, ExperimentConfig, check_components(), check_datasets()

### Community 56 - "test_adapters.py"
Cohesion: 0.12
Nodes (19): _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti() (+11 more)

### Community 59 - "test_config.py"
Cohesion: 0.12
Nodes (7): config_hash(), test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_hash_stabile_e_sensibile(), test_lettura_file(), test_valori_non_validi()

### Community 60 - "test_report.py"
Cohesion: 0.22
Nodes (6): scrivi_serie(), serie(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 62 - "MarkdownReportBuilder"
Cohesion: 0.17
Nodes (3): MarkdownReportBuilder, read_metrics(), ReportGenerator

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 69 - "YoloFormatAdapter"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 71 - "test_result_set.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 72 - "parametrize"
Cohesion: 0.29
Nodes (6): test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_parametri_non_validi(), test_load_image_restituisce_rgb_uint8(), test_read_image_list_errori(), test_invalid_severity()

### Community 73 - "_acdc"
Cohesion: 0.29
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 75 - "build_model"
Cohesion: 0.25
Nodes (3): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 79 - "Detection"
Cohesion: 0.15
Nodes (3): Detection, test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_valida_e_andata_ritorno()

## Knowledge Gaps
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `DetectorAdapter`, `PluginRegistry`, `YoloFormatAdapter`, `TorchvisionDetector`, `pathlib`, `Detection`, `.from_file`, `UltralyticsDetector`, `test_detectors.py`, `test_class_map.py`, `.__init__`, `.from_directory`, `CocoAdapter`, `detectors/base.py`, `test_adapters.py`, `ClassMap`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `check_inputs`, `calibration.py`, `result_set.py`, `SchemaValidationError`, `coco_eval`, `Detection`, `test_pipeline_commands.py`, `test_metrics.py`, `miss_rate.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `numpy` be split into smaller, more focused modules?**
  _Cohesion score 0.12554112554112554 - nodes in this community are weakly interconnected._
- **Why does `DatasetAdapter` connect `pathlib` to `boss_bench/application/__init__.py`, `Detection`, `result_set.py`, `.get`, `Detection`, `.__init__`, `test_pipeline_commands.py`, `CocoAdapter`, `ClassMap`, `ClassMap`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._