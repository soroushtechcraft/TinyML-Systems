"""Minimal online inference service."""
from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional

import numpy as np


class InferenceService:
    """
    Thin wrapper that loads a model and applies optional preprocessing
    before prediction.

    Parameters
    ----------
    model : any object with a ``predict`` method
    preprocess : optional callable that transforms raw input → model input
    """

    def __init__(
        self,
        model: Any,
        preprocess: Optional[Callable[[Any], Any]] = None,
    ) -> None:
        if not hasattr(model, "predict"):
            raise TypeError("model must have a predict method")
        self.model = model
        self.preprocess = preprocess or (lambda x: x)
        self._call_count = 0

    def predict(self, raw_input: Any) -> Any:
        features = self.preprocess(raw_input)
        result = self.model.predict(features)
        self._call_count += 1
        return result

    def predict_batch(self, raw_inputs: List[Any]) -> List[Any]:
        return [self.predict(item) for item in raw_inputs]

    @property
    def call_count(self) -> int:
        return self._call_count
