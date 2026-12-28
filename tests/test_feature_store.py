from datetime import datetime, timedelta

import pandas as pd

from tinyml.feature_store import FeatureStore, FeatureView


def test_point_in_time_join() -> None:
    now = datetime(2026, 1, 1, 12, 0, 0)
    data = pd.DataFrame({
        "user_id": [1, 1, 2],
        "event_timestamp": [now - timedelta(days=2), now - timedelta(hours=1), now - timedelta(days=1)],
        "age": [25, 26, 30],
        "score": [0.1, 0.5, 0.9],
    })
    view = FeatureView(name="user_features", entity_key="user_id", features=["age", "score"], data=data)
    store = FeatureStore()
    store.register(view)

    result = store.get_online_features("user_features", entity_ids=[1, 2], timestamp=now)
    assert len(result) == 2
    row1 = result[result["user_id"] == 1].iloc[0]
    assert row1["age"] == 26  # latest before timestamp
    assert row1["score"] == 0.5
