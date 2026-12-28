# Graph Report - sapd-boss  (2026-12-28)

## Corpus Check
- 81 files · ~47,180 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1449 nodes · 3279 edges · 84 communities (56 shown, 28 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 121 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f2a7e1a3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- run_experiments
- registries.py
- test_bootstrap.py
- test_prepara_consegna.py
- ClassMap
- .from_directory
- ResultSet
- boss_bench/schema/__init__.py
- CityscapesFormatAdapter
- environment.py
- metrics/coco.py
- reproduce.py
- test_reproduce.py
- json
- jsonl.py
- test_class_map.py
- load_image
- test_metrics.py
- CocoAdapter
- DetectorAdapter
- pytest
- metrics/__init__.py
- numpy
- perturbations/__init__.py
- boss_bench/output/__init__.py
- _immagine
- config.py
- cli.py
- .run
- test_tabelle_conclusioni.py
- iou
- test_pipeline_commands.py
- validation.py
- test_detectors.py
- .get
- coco_eval
- result_set.py
- .to_common
- ReteFinta
- finti.py
- test_riproducibilita.py
- RunMetadata
- MetricRegistry
- test_intervalli.py
- SchemaValidationError
- UltralyticsDetector
- test_adapters.py
- .__init__
- test_estrai_metriche.py
- test_report.py
- check_components
- .generate
- test_pipeline_valuta_solo_le_classi_annotate
- MapAt50BySize
- _bdd
- pipeline.py
- report.py
- test_download_interrotto_non_lascia_il_file_finale
- torchvision_detector.py
- test_records.py
- test_tabelle_validazione.py
- radice
- _yolo
- commands.py
- records.py
- ReportBuilder
- LatexReportBuilder
- RobustnessReport
- MarkdownReportBuilder

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 54 edges
2. `SchemaValidationError` - 42 edges
3. `componenti()` - 37 edges
4. `ResultSet` - 31 edges
5. `MetricResult` - 24 edges
6. `Detection` - 24 edges
7. `reproduce()` - 24 edges
8. `DetectorAdapter` - 22 edges
9. `Metric` - 22 edges
10. `DatasetAdapter` - 22 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `finto()` --calls--> `ReproductionResult`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/reproduce.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `_config()` --calls--> `ExperimentConfig`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/config.py
- `test_run_experiments_e_registro_predefinito()` --calls--> `run_experiments()`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/application/cli.py

## Import Cycles
- None detected.

## Communities (84 total, 28 thin omitted)

### Community 0 - "run_experiments"
Cohesion: 0.13
Nodes (5): _inside(), plan_log(), run_experiments(), BatchRunner, RunLog

### Community 1 - "registries.py"
Cohesion: 0.17
Nodes (7): DatasetRegistry, DetectorRegistry, PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "test_bootstrap.py"
Cohesion: 0.11
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.21
Nodes (12): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+4 more)

### Community 4 - "ClassMap"
Cohesion: 0.19
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 5 - ".from_directory"
Cohesion: 0.12
Nodes (11): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+3 more)

### Community 6 - "ResultSet"
Cohesion: 0.14
Nodes (3): MetricResult, _Metric, ResultSet

### Community 7 - "boss_bench/schema/__init__.py"
Cohesion: 0.15
Nodes (3): DatasetAdapter, HomeObjectsAdapter, YoloFormatAdapter

### Community 8 - "CityscapesFormatAdapter"
Cohesion: 0.12
Nodes (5): boxes_from_instance_ids(), CityscapesAdapter, CityscapesFormatAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids()

