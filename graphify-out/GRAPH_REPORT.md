# Graph Report - sapd-boss  (2026-12-26)

## Corpus Check
- 81 files · ~46,596 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1433 nodes · 3254 edges · 88 communities (55 shown, 33 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 114 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9fcac7e8`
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
- SchemaValidationError
- metrics/coco.py
- boss_bench/application/__init__.py
- test_reproduce.py
- test_regioni_folla.py
- RunRecord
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
- test_tabelle_validazione.py
- calibration.py
- test_pipeline_commands.py
- SchemaValidationError
- test_detectors.py
- .get
- coco_eval
- commands.py
- finti.py
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- adapters/__init__.py
- MetricRegistry
- test_intervalli.py
- Components
- Sample
- test_adapters.py
- ClassMap
- ClassMap
- json
- test_report.py
- PerturbationBuilder
- Path
- miss_rate.py
- MapAt50BySize
- test_result_set.py
- RunMetadata
- report.py
- YoloFormatAdapter
- TorchvisionDetector
- test_result_set.py
- numpy
- test_pipeline_valuta_solo_le_classi_annotate
- UltralyticsDetector
- build_model
- _yolo
- test_inner_applied_before_outer
- result_set.py
- ReportBuilder
- LatexReportBuilder
- Any
- _yolo_finto
- RobustnessReport
- MarkdownReportBuilder
- schema/conftest.py
- _carica

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 54 edges
2. `SchemaValidationError` - 42 edges
3. `componenti()` - 36 edges
4. `ResultSet` - 31 edges
5. `reproduce()` - 24 edges
6. `MetricResult` - 24 edges
7. `Detection` - 24 edges
8. `DetectorAdapter` - 22 edges
9. `Metric` - 22 edges
10. `DatasetAdapter` - 22 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `scrivi_serie()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `test_comando_report_solo_esecuzioni_del_piano()` --uses--> `RunRecord`  [INFERRED]
  tests/unit/output/test_report.py → src/boss_bench/application/commands.py
- `test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini()` --calls--> `ap50()`  [INFERRED]
  tests/integration/test_intervalli.py → src/boss_bench/output/bootstrap.py

## Import Cycles
- None detected.

## Communities (88 total, 33 thin omitted)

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
Cohesion: 0.16
Nodes (10): metadati(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_run_metadata_non_valido() (+2 more)

### Community 5 - "Codice di validation"
Cohesion: 0.17
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.10
Nodes (5): condition_label(), normalize_perturbations(), perturbations_to_list(), ResultSet, checked()

### Community 8 - "Detection"
Cohesion: 0.13
Nodes (5): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids()

### Community 9 - "SchemaValidationError"
Cohesion: 0.20
Nodes (3): SchemaValidationError, _is_int(), _require_text()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.12
Nodes (14): ComponentNotAvailableError, RunExperiment, ConfigError, read_experiments(), ConfigLoader, check_datasets(), download(), fetch_weights() (+6 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.09
Nodes (23): Generatore, radice(), Scaricatore, _scrivi(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_fetch_weights_elenco_non_valido() (+15 more)

### Community 13 - "test_regioni_folla.py"
Cohesion: 0.22
Nodes (9): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+1 more)

### Community 14 - "RunRecord"
Cohesion: 0.10
Nodes (7): BatchRunner, RunLog, RunRecord, ReportGenerator, ReproductionResult, test_cli_passa_le_opzioni_a_reproduce(), finto()

### Community 15 - ".from_directory"
Cohesion: 0.06
Nodes (22): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+14 more)

### Community 16 - ".__init__"
Cohesion: 0.14
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 19 - "detectors/base.py"
Cohesion: 0.17
Nodes (3): check_weights(), sha256_of(), WeightsError

### Community 20 - "pytest"
Cohesion: 0.11
Nodes (19): test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide(), test_espansione_reti_per_dataset_e_valori_predefiniti(), test_lettura_file(), test_valori_non_validi(), _metti(), _modifica(), _scrivi() (+11 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.15
Nodes (12): digest(), image(), run(), test_change_grows_with_severity(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched() (+4 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.17
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "_immagine"
Cohesion: 0.15
Nodes (16): _acdc(), _acdc_json(), _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id() (+8 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.14
Nodes (7): ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), config_hash(), test_hash_stabile_e_sensibile()

### Community 37 - "cli.py"
Cohesion: 0.12
Nodes (9): build_parser(), _inside(), logged_records(), main(), plan_records(), report_generator(), run_experiments(), test_comando_report_senza_esecuzioni_del_piano() (+1 more)

### Community 38 - "boss_bench/application/__init__.py"
Cohesion: 0.14
Nodes (4): Evaluator, image_rng(), Perturbation, Pipeline

### Community 39 - "test_tabelle_validazione.py"
Cohesion: 0.20
Nodes (10): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora(), _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero() (+2 more)

### Community 40 - "calibration.py"
Cohesion: 0.16
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.14
Nodes (13): componenti(), yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi() (+5 more)

### Community 42 - "SchemaValidationError"
Cohesion: 0.14
Nodes (6): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), test_esempio_valido_si_rilegge_identico()

### Community 43 - "test_detectors.py"
Cohesion: 0.16
Nodes (12): ReteFinta, test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida() (+4 more)

### Community 46 - "commands.py"
Cohesion: 0.09
Nodes (6): Command, git_commit(), library_versions(), seed_everything(), DatasetRegistry, DetectorRegistry

### Community 47 - "finti.py"
Cohesion: 0.18
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.10
Nodes (13): DatasetFinto, ReteFinta, Rumore, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale() (+5 more)

### Community 49 - "test_registries.py"
Cohesion: 0.11
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+5 more)

### Community 53 - "test_intervalli.py"
Cohesion: 0.25
Nodes (11): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+3 more)

### Community 54 - "Components"
Cohesion: 0.18
Nodes (3): Components, check_components(), test_check_components_crea_ogni_combinazione_una_volta()

### Community 56 - "test_adapters.py"
Cohesion: 0.08
Nodes (38): _adattatore_coco(), _cityscapes(), _coco(), _exdark_con_lista(), test_acdc_argomenti_non_validi(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_boxes_from_bbgt_errori() (+30 more)

### Community 57 - "ClassMap"
Cohesion: 0.13
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 59 - "json"
Cohesion: 0.36
Nodes (7): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio()

### Community 60 - "test_report.py"
Cohesion: 0.17
Nodes (7): scrivi_serie(), serie(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (4): check_inputs(), box_area(), MissRate, MissRateLarge

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 69 - "YoloFormatAdapter"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 71 - "test_result_set.py"
Cohesion: 0.24
Nodes (9): _insieme(), test_add_prediction_argomenti_non_validi(), test_andata_e_ritorno_jsonl_utf8(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato() (+1 more)

### Community 72 - "numpy"
Cohesion: 0.20
Nodes (9): test_boxes_from_instance_ids(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code() (+1 more)

### Community 73 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

### Community 75 - "build_model"
Cohesion: 0.18
Nodes (4): build_model(), ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 79 - "result_set.py"
Cohesion: 0.12
Nodes (9): _check_keys(), Detection, _is_number(), MetricResult, _require_finite(), _check_latency(), _Metric, _Prediction (+1 more)

### Community 83 - "_yolo_finto"
Cohesion: 0.22
Nodes (7): _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome(), test_ultralytics_metadata(), test_ultralytics_numero_di_risultati_errato(), _yolo_finto(), YoloFinto

### Community 87 - "_carica"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetricResult` connect `result_set.py` to `check_inputs`, `Codice di result_set, records`, `calibration.py`, `test_pipeline_valuta_solo_le_classi_annotate`, `SchemaValidationError`, `coco_eval`, `test_pipeline_commands.py`, `test_metrics.py`, `miss_rate.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `ClassMap` connect `ClassMap` to `DetectorAdapter`, `PluginRegistry`, `YoloFormatAdapter`, `TorchvisionDetector`, `pathlib`, `UltralyticsDetector`, `.get`, `commands.py`, `.from_directory`, `.__init__`, `CocoAdapter`, `adapters/__init__.py`, `detectors/base.py`, `_carica`, `Sample`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di result_set, records` be split into smaller, more focused modules?**
  _Cohesion score 0.10037878787878787 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `SchemaValidationError` to `DetectorAdapter`, `RunMetadata`, `Codice di validation`, `Codice di result_set, records`, `pathlib`, `SchemaValidationError`, `result_set.py`, `.__init__`, `CocoAdapter`, `detectors/base.py`, `Sample`, `boss_bench/output/__init__.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._