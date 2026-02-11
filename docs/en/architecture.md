🌐 Language

- 🇺🇸 [English](../../docs/en/architecture.md)
- 🇰🇷 [한국어](../../docs/kr/architecture.md)
- [main](../../README.md)

# kaggle-utils-dataset (0.1.0b1)

[![PyPI version](https://img.shields.io/pypi/v/kaggle-utils-dataset)](https://pypi.org/project/kaggle-utils-dataset/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Status](https://img.shields.io/badge/status-beta-orange)
[![GitHub](https://img.shields.io/badge/GitHub-nobrain711%2Fkaggle--utils--dataset-black)](https://github.com/nobrain711/kaggle-utils-dataset)
[![GitHub stars](https://img.shields.io/github/stars/nobrain711/kaggle-utils-dataset?style=social)](https://github.com/nobrain711/kaggle-utils-dataset)

Utilities for checking, downloading, and extracting Kaggle datasets
within ML/DL and data analysis workflows.

---

## Features

* Check whether a dataset directory exists and list contained files
* Download and unzip Kaggle datasets using Kaggle CLI
* Configurable dataset root directory via environment variable
* Lightweight, reusable design for notebook and local workflows

---

## Requirements

* Python 3.10+
* Kaggle API credentials configured (`kaggle.json`)

> The `kaggle` package is installed automatically as a dependency.

### Configure Kaggle API token

1. Go to Kaggle → settings → API → Legacy API Credentials → Create Legacy API Key
2. Move the downloaded `kaggle.json` to:

- macOS / Linux / WSL:

```bash
~/.kaggle/kaggle.json
```

- Windows

```PowerShell
%USERPROFILE%\.kaggle\kaggle.json
```

3. (Unix-like systems only)

```bash
chmod 600 ~/.kaggle/kaggle.json
```

---

## Installation

### pip (Recommended)

#### Install from PyPI

```bash
pip install kaggle-utils-dataset
```

#### Local Install (non-editable)

from project root:

```bash
pip install .
```

#### Local (editable mode – recommended for development)

from project root:

```bash
pip install -e .
```

### uv (Fast Python package manager)

Create and use a virtual environment

From the project root:

```bash
uv venv
```

#### macOS / Linux / WSL:

```bash
source .venv/bin/activate
```

#### Windows (PowerShell):

```PowerShell
.venv\Scripts\Activate.ps1
```

#### Local install (non-editable)

```bash
uv pip install .
```

#### Local (editable mode – recommended for development)

```bash
uv pip install -e .
```

### Configuration

Dataset root directory defaults to:

```text
datasets
```

Override it via environment variable:

#### macOS / Linux:

```bash
export KAGGLE_INPUT_DIR="datasets"
```

Windows (PowerShell):

```PowerShell
setx KAGGLE_INPUT_DIR "datasets"
```

> Note (Windows):   
> `setx` applies to new terminals. Restart your terminal after running it.
---

## Usage

### 1️⃣ Check Local Dataset

```python
from kaggle_utils_package import check

result = check("titanic")

if not result:
    print("Dataset not found or empty.")
else:
    print(result)
```

Example return:

```python
{
    "datasets/titanic": ["train.csv", "test.csv"]
}
```

---

### 2️⃣ Download Dataset

```python
from kaggle_utils_package import download

files = download(owner="heptapod", dataset="titanic")

print(files)
```

If the dataset does not exist or the CLI fails,   
a `RuntimeError` will be raised.

---

## Error Handling

* check() → returns empty dict {} if dataset is missing
* download() → raises RuntimeError on failure
* Kaggle Notebook environments are not supported

---

## Project Structure

```
src/
  kaggle_utils/
    __init__.py
    config.py
    check.py
    download.py
```

---

## Design Philosophy

* Separation of concerns
* Minimal external dependencies
* Clear failure handling strategy
* Designed for local ML experimentation

---

## Roadmap

### beta 0.2.0

* download_if_not_exists() orchestration helper
* Logging support
* Retry mechanism

### beta 0.3.0 (Authentication milestone)

* Credential setup helper (`init` command)
* Automatic kaggle.json detection from Downloads
* Secure installation to `~/.kaggle/`
* Permission handling (Unix-like systems)
* CLI-based authentication validation
* Clear authentication error guidance

### beta 0.4.0

* Enhanced CLI experience
* Configuration management support
* Improved download workflow stability
* Extended retry/backoff strategies
* Expanded test coverage

### 1.0.0

* Stable public API
* Full CLI integration
* Semantic versioning guarantee
* PyPI publication

---

## License

Distributed under the MIT License.
See the  [LICENSE](LICENSE)  for more information.

---
