"""Test del Decorator delle perturbazioni (RNF1, RNF4, RNF8)."""
import hashlib

import numpy as np
import pytest

from boss_bench.domain.perturbations import (
    REGISTRY,
    Backlight,
    Darkness,
    Identity,
    MotionBlur,
    PerturbationDecorator,
    PerturbationRegistry,
    Rain,
)

NAMES = ["rain", "fog", "darkness", "backlight", "motion_blur", "gaussian_noise", "jpeg_compression"]


@pytest.fixture
def image():
    rng = np.random.default_rng(123)
    return (rng.random((120, 160, 3)) * 255).astype(np.uint8)


def digest(a):
    return hashlib.sha256(a.tobytes()).hexdigest()


def run(specs, img, seed):
    return REGISTRY.build(specs).apply(img, np.random.default_rng(seed))


def test_registry_has_the_seven_perturbations():
    assert REGISTRY.names() == sorted(NAMES)


def test_identity_returns_unchanged_copy(image):
    out = Identity().apply(image, np.random.default_rng(0))
    assert out is not image and np.array_equal(out, image)


@pytest.mark.parametrize("name", NAMES)
@pytest.mark.parametrize("severity", [1, 5])
def test_shape_dtype_and_change(name, severity, image):
    before = image.copy()
    out = run([{"name": name, "severity": severity}], image, 0)
    assert out.shape == image.shape and out.dtype == np.uint8
    assert not np.array_equal(out, image)
    assert np.array_equal(image, before), "l'ingresso non deve essere modificato"


@pytest.mark.parametrize("name", NAMES)
def test_same_seed_same_image(name, image):
    """RNF1: stesso seme e configurazione, stessa immagine (hash identico)."""
    spec = [{"name": name, "severity": 3}]
    assert digest(run(spec, image, 42)) == digest(run(spec, image, 42))


@pytest.mark.parametrize("name", [n for n in NAMES if n != "jpeg_compression"])
def test_different_seed_different_image(name, image):
    spec = [{"name": name, "severity": 3}]
    assert digest(run(spec, image, 1)) != digest(run(spec, image, 2))


def test_global_numpy_state_untouched(image):
    np.random.seed(7)
    expected = np.random.random()
    np.random.seed(7)
    run([{"name": "fog", "severity": 3}, {"name": "gaussian_noise", "severity": 2}], image, 0)
    assert np.random.random() == expected


def test_composition_rain_then_blur(image):
    """Il registro costruisce MotionBlur(Rain(Identity)) come nel diagramma di sequenza."""
    chain = REGISTRY.build([{"name": "rain", "severity": 3}, {"name": "motion_blur", "severity": 2}])
    assert isinstance(chain, MotionBlur) and chain.severity == 2
    assert isinstance(chain.inner, Rain) and chain.inner.severity == 3
    assert isinstance(chain.inner.inner, Identity)
    manual = MotionBlur(Rain(Identity(), 3), 2).apply(image, np.random.default_rng(5))
    assert np.array_equal(chain.apply(image, np.random.default_rng(5)), manual)
    reversed_ = run([{"name": "motion_blur", "severity": 2}, {"name": "rain", "severity": 3}], image, 5)
    assert not np.array_equal(manual, reversed_)


def test_inner_applied_before_outer(image):
    calls = []

    class Spy(PerturbationDecorator):
        def __init__(self, inner, tag):
            super().__init__(inner, 1)
            self.tag = tag

        def perturb(self, img, rng):
            calls.append(self.tag)
            return img

    Spy(Spy(Identity(), "interna"), "esterna").apply(image, np.random.default_rng(0))
    assert calls == ["interna", "esterna"]


def test_empty_specs_is_clean_reference(image):
    assert isinstance(REGISTRY.build([]), Identity)


@pytest.mark.parametrize("severity", [0, 6, 2.0, True, "3"])
def test_invalid_severity(severity):
    with pytest.raises(ValueError):
        Rain(Identity(), severity)


@pytest.mark.parametrize("name", NAMES)
def test_change_grows_with_severity(name):
    """Ogni perturbazione si allontana di più dall'immagine pulita a ogni livello di intensità."""
    y, x = np.mgrid[0:120, 0:160]
    img = np.stack([x * 1.5, y * 2, (x + y) * 0.9], axis=-1).astype(np.uint8)
    img[30:90, 40:120] = np.random.default_rng(5).integers(0, 255, (60, 80, 3))
    change = [np.abs(run([{"name": name, "severity": s}], img, 0).astype(float) - img).mean() for s in range(1, 6)]
    assert all(a < b for a, b in zip(change, change[1:])), change


def test_darkness_gets_darker_with_severity(image):
    means = [run([{"name": "darkness", "severity": s}], image, 0).mean() for s in range(1, 6)]
    assert means == sorted(means, reverse=True)


def test_backlight_brightest_near_top(image):
    gray = np.full((100, 100, 3), 100, np.uint8)
    out = Backlight(Identity(), 5).apply(gray, np.random.default_rng(0)).astype(float)
    assert out[:30].mean() > out[70:].mean()


def test_wrong_image_rejected():
    with pytest.raises(ValueError):
        Identity().apply(np.zeros((10, 10), np.uint8), np.random.default_rng(0))
    with pytest.raises(ValueError):
        Identity().apply(np.zeros((10, 10, 3), np.float32), np.random.default_rng(0))


def test_registry_errors():
    with pytest.raises(KeyError):
        REGISTRY.build([{"name": "snow", "severity": 1}])
    with pytest.raises(ValueError):
        REGISTRY.build([{"name": "rain"}])
    with pytest.raises(ValueError):
        REGISTRY.register("rain", Rain)
    with pytest.raises(TypeError):
        PerturbationRegistry().register("x", int)


def test_new_perturbation_without_touching_code(image):
    """RNF4: una perturbazione nuova è una classe e una registrazione."""

    class Invert(PerturbationDecorator):
        def perturb(self, img, rng):
            return 255 - img

    reg = PerturbationRegistry()
    reg.register("invert", Invert)
    reg.register("darkness", Darkness)
    out = reg.build([{"name": "invert", "severity": 1}]).apply(image, np.random.default_rng(0))
    assert np.array_equal(out, 255 - image)
