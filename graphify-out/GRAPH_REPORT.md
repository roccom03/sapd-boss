# Graph Report - sapd-boss  (2026-12-26)

## Corpus Check
- 81 files · ~44,999 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1400 nodes · 3200 edges · 78 communities (56 shown, 22 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 106 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d6539b95`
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
- test_registries.py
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
- commands.py
- json
- calibration.py
- torchvision_detector.py
- SchemaValidationError
- test_detectors.py
- ClassMap
- coco_eval
- commands.py
- finti.py
- test_pipeline_commands.py
- .from_directory
- test_riproducibilita.py
- .from_jsonl
- MetricRegistry
- _adattatore_coco
- Components
- registries.py
- test_adapters.py
- .to_common
- ClassMap
- pytest
- numpy
- PerturbationBuilder
- report.py
- miss_rate.py
- MapAt50BySize
- test_result_set.py
- RunMetadata
- .run
- check_inputs
- YoloFormatAdapter
- TorchvisionDetector
- test_result_set.py
- parametrize
- _acdc
- .from_file
- ModelloTorchvisionFinto
- _yolo
- test_inner_applied_before_outer

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 54 edges
2. `SchemaValidationError` - 42 edges
3. `ResultSet` - 31 edges
4. `componenti()` - 30 edges
5. `Detection` - 24 edges
6. `MetricResult` - 24 edges
7. `reproduce()` - 24 edges
8. `DatasetAdapter` - 23 edges
9. `DetectorAdapter` - 22 edges
10. `Metric` - 22 edges

## Surprising Connections (you probably didn't know these)
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_pycocotools_coincide_con_ap50_su_dati_casuali()` --calls--> `ap50()`  [INFERRED]
  tests/integration/test_regioni_folla.py → src/boss_bench/output/bootstrap.py
- `test_pycocotools_coincide_con_ap50_su_dati_casuali()` --calls--> `match_image()`  [INFERRED]
  tests/integration/test_regioni_folla.py → src/boss_bench/output/bootstrap.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py

## Import Cycles
- None detected.

## Communities (78 total, 22 thin omitted)

### Community 1 - "PluginRegistry"
Cohesion: 0.10
Nodes (6): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), UnknownComponentError, test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.26
Nodes (10): _documenti(), _git(), _repo(), _script(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script(), test_portavoce_non_valido() (+2 more)

### Community 4 - "numpy"
Cohesion: 0.13
Nodes (10): meta(), metadati(), righe_esempio(), test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide() (+2 more)

### Community 5 - "Codice di validation"
Cohesion: 0.16
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 6 - "Codice di result_set, records"
Cohesion: 0.10
Nodes (4): condition_label(), MetricResult, _Metric, ResultSet

### Community 8 - "Detection"
Cohesion: 0.12
Nodes (4): boxes_from_instance_ids(), CityscapesFormatAdapter, group_boxes_from_instance_ids(), Detection

### Community 9 - "result_set.py"
Cohesion: 0.12
Nodes (9): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), Sample (+1 more)

