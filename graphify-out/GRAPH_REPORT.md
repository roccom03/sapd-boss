# Graph Report - sapd-boss  (2026-12-30)

## Corpus Check
- 84 files · ~50,264 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: .jsonl 1)

## Summary
- 1531 nodes · 3518 edges · 84 communities (54 shown, 30 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 131 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `66b08b4f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_costi.py
- PluginRegistry
- cityscapes.py
- test_prepara_consegna.py
- .__init__
- .from_directory
- ResultSet
- adapters/__init__.py
- CityscapesFormatAdapter
- commands.py
- metrics/coco.py
- boss_bench/application/__init__.py
- test_reproduce.py
- ClassMap
- jsonl.py
- DatasetRegistry
- finti.py
- test_metrics.py
- CocoAdapter
- DetectorAdapter
- test_validation.py
- metrics/__init__.py
- test_records.py
- perturbations/__init__.py
- boss_bench/output/__init__.py
- test_adapters.py
- .to_common
- cli.py
- Pipeline
- test_confronta_riproduzione.py
- test_tabella_costi.py
- test_pipeline_commands.py
- validation.py
- test_detectors.py
- _bdd
- coco_eval
- calibration.py
- miss_rate.py
- test_pipeline_commands.py
- test_registries.py
- test_riproducibilita.py
- MetricResult
- MetricRegistry
- pipeline.py
- pytest
- .run
- radice
- _immagine
- YoloFormatAdapter
- test_estrai_metriche.py
- test_report.py
- importlib_util
- Path
- test_tabelle_validazione.py
- Any
- MarkdownReportBuilder
- TorchvisionDetector
- report.py
- Sample
- test_download_interrotto_non_lascia_il_file_finale
- pytest
- Command
- numpy
- Generatore
- test_run_log_e_batch_runner
- test_run_experiment_thread_cambiati_durante_le_misure
- test_cli_passa_le_opzioni_a_reproduce
- records.py
- ReportBuilder
- LatexReportBuilder
- RobustnessReport
- json

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 51 edges
2. `componenti()` - 44 edges
3. `SchemaValidationError` - 40 edges
4. `ResultSet` - 31 edges
5. `DetectorAdapter` - 25 edges
6. `MetricResult` - 25 edges
7. `Detection` - 24 edges
8. `reproduce()` - 24 edges
9. `Metric` - 22 edges
10. `DatasetAdapter` - 22 edges

## Surprising Connections (you probably didn't know these)
- `finto()` --calls--> `ReproductionResult`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/reproduce.py
- `samples()` --calls--> `Sample`  [INFERRED]
  tests/unit/application/test_pipeline_commands.py → src/boss_bench/schema/records.py
- `test_piano_del_repository_valido()` --calls--> `read_experiments()`  [INFERRED]
  tests/unit/application/test_reproduce.py → src/boss_bench/application/config.py
- `test_evaluator_with_registry()` --calls--> `Evaluator`  [INFERRED]
  tests/unit/domain/test_metrics.py → src/boss_bench/domain/evaluation/__init__.py
- `test_config_costo_valori_non_validi()` --uses--> `ConfigError`  [INFERRED]
  tests/unit/application/test_costi.py → src/boss_bench/application/config.py

## Import Cycles
- None detected.

## Communities (84 total, 30 thin omitted)

### Community 0 - "test_costi.py"
Cohesion: 0.05
Nodes (23): peak_memory_mb(), _peak_working_set_windows(), _names(), _non_negative_int(), parse_conditions(), parse_experiments(), test_chiavi_mancanti_e_tipo(), test_condizioni_non_valide() (+15 more)

### Community 1 - "PluginRegistry"
Cohesion: 0.18
Nodes (5): PluginRegistry, _read_definitions(), _torchvision(), _ultralytics(), test_file_di_definizioni()

### Community 2 - "cityscapes.py"
Cohesion: 0.12
Nodes (7): immagini(), map50_pycocotools(), test_ap50_coincide_con_la_metrica_torchmetrics(), test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(), test_calo_appaiato_per_image_id(), test_differenza_indipendente(), test_intervallo_riproducibile_e_contiene_il_valore()

### Community 3 - "test_prepara_consegna.py"
Cohesion: 0.24
Nodes (11): _documenti(), _git(), _repo(), _script(), test_commit_diverso_da_head_non_guarda_la_cartella_di_lavoro(), test_documenti_mancanti_o_sbagliati(), test_lo_zip_contiene_documenti_codice_e_link(), test_modifiche_non_salvate_fermano_lo_script() (+3 more)

### Community 4 - ".__init__"
Cohesion: 0.15
Nodes (4): _check_values(), _check_values(), ExDarkAdapter, read_image_list()

### Community 5 - ".from_directory"
Cohesion: 0.10
Nodes (16): test_acdc_vero(), test_bdd100k_etichette_vere(), test_cityscapes_pulito_vero(), test_coco_val2017_vero(), test_exdark_vero(), test_foggy_cityscapes_vero(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro() (+8 more)

### Community 6 - "ResultSet"
Cohesion: 0.10
Nodes (3): condition_label(), perturbations_to_list(), ResultSet

### Community 7 - "adapters/__init__.py"
Cohesion: 0.08
Nodes (11): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), boxes_from_instance_ids(), CityscapesAdapter, FoggyCityscapesAdapter, group_boxes_from_instance_ids() (+3 more)

### Community 9 - "commands.py"
Cohesion: 0.08
Nodes (6): ComponentNotAvailableError, config_hash(), git_commit(), library_versions(), processor_name(), seed_everything()

### Community 10 - "metrics/coco.py"
Cohesion: 0.12
Nodes (8): MapAt50, MapAt50_95, MapAt50BySize, MapAt50Large, RecallBySize, RecallLarge, RecallMedium, RecallSmall

### Community 11 - "boss_bench/application/__init__.py"
Cohesion: 0.10
Nodes (14): RunExperiment, ConfigError, ExperimentConfig, read_experiments(), check_components(), check_datasets(), fetch_weights(), _inside() (+6 more)

### Community 12 - "test_reproduce.py"
Cohesion: 0.13
Nodes (24): componenti(), Scaricatore, _scrivi(), test_check_components_crea_ogni_combinazione_una_volta(), test_check_datasets(), test_check_datasets_vuoto(), test_cli_collega_il_generatore_del_livello_di_uscita(), test_fetch_weights_elenco_non_valido() (+16 more)

### Community 13 - "ClassMap"
Cohesion: 0.18
Nodes (7): ClassMap, cmap_bdd(), cmap_cityscapes(), cmap_coco(), cmap_exdark(), cmap_yolo(), cmap()

### Community 14 - "jsonl.py"
Cohesion: 0.14
Nodes (8): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), test_andata_e_ritorno_jsonl_utf8(), test_esempio_valido_si_rilegge_identico()

### Community 15 - "DatasetRegistry"
Cohesion: 0.16
Nodes (3): DatasetRegistry, DetectorRegistry, UnknownComponentError

### Community 16 - "finti.py"
Cohesion: 0.20
Nodes (3): Conteggio, RegistroMetriche, RegistroPerturbazioni

### Community 17 - "test_metrics.py"
Cohesion: 0.07
Nodes (24): Evaluator, det(), gt(), test_coco_evaluation_shared_between_metrics(), test_ece_by_hand(), test_ece_perfect_and_undefined(), test_evaluator_with_registry(), test_map50_and_map50_95_are_different() (+16 more)

### Community 18 - "CocoAdapter"
Cohesion: 0.07
Nodes (5): MetricFactory, PerturbationBuilder, acdc_base_name(), AcdcAdapter, CocoAdapter

### Community 19 - "DetectorAdapter"
Cohesion: 0.11
Nodes (5): check_weights(), DetectorAdapter, sha256_of(), WeightsError, UltralyticsDetector

### Community 20 - "test_validation.py"
Cohesion: 0.07
Nodes (25): meta(), metadati(), righe_esempio(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati(), test_extend_unisce_esecuzioni() (+17 more)

### Community 23 - "test_records.py"
Cohesion: 0.09
Nodes (18): digest(), image(), run(), test_backlight_brightest_near_top(), test_change_grows_with_severity(), test_composition_rain_then_blur(), test_darkness_gets_darker_with_severity(), test_different_seed_different_image() (+10 more)

### Community 24 - "perturbations/__init__.py"
Cohesion: 0.06
Nodes (15): _check_image(), Identity, Perturbation, PerturbationDecorator, Fog, GaussianNoise, _ImageCorruption, JpegCompression (+7 more)

### Community 26 - "boss_bench/output/__init__.py"
Cohesion: 0.18
Nodes (10): ap50(), bootstrap(), difference_interval(), ImageMatches, Interval, map50_interval(), match_image(), paired_drop_interval() (+2 more)

### Community 35 - "test_adapters.py"
Cohesion: 0.07
Nodes (46): _acdc(), _acdc_json(), _adattatore_coco(), _adattatore_yolo(), _cityscapes(), _coco(), _exdark_con_lista(), test_acdc_argomenti_non_validi() (+38 more)

### Community 36 - ".to_common"
Cohesion: 0.16
Nodes (3): UnmappedClassError, test_from_directory(), test_tabella_coco_copre_le_classi_delle_reti()

### Community 37 - "cli.py"
Cohesion: 0.07
Nodes (14): build_parser(), _inside(), logged_records(), main(), plan_log(), plan_records(), run_experiments(), BatchRunner (+6 more)

### Community 39 - "test_confronta_riproduzione.py"
Cohesion: 0.40
Nodes (11): _copie(), _metrica(), _pred(), _script(), _scrivi(), test_differenze_non_numeriche_fermano_lo_script(), test_file_mancante(), test_riproduzione_identica_a_meno_del_commit() (+3 more)

### Community 40 - "test_tabella_costi.py"
Cohesion: 0.27
Nodes (7): _script(), _serie(), test_macchine_diverse(), test_serie_assente(), test_tabella_con_valori_macchina_e_sorgenti(), test_tabella_della_relazione_rigenerata_identica(), test_valore_mancante()

### Community 41 - "test_pipeline_commands.py"
Cohesion: 0.09
Nodes (17): EvaluatorFinto, yaml_esperimento(), _config(), _Conta, _ContaRilevamenti, _SoloCani, test_cli_errori_espliciti(), test_commit_sporco_solo_per_modifiche_a_codice_e_configurazioni() (+9 more)

### Community 42 - "validation.py"
Cohesion: 0.15
Nodes (10): _check_finite(), _field_path(), _is_strict_integer(), _join(), _json_type(), load_schema(), _translate(), validate_file() (+2 more)

### Community 43 - "test_detectors.py"
Cohesion: 0.07
Nodes (30): test_run_experiment_registra_latenze_e_memoria(), ModelloTorchvisionFinto, ReteFinta, ReteFintaMisurata, _risultato_yolo(), test_check_weights(), test_metadata_e_riscaldamento(), test_metadata_incompleti_errore() (+22 more)

### Community 44 - "_bdd"
Cohesion: 0.33
Nodes (10): _bdd(), _bdd_etichetta(), test_bdd100k_argomenti_non_validi(), test_bdd100k_classe_non_mappata_subito(), test_bdd100k_conversione_e_ordine(), test_bdd100k_filtri(), test_bdd100k_immagine_mancante(), test_bdd100k_nessuna_immagine_nel_filtro() (+2 more)

### Community 45 - "coco_eval"
Cohesion: 0.18
Nodes (3): check_inputs(), coco_eval(), _value()

### Community 46 - "calibration.py"
Cohesion: 0.15
Nodes (6): iou(), ExpectedCalibrationError, _greedy_match(), match_detections(), matched_ground_truth(), Detection

### Community 47 - "miss_rate.py"
Cohesion: 0.19
Nodes (4): box_area(), in_size_range(), MissRate, MissRateLarge

### Community 48 - "test_pipeline_commands.py"
Cohesion: 0.10
Nodes (12): DatasetFinto, ReteFinta, ReteFintaMisurata, Rumore, _meta(), test_pipeline_aggiunge_a_un_insieme_esistente(), test_pipeline_errori(), test_pipeline_non_modifica_l_immagine_originale() (+4 more)

### Community 49 - "test_registries.py"
Cohesion: 0.11
Nodes (11): test_bdd100k_con_un_fattore_alla_volta(), test_configurazione_del_repository(), test_dataset_percorsi_relativi_alla_radice(), test_dataset_registrato_da_fuori_e_max_images(), test_dataset_senza_adapter_o_con_tipo_ignoto(), test_exdark_diviso_per_tipo_di_illuminazione(), test_from_directory_collega_perturbazioni_e_metriche_del_dominio(), test_from_directory_registri_sostituiti_o_scollegati() (+3 more)

### Community 50 - "test_riproducibilita.py"
Cohesion: 0.13
Nodes (13): _comp(), _due_volte(), _immagine(), _perturbata(), test_perturbazione_vera_stesse_immagini(), test_perturbazioni_casuali_cambiano_con_il_seme(), test_perturbazioni_uguali_in_un_altro_processo(), test_seme_diverso_file_diversi() (+5 more)

### Community 51 - "MetricResult"
Cohesion: 0.14
Nodes (4): MetricResult, _check_latency(), _Metric, _Prediction

### Community 53 - "pipeline.py"
Cohesion: 0.18
Nodes (3): Evaluator, image_rng(), Perturbation

### Community 54 - "pytest"
Cohesion: 0.28
Nodes (10): det(), gt(), _script(), test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini(), test_configurazione_controllata(), test_confronti_tra_dataset(), test_intervalli_di_un_esecuzione(), test_mancati_per_immagine_come_missrate() (+2 more)

### Community 55 - ".run"
Cohesion: 0.09
Nodes (3): latency_summary(), check_image(), test_riassunto_delle_latenze()

### Community 57 - "_immagine"
Cohesion: 0.26
Nodes (10): _distingue_maiuscole(), _exdark(), _immagine(), _riga_bbgt(), test_boxes_from_bbgt(), test_exdark_classe_non_mappata_e_riquadro_fuori(), test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(), test_exdark_file_mancanti() (+2 more)

### Community 59 - "test_estrai_metriche.py"
Cohesion: 0.40
Nodes (7): _repo(), _script(), test_copia_gia_archiviata_non_si_riscrive(), test_file_mancante_ferma_lo_script(), test_file_non_valido_ferma_lo_script(), test_file_ripetuto_nel_registro_compare_una_volta(), test_tiene_solo_run_e_metriche_e_scrive_l_archivio()

### Community 60 - "test_report.py"
Cohesion: 0.17
Nodes (8): scrivi_serie(), serie(), test_comando_report_senza_esecuzioni_del_piano(), test_curve_di_due_dataset_non_si_sovrascrivono(), test_director_costruisce_tabelle_curve_e_fonti(), test_generate_usa_i_file_delle_metriche_se_manca_il_completo(), test_latex_protegge_i_caratteri_speciali(), test_report_con_fine_riga_lf_su_ogni_sistema()

### Community 61 - "importlib_util"
Cohesion: 0.36
Nodes (4): _script(), test_cella_con_e_senza_riferimento(), test_tabelle_della_relazione_uguali_a_quelle_generate(), test_variazione_negativa_quando_la_rete_peggiora()

### Community 63 - "test_tabelle_validazione.py"
Cohesion: 0.46
Nodes (6): _record(), _script(), test_cartella_vuota(), test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero(), test_indice_ignora_i_valori_e_rifiuta_confronti_incoerenti(), test_tabelle_complete_su_una_cartella()

### Community 66 - "TorchvisionDetector"
Cohesion: 0.14
Nodes (3): build_model(), coco_categories(), TorchvisionDetector

### Community 67 - "report.py"
Cohesion: 0.18
Nodes (3): _fmt(), ReportDirector, _slug()

### Community 69 - "test_download_interrotto_non_lascia_il_file_finale"
Cohesion: 0.22
Nodes (3): download(), test_download_interrotto_non_lascia_il_file_finale(), test_download_rinomina_solo_a_file_completo()

### Community 71 - "pytest"
Cohesion: 0.08
Nodes (21): test_ambiente(), test_acdc_base_name(), test_bdd100k_cartelle_mancanti(), test_load_image_mancante(), cmap(), _scrivi(), test_classe_non_mappata_errore_esplicito(), test_from_directory_cartella_mancante() (+13 more)

### Community 73 - "numpy"
Cohesion: 0.25
Nodes (7): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), test_group_boxes_from_instance_ids(), bus(), immagine(), test_detection_accetta_ndarray_e_riquadro_degenere(), test_sample_valido()

### Community 79 - "records.py"
Cohesion: 0.11
Nodes (11): SchemaValidationError, _check_keys(), _is_int(), _is_number(), normalize_perturbations(), _require_finite(), _require_text(), RunMetadata (+3 more)

### Community 89 - "json"
Cohesion: 0.21
Nodes (10): _riga(), D(), _riga(), _script(), test_errori_espliciti(), test_falso_positivo_nella_regione_folla_ignorato(), test_file_dei_risultati_coerente(), test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla() (+2 more)

## Knowledge Gaps
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `ClassMap` to `PluginRegistry`, `TorchvisionDetector`, `.__init__`, `.from_directory`, `.to_common`, `adapters/__init__.py`, `CityscapesFormatAdapter`, `commands.py`, `pytest`, `.from_file`, `CocoAdapter`, `DetectorAdapter`, `YoloFormatAdapter`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ClassMap` (e.g. with `Bdd100kAdapter` and `.__init__()`) actually correct?**
  _`ClassMap` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_costi.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05333333333333334 - nodes in this community are weakly interconnected._
- **Why does `DetectorAdapter` connect `DetectorAdapter` to `PluginRegistry`, `TorchvisionDetector`, `.from_directory`, `test_detectors.py`, `ClassMap`, `DatasetRegistry`, `test_pipeline_commands.py`, `pipeline.py`, `.run`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `cityscapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `ResultSet` to `report.py`, `validation.py`, `calibration.py`, `records.py`, `jsonl.py`, `MetricResult`, `test_validation.py`, `metrics/__init__.py`, `.run`, `test_report.py`, `Path`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `.from_directory` be split into smaller, more focused modules?**
  _Cohesion score 0.10098522167487685 - nodes in this community are weakly interconnected._