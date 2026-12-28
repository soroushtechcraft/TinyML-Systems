# TinyML-Systems | SoroushTechCraft

![SoroushTechCraft](https://img.shields.io/badge/SOROUSH%20TECH%20CRAFT-Black%20%2F%20Emerald-00E676?style=for-the-badge&labelColor=111111)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Minimal, production-inspired ML system building blocks.**

Focus on the *systems* side of machine learning — the infrastructure that makes models useful in the real world — implemented in a small, educational, and readable way.

**Languages:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## Components

| Component | Description | Status |
|-----------|-------------|--------|
| Feature Store | Point-in-time correct feature retrieval | ✅ |
| Model Registry | Versioned model storage + metadata | ✅ |
| Inference Service | Online prediction with preprocessing | ✅ |
| Data Validator | Schema & basic drift checks | ✅ |
| Experiment Tracker | Lightweight run logging | Planned |
| Training Pipeline | Orchestrated train → register flow | Planned |

## Design principles

- Prefer clarity over cleverness
- Explicit contracts and failure modes
- No heavy frameworks (no Kubeflow, no Feast, no MLflow)
- Pure Python + a few well-chosen libraries

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
```

## License

MIT © [SoroushTechCraft](https://github.com/soroushtechcraft)
