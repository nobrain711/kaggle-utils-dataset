# kaggle-utils-dataset

[![PyPI version](https://img.shields.io/pypi/v/kaggle-utils-dataset)](https://pypi.org/project/kaggle-utils-dataset/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Status](https://img.shields.io/badge/status-beta-orange)
[![GitHub stars](https://img.shields.io/github/stars/nobrain711/kaggle-utils-dataset?style=social)](https://github.com/nobrain711/kaggle-utils-dataset)

Utilities for checking, downloading, and extracting Kaggle datasets  
for **local ML / DL and data analysis workflows**.

>  PyPI package: `kaggle-utils-dataset`  
>  Python import: `kaggle_utils_package`

---

## Language

- 🇺🇸 [English](docs/en/README.md)
- 🇰🇷 [한국어](docs/kr/README.md)

---

## Overview

This project provides a **minimal, reliable wrapper around the Kaggle CLI**  
to streamline dataset handling in local environments such as:

- Jupyter notebooks
- ML / DL experiments
- Data analysis scripts

It focuses on:
- Simple APIs
- Clear failure behavior
- Zero magic, explicit control

> Kaggle Notebook environments are **not supported**.

---

## Features

- Check whether a Kaggle dataset already exists locally
- Download and unzip datasets via Kaggle CLI
- Lightweight, notebook-friendly API
- Configurable dataset root directory
- Clear error handling strategy

---

## Installation

```bash
pip install kaggle-utils-dataset
```

---

## Quick Start

### Check local dataset

```python
from kaggle_utils_dataset import check

result = check("titanic")

if not result:
    print("Dataset not found or empty.")
else:
    print(result)
```

---

### Download dataset

```python
from kaggle_utils_dataset import download

files = download(owner="competitions", dataset="titanic")
print(files)
```

If the dataset does not exist or the Kaggle CLI fails,  
a `RuntimeError` will be raised.

---

## Project Structure

```text
kaggle-utils-dataset/
├─ .gitignore
├─ LICENSE
├─ pyproject.toml
├─ README.md            
├─ structure.txt          
│
├─ docs/                  
│  ├─ en/
│  │  ├─ README.md        
│  │  ├─ README_PYPI.md   
│  │  └─ architecture.md  
│  │
│  └─ kr/
│     ├─ README.md        
│     └─ architecture.md  
│
└─ src/
   └─ kaggle_utils_dataset/
      ├─ __init__.py
      ├─ config.py        
      ├─ check.py         
      └─ download.py      
```

---

## Design Philosophy

- **Separation of concerns**
- **Minimal external dependencies**
- **Explicit failures over silent behavior**
- Designed for **local experimentation**, not hosted platforms

---

## Documentation

- Wiki: https://github.com/nobrain711/kaggle-utils-dataset/wiki
- Roadmap & Contributing:  
  https://github.com/nobrain711/kaggle-utils-dataset/wiki/Roadmap-&-Contributing
---

## License

Distributed under the MIT License.  
See [LICENSE](LICENSE) for more information.
