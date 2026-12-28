"""Lightweight experiment tracker."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


@dataclass
class Run:
    run_id: str
    name: str
    started_at: str
    params: Dict[str, Any] = field(default_factory=dict)
    metrics: Dict[str, float] = field(default_factory=dict)
    tags: Dict[str, str] = field(default_factory=dict)
    finished_at: Optional[str] = None


class ExperimentTracker:
    """
    Minimal file-based experiment tracker.

    Layout:
        root/
          <experiment_name>/
            <run_id>.json
    """

    def __init__(self, root: str | Path = ".experiments") -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self._active: Optional[Run] = None

    def start_run(
        self,
        name: str,
        params: Optional[Dict[str, Any]] = None,
        tags: Optional[Dict[str, str]] = None,
    ) -> Run:
        run_id = datetime.utcnow().strftime("%Y%m%dT%H%M%S%f")
        run = Run(
            run_id=run_id,
            name=name,
            started_at=datetime.utcnow().isoformat() + "Z",
            params=params or {},
            tags=tags or {},
        )
        self._active = run
        return run

    def log_metric(self, key: str, value: float) -> None:
        if self._active is None:
            raise RuntimeError("No active run")
        self._active.metrics[key] = float(value)

    def log_metrics(self, metrics: Dict[str, float]) -> None:
        for k, v in metrics.items():
            self.log_metric(k, v)

    def end_run(self) -> Run:
        if self._active is None:
            raise RuntimeError("No active run")
        self._active.finished_at = datetime.utcnow().isoformat() + "Z"
        exp_dir = self.root / self._active.name
        exp_dir.mkdir(parents=True, exist_ok=True)
        path = exp_dir / f"{self._active.run_id}.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(asdict(self._active), f, indent=2)
        run = self._active
        self._active = None
        return run

    def list_runs(self, name: str) -> List[Run]:
        exp_dir = self.root / name
        if not exp_dir.exists():
            return []
        runs = []
        for p in sorted(exp_dir.glob("*.json")):
            with open(p, encoding="utf-8") as f:
                runs.append(Run(**json.load(f)))
        return runs
