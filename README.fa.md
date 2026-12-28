# TinyML-Systems | SoroushTechCraft

![SoroushTechCraft](https://img.shields.io/badge/SOROUSH%20TECH%20CRAFT-Black%20%2F%20Emerald-00E676?style=for-the-badge&labelColor=111111)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**بلوک‌های ساختمانی مینیمال و الهام‌گرفته از سیستم‌های واقعی یادگیری ماشین.**

تمرکز روی جنبهٔ *سیستمی* یادگیری ماشین — زیرساختی که مدل‌ها را در دنیای واقعی قابل‌استفاده می‌کند — با پیاده‌سازی کوچک، آموزشی و خوانا.

**زبان‌ها:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## اجزا

| جزء | توضیح | وضعیت |
|-----|-------|--------|
| Feature Store | بازیابی ویژگی با صحت نقطه‌زمانی | ✅ |
| Model Registry | ذخیره‌سازی نسخه‌بندی‌شده مدل + متادیتا | ✅ |
| Inference Service | پیش‌بینی آنلاین با پیش‌پردازش | ✅ |
| Data Validator | بررسی اسکیما و دریفت پایه | ✅ |
| Experiment Tracker | ثبت سبک اجرای آزمایش | برنامه‌ریزی‌شده |
| Training Pipeline | جریان آموزش تا ثبت مدل | برنامه‌ریزی‌شده |

## اصول طراحی

- وضوح بر پیچیدگی اولویت دارد
- قراردادهای صریح و حالت‌های شکست مشخص
- بدون فریمورک‌های سنگین
- پایتون خالص + چند کتابخانه انتخاب‌شده

## شروع سریع

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
```

## لایسنس

MIT © [SoroushTechCraft](https://github.com/soroushtechcraft)
