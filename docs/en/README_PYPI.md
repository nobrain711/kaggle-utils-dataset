# kaggle-utils-dataset

[![GitHub](https://img.shields.io/badge/GitHub-nobrain711%2Fkaggle--utils--dataset-black)](https://github.com/nobrain711/kaggle-utils-dataset)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/nobrain711/kaggle-utils-dataset/blob/main/LICENSE)
![Status](https://img.shields.io/badge/status-beta-orange)
[![PyPI version](https://img.shields.io/pypi/v/kaggle-utils-dataset)](https://pypi.org/project/kaggle-utils-dataset/)

Utilities for checking, downloading, and extracting Kaggle datasets  
for local ML / DL and data analysis workflows.

This package is designed for **local development environments**  
(Jupyter, scripts, experiments).  
Kaggle Notebook environments are **not supported**.

---

## Features

- Check whether a local Kaggle dataset exists
- Download and unzip datasets via Kaggle CLI
- Lightweight and notebook-friendly API

---

## Requirements

- Python 3.10+
- Kaggle API credentials (`kaggle.json`)

> The `kaggle` package is installed automatically as a dependency.

---

## Installation

```bash
pip install kaggle-utils-dataset
```

---

## Quick Start

### Check Local Dataset

```python
from kaggle_utils import check

result = check("titanic")

if not result:
    print("Dataset not found or empty.")
else:
    print(result)
```

---

### Download Dataset

```python
from kaggle_utils import download

files = download(owner="competitions", dataset="titanic")
print(files)
```

If the dataset does not exist or the Kaggle CLI fails,  
a `RuntimeError` will be raised.

---

## Error Handling

- `check()`  
  - Returns an empty dict `{}` if the dataset is missing
- `download()`  
  - Raises `RuntimeError` if Kaggle CLI execution fails or authentication is invalid

---