### Community 9 - "environment.py"
Cohesion: 0.14
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.13
Nodes (10): ComponentNotAvailableError, ConfigError, check_datasets(), fetch_weights(), _inside(), read_plan(), ReportGenerator, reproduce() (+2 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.10
Nodes (24): Generatore, Scaricatore, _scrivi(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_cli_passa_le_opzioni_a_reproduce(), finto() (+16 more)

### Community 13 - "json"
Cohesion: 0.25
Nodes (9): D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla(), test_leggi_condizioni_e_confronti() (+1 more)

### Community 14 - "jsonl.py"
Cohesion: 0.12
Nodes (8): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 15 - "test_class_map.py"
Cohesion: 0.12
Nodes (9): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory_cartella_mancante(), test_from_directory_chiavi_errate(), test_from_directory_senza_file(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito() (+1 more)

### Community 16 - "load_image"
Cohesion: 0.13
Nodes (3): load_image(), Bdd100kAdapter, Sample

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.11
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.10
Nodes (5): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError

### Community 20 - "pytest"
Cohesion: 0.13
Nodes (19): test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_boxes_from_instance_ids_errori(), test_group_boxes_from_instance_ids(), test_load_image_mancante(), _metti(), _modifica(), _scrivi() (+11 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.11
Nodes (7): check_inputs(), Metric, matched_ground_truth(), box_area(), MissRate, MissRateLarge, RelativeDrop

### Community 23 - "numpy"
Cohesion: 0.09
Nodes (21): bus(), cmap(), immagine(), digest(), image(), run(), test_backlight_brightest_near_top(), test_change_grows_with_severity() (+13 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.17
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "_immagine"
Cohesion: 0.26
Nodes (10): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+2 more)

### Community 36 - "config.py"
Cohesion: 0.10
Nodes (11): ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash(), test_chiavi_mancanti_e_tipo() (+3 more)

### Community 37 - "cli.py"
Cohesion: 0.11
Nodes (8): build_parser(), logged_records(), main(), plan_records(), report_generator(), RunRecord, ReproductionPlan, test_registro_con_righe_senza_protocollo_della_rete()

### Community 39 - "test_tabelle_conclusioni.py"
Cohesion: 0.36
Nodes (4): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora()

### Community 40 - "iou"
Cohesion: 0.17
Nodes (4): iou(), ExpectedCalibrationError, _greedy_match(), match_detections()

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.12
Nodes (15): componenti(), yaml_esperimento(), _config(), test_ambiente(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiment_metrica_sconosciuta(), test_run_experiment_scrive_risultati_validi() (+7 more)

### Community 42 - "validation.py"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.07
Nodes (28): ModelloTorchvisionFinto, ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_pesi_veri_trovano_autobus_e_persone() (+20 more)

### Community 45 - "coco_eval"
Cohesion: 0.17
Nodes (4): coco_eval(), MapAt50, MapAt50_95, _value()

### Community 46 - "result_set.py"
Cohesion: 0.18
Nodes (4): condition_label(), Detection, _check_latency(), _Prediction

### Community 47 - ".to_common"
Cohesion: 0.15
Nodes (3): UnmappedClassError, test_from_directory(), test_tabella_coco_copre_le_classi_delle_reti()

### Community 48 - "ReteFinta"
Cohesion: 0.10
Nodes (13): DatasetFinto, ReteFinta, Rumore, _Conta, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale() (+5 more)

### Community 49 - "finti.py"
Cohesion: 0.07
Nodes (14): Conteggio, RegistroMetriche, RegistroPerturbazioni, test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto() (+6 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+5 more)

### Community 51 - "RunMetadata"
Cohesion: 0.19
Nodes (3): read_metrics(), RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6()

### Community 53 - "test_intervalli.py"
Cohesion: 0.23
Nodes (11): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+3 more)

### Community 56 - "test_adapters.py"
Cohesion: 0.08
Nodes (40): _acdc(), _acdc_json(), _adattatore_coco(), _cityscapes(), _coco(), _exdark_con_lista(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti() (+32 more)

### Community 57 - ".__init__"
Cohesion: 0.13
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 59 - "test_estrai_metriche.py"
Cohesion: 0.33
Nodes (7): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio()

### Community 60 - "test_report.py"
Cohesion: 0.16
Nodes (9): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_comando_report_solo_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali() (+1 more)

### Community 61 - "check_components"
Cohesion: 0.10
Nodes (3): MetricFactory, PerturbationBuilder, check_components()

### Community 63 - "test_pipeline_valuta_solo_le_classi_annotate"
Cohesion: 0.20
Nodes (4): EvaluatorFinto, _ContaRilevamenti, _SoloCani, test_pipeline_valuta_solo_le_classi_annotate()

### Community 65 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _dataset(), _fmt(), _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 70 - "torchvision_detector.py"
Cohesion: 0.12
Nodes (3): build_model(), coco_categories(), TorchvisionDetector

### Community 71 - "test_records.py"
Cohesion: 0.08
Nodes (22): meta(), metadati(), righe_esempio(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido() (+14 more)

### Community 72 - "test_tabelle_validazione.py"
Cohesion: 0.46
Nodes (6): _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero(), test_indice_ignora_i_valori_e_rifiuta_confronti_incoerenti(), test_tabelle_complete_su_una_cartella()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

### Community 78 - "commands.py"
Cohesion: 0.18
Nodes (5): Command, Components, RunExperiment, ConfigLoader, Pipeline

### Community 79 - "records.py"
Cohesion: 0.17
Nodes (7): _check_keys(), _is_int(), _is_number(), normalize_perturbations(), perturbations_to_list(), _require_finite(), _require_text()

## Knowledge Gaps
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `registries.py`, `.from_directory`, `torchvision_detector.py`, `boss_bench/schema/__init__.py`, `CityscapesFormatAdapter`, `.to_common`, `load_image`, `test_class_map.py`, `CocoAdapter`, `DetectorAdapter`, `numpy`, `UltralyticsDetector`, `.__init__`, `.samples`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `run_experiments` be split into smaller, more focused modules?**
  _Cohesion score 0.12554112554112554 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `ResultSet` to `report.py`, `.run`, `boss_bench/schema/__init__.py`, `test_records.py`, `validation.py`, `result_set.py`, `jsonl.py`, `RunMetadata`, `SchemaValidationError`, `test_report.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_bootstrap.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11462450592885376 - nodes in this community are weakly interconnected._
- **Why does `ReportBuilder` connect `ReportBuilder` to `report.py`, `LatexReportBuilder`, `Any`, `RobustnessReport`, `MarkdownReportBuilder`, `boss_bench/output/__init__.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._