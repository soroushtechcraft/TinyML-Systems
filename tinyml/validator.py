"""Simple data schema and drift validator."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd


@dataclass
class ColumnSchema:
    name: str
    dtype: str  # "float", "int", "str"
    nullable: bool = False
    min_value: Optional[float] = None
    max_value: Optional[float] = None


@dataclass
class ValidationResult:
    ok: bool
    errors: List[str] = field(default_factory=list)


class DataValidator:
    """
    Validate a DataFrame against a declared schema and optionally
    check simple distribution drift against a reference set.
    """

    def __init__(self, schema: List[ColumnSchema]) -> None:
        self.schema = {c.name: c for c in schema}

    def validate(self, df: pd.DataFrame) -> ValidationResult:
        errors: List[str] = []
        for name, col in self.schema.items():
            if name not in df.columns:
                errors.append(f"missing column: {name}")
                continue
            series = df[name]
            if not col.nullable and series.isna().any():
                errors.append(f"nulls found in non-nullable column: {name}")
            if col.dtype == "float" and not np.issubdtype(series.dropna().dtype, np.floating):
                # allow int promoted to float
                if not np.issubdtype(series.dropna().dtype, np.number):
                    errors.append(f"column {name} expected float-compatible")
            if col.min_value is not None and (series.dropna() < col.min_value).any():
                errors.append(f"column {name} has values below min={col.min_value}")
            if col.max_value is not None and (series.dropna() > col.max_value).any():
                errors.append(f"column {name} has values above max={col.max_value}")
        return ValidationResult(ok=len(errors) == 0, errors=errors)

    def check_drift(
        self,
        reference: pd.DataFrame,
        current: pd.DataFrame,
        threshold: float = 0.2,
    ) -> ValidationResult:
        """
        Very simple mean-shift drift detector for numeric columns.
        Flags a column when relative mean change exceeds ``threshold``.
        """
        errors: List[str] = []
        for name, col in self.schema.items():
            if col.dtype not in ("float", "int"):
                continue
            if name not in reference.columns or name not in current.columns:
                continue
            ref_mean = reference[name].mean()
            cur_mean = current[name].mean()
            if ref_mean == 0:
                continue
            rel = abs(cur_mean - ref_mean) / abs(ref_mean)
            if rel > threshold:
                errors.append(f"drift detected in {name}: relative change={rel:.3f}")
        return ValidationResult(ok=len(errors) == 0, errors=errors)
