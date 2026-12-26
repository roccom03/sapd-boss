# Graph Report - sapd-boss  (2026-12-26)

## Corpus Check
- 80 files · ~43,761 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1373 nodes · 3124 edges · 72 communities (48 shown, 24 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 105 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3d662251`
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
- Sample
- result_set.py
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- pytest
- run_experiments
- .from_directory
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
- ClassMap
- coco_eval
- commands.py
- finti.py
- test_pipeline_commands.py
- yaml_esperimento
- test_riproducibilita.py
- test_result_set.py
- MetricRegistry
- report.py
- Components
- registries.py
- test_adapters.py
- ReportBuilder
- ClassMap
- test_run_log_e_batch_runner
- PerturbationBuilder
- MarkdownReportBuilder
- miss_rate.py
- MapAt50BySize
- test_result_set.py
- RunMetadata
- check_inputs
- YoloFormatAdapter
- TorchvisionDetector
- LatexReportBuilder
- RobustnessReport
- _yolo

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 54 edges
2. `SchemaValidationError` - 42 edges
3. `ResultSet` - 31 edges
4. `componenti()` - 30 edges
5. `reproduce()` - 24 edges
6. `MetricResult` - 24 edges
7. `DetectorAdapter` - 22 edges
8. `Metric` - 22 edges
9. `DatasetAdapter` - 22 edges
10. `Detection` - 21 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `_due_volte()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_yolov8n_perturbata_con_metriche_su_exdark_vero()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_yolov8n_su_exdark_vero()` --calls--> `run_experiments()`  [INFERRED]
  tests/integration/test_riproducibilita.py → src/boss_bench/application/cli.py
- `test_check_components_crea_ogni_combinazione_una_volta()` --calls--> `check_components()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/reproduce.py

## Import Cycles
- None detected.

## Communities (72 total, 24 thin omitted)

### Community 1 - "PluginRegistry"
Cohesion: 0.09
Nodes (7): DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.26
Nodes (10): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+2 more)

### Community 4 - "numpy"
Cohesion: 0.11
Nodes (12): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+4 more)

### Community 5 - "Codice di validation"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.12
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 8 - "Sample"
Cohesion: 0.12
Nodes (3): boxes_from_instance_ids(), CityscapesFormatAdapter, Sample

### Community 9 - "result_set.py"
Cohesion: 0.12
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text() (+1 more)

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.14
Nodes (10): ComponentNotAvailableError, check_datasets(), download(), fetch_weights(), _inside(), read_plan(), reproduce(), ReproductionPlan (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.12
Nodes (23): componenti(), Generatore, Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_fetch_weights_elenco_non_valido() (+15 more)

### Community 13 - "pytest"
Cohesion: 0.07
Nodes (30): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice() (+22 more)

### Community 14 - "run_experiments"
Cohesion: 0.21
Nodes (3): run_experiments(), BatchRunner, RunLog

### Community 15 - ".from_directory"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 16 - ".__init__"
Cohesion: 0.11
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.12
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "detectors/base.py"
Cohesion: 0.11
Nodes (4): check_weights(), sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.12
Nodes (16): test_boxes_from_instance_ids(), digest(), run(), test_backlight_brightest_near_top(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+8 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.16
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "_immagine"
Cohesion: 0.15
Nodes (16): _acdc(), _acdc_json(), _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id() (+8 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.11
Nodes (10): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+2 more)

### Community 37 - "cli.py"
Cohesion: 0.09
Nodes (9): build_parser(), logged_records(), main(), report_generator(), RunRecord, ReportGenerator, test_cli_errori_espliciti(), test_cli_collega_il_generatore_del_livello_di_uscita() (+1 more)

### Community 38 - "boss_bench/application/__init__.py"
Cohesion: 0.10
Nodes (6): ConfigLoader, Evaluator, image_rng(), Perturbation, Pipeline, DatasetRegistry

### Community 39 - "json"
Cohesion: 0.06
Nodes (34): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), det() (+26 more)

### Community 40 - "calibration.py"
Cohesion: 0.17
Nodes (5): iou(), _greedy_match(), match_detections(), matched_ground_truth(), Detection

### Community 41 - ".from_file"
Cohesion: 0.22
Nodes (4): coco_categories(), _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 42 - "SchemaValidationError"
Cohesion: 0.18
Nodes (6): iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _check_latency(), _Prediction

### Community 43 - "test_detectors.py"
Cohesion: 0.09
Nodes (24): ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+16 more)

### Community 46 - "commands.py"
Cohesion: 0.12
Nodes (5): Command, RunExperiment, git_commit(), library_versions(), seed_everything()

### Community 47 - "finti.py"
Cohesion: 0.14
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (20): DatasetFinto, EvaluatorFinto, ReteFinta, _config(), _Conta, _ContaRilevamenti, _meta(), _SoloCani (+12 more)

### Community 49 - "yaml_esperimento"
Cohesion: 0.17
Nodes (7): test_yolov8n_perturbata_con_metriche_su_exdark_vero(), test_yolov8n_su_exdark_vero(), yaml_esperimento(), test_config_loader(), test_run_experiments_e_registro_predefinito(), radice(), test_reproduce_output_dir_fuori_da_results()

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.20
Nodes (10): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+2 more)

### Community 51 - "test_result_set.py"
Cohesion: 0.11
Nodes (13): dumps_record(), checked(), test_run_experiment_scrive_risultati_validi(), _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+5 more)

### Community 53 - "report.py"
Cohesion: 0.16
Nodes (4): _dataset(), _fmt(), ReportDirector, _slug()

### Community 55 - "registries.py"
Cohesion: 0.13
Nodes (4): Bdd100kAdapter, CityscapesAdapter, FoggyCityscapesAdapter, UnmappedClassError

### Community 56 - "test_adapters.py"
Cohesion: 0.10
Nodes (28): _adattatore_coco(), _cityscapes(), cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), _coco() (+20 more)

### Community 62 - "MarkdownReportBuilder"
Cohesion: 0.17
Nodes (3): MarkdownReportBuilder, read_metrics(), ReportGenerator

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - "RunMetadata"
Cohesion: 0.19
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 69 - "YoloFormatAdapter"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 70 - "TorchvisionDetector"
Cohesion: 0.13
Nodes (4): build_model(), TorchvisionDetector, ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

## Knowledge Gaps
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `DetectorAdapter`, `PluginRegistry`, `YoloFormatAdapter`, `TorchvisionDetector`, `pathlib`, `.from_file`, `.from_directory`, `.__init__`, `CocoAdapter`, `detectors/base.py`, `registries.py`, `test_adapters.py`, `ClassMap`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.0944741532976827 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `result_set.py` to `DetectorAdapter`, `RunMetadata`, `Codice di validation`, `Codice di result_set, records`, `pathlib`, `calibration.py`, `Sample`, `SchemaValidationError`, `.__init__`, `CocoAdapter`, `detectors/base.py`, `test_result_set.py`, `boss_bench/output/__init__.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `CityscapesFormatAdapter` connect `Sample` to `ClassMap`, `registries.py`, `pathlib`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._