# Graph Report - sapd-boss  (2026-12-17)

## Corpus Check
- Corpus is ~16,910 words - fits in a single context window. You may not need a graph.

## Summary
- 511 nodes · 1169 edges · 30 communities (14 shown, 16 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 39 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Codice di records, result_set
- Codice di cityscapes, yolo
- Codice di validation, jsonl
- Codice di base, ultralytics_detector
- Codice di torchvision_detector, coco
- Codice di test_adapters
- Codice di test_class_map, class_map
- Codice di test_validation, test_detectors
- Codice di test_detectors
- Codice di test_result_set, conftest
- Codice di test_detectors, test_adapters
- Codice di test_records, records
- Codice di test_detectors
- Codice di test_detectors
- Codice di test_detectors

## God Nodes (most connected - your core abstractions)
1. `ClassMap` - 47 edges
2. `SchemaValidationError` - 45 edges
3. `ResultSet` - 27 edges
4. `DetectorAdapter` - 17 edges
5. `DatasetAdapter` - 16 edges
6. `Detection` - 15 edges
7. `Sample` - 15 edges
8. `ReteFinta` - 15 edges
9. `load_image()` - 14 edges
10. `RunMetadata` - 14 edges

## Surprising Connections (you probably didn't know these)
- `cmap()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/data/test_class_map.py → src/boss_bench/data/class_map.py
- `_carica()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/data/class_map.py
- `cmap()` --references--> `ClassMap`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/data/class_map.py
- `_carica()` --references--> `DetectorAdapter`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/domain/detectors/base.py
- `ReteFinta` --inherits--> `DetectorAdapter`  [EXTRACTED]
  tests/unit/domain/test_detectors.py → src/boss_bench/domain/detectors/base.py

## Import Cycles
- None detected.

## Communities (30 total, 16 thin omitted)

### Community 0 - "Codice di records, result_set"
Cohesion: 0.05
Nodes (19): SchemaValidationError, _check_keys(), condition_label(), Detection, _is_int(), _is_number(), MetricResult, normalize_perturbations() (+11 more)

### Community 1 - "Codice di cityscapes, yolo"
Cohesion: 0.06
Nodes (10): DatasetAdapter, load_image(), Bdd100kAdapter, boxes_from_bdd_label(), boxes_from_instance_ids(), CityscapesFormatAdapter, FoggyCityscapesAdapter, HomeObjectsAdapter (+2 more)

### Community 2 - "Codice di validation, jsonl"
Cohesion: 0.07
Nodes (20): dumps_record(), iter_records(), _no_duplicate_keys(), _reject_constant(), write_records(), checked(), _check_finite(), _field_path() (+12 more)

### Community 3 - "Codice di base, ultralytics_detector"
Cohesion: 0.07
Nodes (7): check_image(), check_weights(), DetectorAdapter, sha256_of(), WeightsError, coco_categories(), UltralyticsDetector

### Community 4 - "Codice di torchvision_detector, coco"
Cohesion: 0.06
Nodes (9): _check_values(), CocoAdapter, ClassMap, build_model(), TorchvisionDetector, cmap_bdd(), cmap_cityscapes(), cmap_coco() (+1 more)

### Community 5 - "Codice di test_adapters"
Cohesion: 0.09
Nodes (41): _adattatore_coco(), _adattatore_yolo(), _bdd(), _bdd_etichetta(), _cityscapes(), _coco(), _immagine(), test_bdd100k_argomenti_non_validi() (+33 more)

### Community 6 - "Codice di test_class_map, class_map"
Cohesion: 0.07
Nodes (17): UnmappedClassError, test_bdd100k_etichette_vere(), test_homeobjects_vero(), test_tabella_bdd100k_copre_le_categorie_con_riquadro(), test_tabella_cityscapes_copre_le_istanze(), test_tabella_homeobjects_copre_tutte_le_classi(), cmap(), _scrivi() (+9 more)

### Community 7 - "Codice di test_validation, test_detectors"
Cohesion: 0.17
Nodes (14): test_check_weights(), _metti(), _modifica(), _scrivi(), test_errori_di_sintassi(), test_file_mancante(), test_file_non_valido_indica_riga_e_campo(), test_file_vuoto() (+6 more)

### Community 8 - "Codice di test_detectors"
Cohesion: 0.15
Nodes (12): ReteFinta, test_metadata_e_riscaldamento(), test_metadata_incompleti_errore(), test_parametri_non_validi(), test_predict_classe_non_mappata_interrompe(), test_predict_converte_filtra_e_ordina(), test_predict_immagine_non_valida(), test_predict_riquadro_non_valido_interrompe() (+4 more)

### Community 9 - "Codice di test_result_set, conftest"
Cohesion: 0.13
Nodes (12): meta(), metadati(), righe_esempio(), test_run_metadata_non_valido(), _insieme(), test_add_prediction_argomenti_non_validi(), test_curves_con_punto_pulito_e_senza_composizioni(), test_duplicati_rifiutati() (+4 more)

### Community 10 - "Codice di test_detectors, test_adapters"
Cohesion: 0.17
Nodes (13): test_boxes_from_instance_ids(), test_boxes_from_instance_ids_errori(), bus(), cmap(), immagine(), _risultato_yolo(), test_ultralytics_conversione_e_bgr(), test_ultralytics_indice_senza_nome() (+5 more)

### Community 11 - "Codice di test_records, records"
Cohesion: 0.22
Nodes (6): test_detection_from_dict_campi_mancanti_o_in_piu(), test_detection_non_valida(), test_detection_valida_e_andata_ritorno(), test_metric_result_non_valido(), test_normalize_perturbations_non_valide(), test_sample_non_valido()

### Community 12 - "Codice di test_detectors"
Cohesion: 0.25
Nodes (6): ModelloTorchvisionFinto, test_torchvision_architettura_non_supportata(), test_torchvision_conversione(), test_torchvision_indice_fuori_dalle_categorie(), _torchvision_finto(), _uscita()

### Community 13 - "Codice di test_detectors"
Cohesion: 0.50
Nodes (3): _carica(), test_pesi_veri_trovano_autobus_e_persone(), test_ultralytics_uguale_alla_lettura_del_file()

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ClassMap` connect `Codice di torchvision_detector, coco` to `Codice di cityscapes, yolo`, `Codice di base, ultralytics_detector`, `Codice di test_class_map, class_map`, `Codice di test_detectors, test_adapters`, `Codice di test_detectors`?**
  _High betweenness centrality (0.157) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ClassMap` (e.g. with `DatasetAdapter` and `Bdd100kAdapter`) actually correct?**
  _`ClassMap` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di records, result_set` be split into smaller, more focused modules?**
  _Cohesion score 0.052393857271906055 - nodes in this community are weakly interconnected._
- **Why does `SchemaValidationError` connect `Codice di records, result_set` to `Codice di cityscapes, yolo`, `Codice di validation, jsonl`, `Codice di base, ultralytics_detector`, `Codice di torchvision_detector, coco`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SchemaValidationError` (e.g. with `write_records()` and `Detection`) actually correct?**
  _`SchemaValidationError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Codice di cityscapes, yolo` be split into smaller, more focused modules?**
  _Cohesion score 0.06153846153846154 - nodes in this community are weakly interconnected._
- **Why does `ResultSet` connect `Codice di records, result_set` to `Codice di cityscapes, yolo`, `Codice di validation, jsonl`, `Codice di test_result_set, conftest`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._