### Community 10 - "metrics/coco.py"
Cohesion: 0.19
Nodes (4): RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "reproduce.py"
Cohesion: 0.15
Nodes (9): check_datasets(), download(), fetch_weights(), _inside(), read_plan(), reproduce(), ReproductionPlan, ReproductionResult (+1 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.09
Nodes (32): componenti(), yaml_esperimento(), test_cli_errori_espliciti(), test_config_loader(), test_run_experiments_e_registro_predefinito(), test_dataset_registrato_da_fuori_e_max_images(), Generatore, radice() (+24 more)

### Community 13 - "test_registries.py"
Cohesion: 0.11
Nodes (10): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati(), test_pesi_con_hash_sbagliato() (+2 more)

### Community 15 - "test_class_map.py"
Cohesion: 0.12
Nodes (8): cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory_cartella_mancante(), test_from_directory_chiavi_errate(), test_from_directory_source_diverso_dal_file(), test_sorgente_sconosciuta_errore_esplicito(), test_tabelle_non_valide()

### Community 16 - ".__init__"
Cohesion: 0.12
Nodes (7): boxes_from_bdd_label(), _check_values(), boxes_from_bbgt(), _check_values(), _clip(), ExDarkAdapter, read_image_list()

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (23): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+15 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.13
Nodes (3): acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "detectors/base.py"
Cohesion: 0.13
Nodes (4): check_weights(), sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "pytest"
Cohesion: 0.13
Nodes (14): _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto(), test_metrica_duplicata() (+6 more)

### Community 21 - "metrics/__init__.py"
Cohesion: 0.17
Nodes (4): Metric, MapAt50, MapAt50_95, RelativeDrop

### Community 23 - "test_records.py"
Cohesion: 0.19
Nodes (10): digest(), image(), run(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image(), test_global_numpy_state_untouched(), test_registry_errors() (+2 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.17
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "_immagine"
Cohesion: 0.23
Nodes (11): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+3 more)

### Community 36 - "PluginRegistry"
Cohesion: 0.12
Nodes (9): ConfigError, ExperimentConfig, _names(), _non_negative_int(), parse_conditions(), parse_experiments(), read_experiments(), config_hash() (+1 more)

### Community 37 - "cli.py"
Cohesion: 0.12
Nodes (8): build_parser(), logged_records(), main(), report_generator(), run_experiments(), BatchRunner, RunLog, test_comando_report_dal_registro()

### Community 38 - "commands.py"
Cohesion: 0.14
Nodes (8): Command, Components, RunExperiment, ConfigLoader, image_rng(), Pipeline, DatasetRegistry, DetectorRegistry

### Community 39 - "json"
Cohesion: 0.08
Nodes (26): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio(), D() (+18 more)

### Community 40 - "calibration.py"
Cohesion: 0.16
Nodes (5): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth()

### Community 41 - "torchvision_detector.py"
Cohesion: 0.15
Nodes (4): build_model(), coco_categories(), test_torchvision_architettura_non_supportata(), test_torchvision_architettura_reale_senza_pesi()

### Community 42 - "SchemaValidationError"
Cohesion: 0.18
Nodes (6): iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), _check_latency(), _Prediction

### Community 43 - "test_detectors.py"
Cohesion: 0.11
Nodes (19): ReteFinta, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina() (+11 more)

### Community 44 - "ClassMap"
Cohesion: 0.17
Nodes (6): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo()

### Community 46 - "commands.py"
Cohesion: 0.16
Nodes (3): git_commit(), library_versions(), seed_everything()

### Community 47 - "finti.py"
Cohesion: 0.13
Nodes (4): Conteggio, RegistroMetriche, RegistroPerturbazioni, Rumore

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.08
Nodes (21): DatasetFinto, EvaluatorFinto, ReteFinta, _config(), _Conta, _ContaRilevamenti, _meta(), _SoloCani (+13 more)

### Community 49 - ".from_directory"
Cohesion: 0.12
Nodes (12): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+4 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.09
Nodes (18): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_seme_diverso_file_diversi(), test_stato_casuale_globale_non_cambia() (+10 more)

### Community 51 - ".from_jsonl"
Cohesion: 0.16
Nodes (4): dumps_record(), checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 53 - "_adattatore_coco"
Cohesion: 0.19
Nodes (13): _adattatore_coco(), _coco(), test_coco_annotazioni_non_valide(), test_coco_campioni_in_ordine_e_riquadri_convertiti(), test_coco_categoria_non_mappata(), test_coco_elenco_mancante(), test_coco_file_o_cartella_mancanti(), test_coco_id_immagine_ripetuto() (+5 more)

### Community 54 - "Components"
Cohesion: 0.18
Nodes (3): ComponentNotAvailableError, check_components(), perturbations_to_list()

### Community 55 - "registries.py"
Cohesion: 0.14
Nodes (3): Bdd100kAdapter, CityscapesAdapter, FoggyCityscapesAdapter

### Community 56 - "test_adapters.py"
Cohesion: 0.16
Nodes (13): _cityscapes(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_cityscapes_annotazione_mancante(), test_cityscapes_dimensioni_diverse(), test_cityscapes_formato_generico_e_max_images(), test_cityscapes_nessuna_immagine_col_suffisso(), test_cityscapes_non_legge_le_immagini_con_nebbia() (+5 more)

### Community 57 - ".to_common"
Cohesion: 0.18
Nodes (3): UnmappedClassError, test_from_directory(), test_tabella_coco_copre_le_classi_delle_reti()

### Community 59 - "pytest"
Cohesion: 0.13
Nodes (17): det(), gt(), _riga(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione() (+9 more)

### Community 60 - "numpy"
Cohesion: 0.17
Nodes (9): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_group_boxes_from_instance_ids(), test_backlight_brightest_near_top(), test_identity_returns_unchanged_copy(), test_new_perturbation_without_touching_code(), test_wrong_image_rejected(), test_detection_accetta_ndarray_e_riquadro_degenere() (+1 more)

### Community 62 - "report.py"
Cohesion: 0.05
Nodes (11): _dataset(), _fmt(), LatexReportBuilder, MarkdownReportBuilder, read_metrics(), ReportBuilder, ReportDirector, ReportGenerator (+3 more)

### Community 63 - "miss_rate.py"
Cohesion: 0.19
Nodes (3): box_area(), MissRate, MissRateLarge

### Community 65 - "test_result_set.py"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 66 - "RunMetadata"
Cohesion: 0.21
Nodes (3): RunMetadata, test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(), test_run_metadata_from_dict_campo_mancante()

### Community 69 - "YoloFormatAdapter"
Cohesion: 0.50
Nodes (3): bus(), cmap(), immagine()

### Community 71 - "test_result_set.py"
Cohesion: 0.25
Nodes (8): _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni(), test_metadata_metric_table(), test_run_id_non_dichiarato(), test_to_jsonl_insieme_vuoto_non_scrive()

### Community 72 - "parametrize"
Cohesion: 0.20
Nodes (9): _exdark_con_lista(), test_boxes_from_bbgt_errori(), test_boxes_from_bdd_label_errori(), test_coco_parametri_non_validi(), test_exdark_argomenti_non_validi(), test_exdark_filtri(), test_exdark_lista_mancante_o_incompleta(), test_read_image_list_errori() (+1 more)

### Community 73 - "_acdc"
Cohesion: 0.28
Nodes (7): _acdc(), _acdc_json(), test_acdc_argomenti_non_validi(), test_acdc_condizione_assente_o_senza_riferimenti(), test_acdc_coppie_e_riferimenti_con_lo_stesso_id(), test_acdc_file_mancanti(), test_acdc_senza_coppie_e_max_images()

### Community 74 - ".from_file"
Cohesion: 0.29
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

### Community 75 - "ModelloTorchvisionFinto"
Cohesion: 0.29
Nodes (5): ModelloTorchvisionFinto, test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 76 - "_yolo"
Cohesion: 0.43
Nodes (7): _adattatore_yolo(), test_yolo_cartelle_mancanti(), test_yolo_conversione_righe_vuote_e_crlf(), test_yolo_etichette_mancanti(), test_yolo_max_images(), test_yolo_righe_non_valide(), _yolo()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `DetectorAdapter`, `PluginRegistry`, `YoloFormatAdapter`, `TorchvisionDetector`, `pathlib`, `torchvision_detector.py`, `.from_file`, `test_class_map.py`, `.__init__`, `.from_directory`, `CocoAdapter`, `detectors/base.py`, `test_pipeline_commands.py`, `registries.py`, `.to_common`, `ClassMap`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `DetectorAdapter`) actually correct?**
  _`ClassMap` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `PluginRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.0967741935483871 - nodes in this community are weakly interconnected._
- **Why does `MetricResult` connect `Codice di result_set, records` to `check_inputs`, `calibration.py`, `result_set.py`, `SchemaValidationError`, `coco_eval`, `test_pipeline_commands.py`, `test_metrics.py`, `miss_rate.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di result_set, records` to `RunMetadata`, `.run`, `Codice di validation`, `test_result_set.py`, `Detection`, `result_set.py`, `SchemaValidationError`, `test_riproducibilita.py`, `.from_jsonl`, `report.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._