# TinyML-Systems | SoroushTechCraft

![SoroushTechCraft](https://img.shields.io/badge/SOROUSH%20TECH%20CRAFT-Black%20%2F%20Emerald-00E676?style=for-the-badge&labelColor=111111)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Минимальные строительные блоки ML-систем, вдохновлённые продакшеном.**

Фокус на *системной* стороне машинного обучения — инфраструктуре, которая делает модели полезными в реальном мире — в маленькой, образовательной и читаемой реализации.

**Языки:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## Компоненты

| Компонент | Описание | Статус |
|-----------|----------|--------|
| Feature Store | Корректное извлечение признаков point-in-time | ✅ |
| Model Registry | Версионированное хранение моделей + метаданные | ✅ |
| Inference Service | Онлайн-предсказания с предобработкой | ✅ |
| Data Validator | Проверка схемы и базового дрифта | ✅ |
| Experiment Tracker | Лёгкое логирование запусков | Планируется |
| Training Pipeline | Оркестрация train → register | Планируется |

## Принципы дизайна

- Ясность важнее хитрости
- Явные контракты и режимы отказа
- Без тяжёлых фреймворков
- Чистый Python + несколько выбранных библиотек

## Быстрый старт

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
```

## Лицензия

MIT © [SoroushTechCraft](https://github.com/soroushtechcraft)
