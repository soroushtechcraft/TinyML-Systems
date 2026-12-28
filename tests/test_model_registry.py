import tempfile
from pathlib import Path

from tinyml.model_registry import ModelRegistry


def test_register_and_load() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        reg = ModelRegistry(tmp)
        model = {"weights": [1.0, 2.0]}
        meta = reg.register("demo", model, metrics={"auc": 0.91}, tags={"stage": "prod"})
        assert meta.version == 1
        assert meta.metrics["auc"] == 0.91

        loaded = reg.load("demo")
        assert loaded == model

        meta2 = reg.register("demo", {"weights": [3.0]})
        assert meta2.version == 2
        assert reg.load("demo", version=1) == model
