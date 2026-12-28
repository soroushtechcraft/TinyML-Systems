"""Minimal model registry with versioning."""
from __future__ import annotations

import json
import pickle
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


@dataclass
class ModelMeta:
    name: str
    version: int
    created_at: str
    metrics: Dict[str, float] = field(default_factory=dict)
    tags: Dict[str, str] = field(default_factory=dict)
    artifact_path: str = ""


class ModelRegistry:
    """
    Simple file-based model registry.

    Layout:
        root/
          <model_name>/
            v1/
              model.pkl
              meta.json
            v2/
              ...
    """

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def _model_dir(self, name: str) -> Path:
        return self.root / name

    def _next_version(self, name: str) -> int:
        d = self._model_dir(name)
        if not d.exists():
            return 1
        versions = [int(p.name[1:]) for p in d.iterdir() if p.name.startswith("v") and p.name[1:].isdigit()]
        return max(versions, default=0) + 1

    def register(
        self,
        name: str,
        model: Any,
        metrics: Optional[Dict[str, float]] = None,
        tags: Optional[Dict[str, str]] = None,
    ) -> ModelMeta:
        version = self._next_version(name)
        version_dir = self._model_dir(name) / f"v{version}"
        version_dir.mkdir(parents=True)

        artifact = version_dir / "model.pkl"
        with open(artifact, "wb") as f:
            pickle.dump(model, f)

        meta = ModelMeta(
            name=name,
            version=version,
            created_at=datetime.utcnow().isoformat() + "Z",
            metrics=metrics or {},
            tags=tags or {},
            artifact_path=str(artifact),
        )
        with open(version_dir / "meta.json", "w", encoding="utf-8") as f:
            json.dump(asdict(meta), f, indent=2)

        return meta

    def load(self, name: str, version: Optional[int] = None) -> Any:
        d = self._model_dir(name)
        if not d.exists():
            raise FileNotFoundError(f"Model '{name}' not found")

        if version is None:
            versions = sorted(
                (int(p.name[1:]) for p in d.iterdir() if p.name.startswith("v") and p.name[1:].isdigit()),
                reverse=True,
            )
            if not versions:
                raise FileNotFoundError(f"No versions for model '{name}'")
            version = versions[0]

        artifact = d / f"v{version}" / "model.pkl"
        if not artifact.exists():
            raise FileNotFoundError(f"Version v{version} of '{name}' not found")
        with open(artifact, "rb") as f:
            return pickle.load(f)

    def list_versions(self, name: str) -> List[ModelMeta]:
        d = self._model_dir(name)
        if not d.exists():
            return []
        result = []
        for p in sorted(d.iterdir()):
            meta_path = p / "meta.json"
            if meta_path.exists():
                with open(meta_path, encoding="utf-8") as f:
                    result.append(ModelMeta(**json.load(f)))
        return result
