"""Minimal point-in-time feature store."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional

import pandas as pd


@dataclass
class FeatureView:
    name: str
    entity_key: str
    features: List[str]
    data: pd.DataFrame  # must contain entity_key + event_timestamp + features


class FeatureStore:
    """
    Extremely simplified feature store.

    Supports:
    - registering feature views
    - point-in-time correct joins (as-of join)
    """

    def __init__(self) -> None:
        self._views: Dict[str, FeatureView] = {}

    def register(self, view: FeatureView) -> None:
        required = {view.entity_key, "event_timestamp"} | set(view.features)
        missing = required - set(view.data.columns)
        if missing:
            raise ValueError(f"Feature view '{view.name}' missing columns: {missing}")
        self._views[view.name] = view

    def get_online_features(
        self,
        view_name: str,
        entity_ids: List[Any],
        timestamp: Optional[datetime] = None,
    ) -> pd.DataFrame:
        """
        Retrieve the latest features for the given entities
        as of `timestamp` (defaults to now).
        """
        if view_name not in self._views:
            raise KeyError(f"Unknown feature view: {view_name}")
        view = self._views[view_name]
        ts = timestamp or datetime.utcnow()

        df = view.data[view.data["event_timestamp"] <= ts].copy()
        df = df[df[view.entity_key].isin(entity_ids)]

        # keep only the latest row per entity
        df = df.sort_values("event_timestamp").groupby(view.entity_key, as_index=False).last()
        cols = [view.entity_key] + view.features
        return df[cols].reset_index(drop=True)
