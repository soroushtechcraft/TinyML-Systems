import numpy as np

from tinyml.inference import InferenceService


class DummyModel:
    def predict(self, X):
        return np.asarray(X).sum(axis=1)


def test_basic_predict() -> None:
    svc = InferenceService(DummyModel())
    result = svc.predict([[1, 2], [3, 4]])
    assert list(result) == [3, 7]
    assert svc.call_count == 1


def test_preprocess() -> None:
    def prep(x):
        return np.asarray(x) * 2

    svc = InferenceService(DummyModel(), preprocess=prep)
    result = svc.predict([[1, 1]])
    assert list(result) == [4]
