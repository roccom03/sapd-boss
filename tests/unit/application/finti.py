"""Componenti finti per provare il livello applicativo senza dati né pesi veri."""

from pathlib import Path

import numpy as np

from boss_bench.application import Components, DatasetRegistry, DetectorRegistry
from boss_bench.data import ClassMap
from boss_bench.data.adapters import DatasetAdapter
from boss_bench.domain.detectors import DetectorAdapter
from boss_bench.schema import GROUND_TRUTH_SCORE, Detection, MetricResult, Sample

RADICE = Path(__file__).resolve().parents[3]
CMAP = ClassMap({"finto": {"gatto": "cat", "cane": "dog"}})


class DatasetFinto(DatasetAdapter):
    """``n`` immagini 16x24 con contenuto fisso e un gatto ciascuna."""

    def __init__(self, *, class_map, n=3, max_images=None):
        super().__init__(name="finto", version="v1", license="nessuna", class_map=class_map)
        self.n = min(n, max_images) if max_images else n

    def samples(self):
        for i in range(self.n):
            immagine = np.full((16, 24, 3), 40 * i, dtype=np.uint8)
            gt = [Detection(box=(1, 1, 5, 5), label="cat", score=GROUND_TRUTH_SCORE)]
            yield Sample(image_id=f"img{i}", image=immagine, ground_truth=gt)


class ReteFinta(DetectorAdapter):
    """Il punteggio del gatto è la luminosità media: le perturbazioni cambiano l'uscita."""

    def __init__(self, network="finta", **kwargs):
        super().__init__(network=network, network_version="v0", class_source="finto", **kwargs)

    def _raw_predict(self, image):
        return [((0.0, 0.0, 8.0, 8.0), "gatto", float(image.mean()) / 255.0)]

    def _describe(self):
        return {"input_resolution": "nativa", "runtime": "NumPy", "preprocessing": "nessuno", "postprocessing": "nessuno"}


class ReteFintaMisurata(ReteFinta):
    """Come :class:`ReteFinta`, ma dichiara lo stadio ``model`` come le reti vere (RNF10)."""

    def _raw_predict(self, image):
        with self._stage("model"):
            return super()._raw_predict(image)


class Rumore:
    """Perturbazione finta: aggiunge rumore casuale proporzionale all'intensità."""

    def __init__(self, specs):
        self.specs = specs

    def apply(self, image, rng):
        forza = sum(s["severity"] for s in self.specs) * 10
        rumore = rng.integers(0, forza + 1, size=image.shape)
        return np.clip(image.astype(int) + rumore, 0, 255).astype(np.uint8)


class RegistroPerturbazioni:
    def __init__(self):
        self.chiamate = []

    def build(self, specs, seed):
        self.chiamate.append((specs, seed))
        return Rumore(specs)


class Conteggio:
    name, library = "conteggio", "finta"

    def compute(self, predictions, ground_truth):
        return MetricResult("conteggio", "finta", float(sum(len(p) for p in predictions)))


class RegistroMetriche:
    def create(self, name):
        if name != "conteggio":
            raise KeyError(name)
        return Conteggio()


class EvaluatorFinto:
    def __init__(self, metrics):
        self.metrics = metrics

    def evaluate(self, predictions, ground_truth):
        assert len(predictions) == len(ground_truth)
        return [m.compute(predictions, ground_truth) for m in self.metrics]


def componenti(perturbazioni=True, metriche=True) -> Components:
    """Registri con il dataset ``finto`` e la rete ``finta`` registrati da fuori (RNF4)."""
    datasets = DatasetRegistry({"finto": {"adapter": "finto", "n": 3}}, CMAP, RADICE)
    datasets.adapters.register("finto", DatasetFinto)
    reti = DetectorRegistry(
        {
            "finta": {"library": "finta", "file": "nessuno", "sha256": "0"},
            "finta_misurata": {"library": "finta_misurata", "file": "nessuno", "sha256": "0"},
        },
        CMAP,
        RADICE,
    )
    reti.libraries.register("finta", lambda name, entry, path, cmap, device: ReteFinta(network=name, class_map=cmap, device=device))
    reti.libraries.register(
        "finta_misurata",
        lambda name, entry, path, cmap, device: ReteFintaMisurata(network=name, class_map=cmap, device=device),
    )
    return Components(
        datasets=datasets,
        detectors=reti,
        perturbations=RegistroPerturbazioni() if perturbazioni else None,
        metrics=RegistroMetriche() if metriche else None,
        evaluator_factory=EvaluatorFinto if metriche else None,
    )


def yaml_esperimento(cartella: Path, uscita: Path, **sostituzioni) -> Path:
    """Scrive un file di esperimenti con il dataset e la rete finti."""
    import yaml

    dati = {
        "seed": 7,
        "networks": ["finta"],
        "datasets": ["finto"],
        "metrics": ["conteggio"],
        "perturbations": [{"name": "rumore", "severities": [1, 3]}],
        "output_dir": str(uscita),
    }
    dati.update(sostituzioni)
    percorso = cartella / "esperimento.yaml"
    percorso.write_text(yaml.safe_dump(dati), encoding="utf-8")
    return percorso
