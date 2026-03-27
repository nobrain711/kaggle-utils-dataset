#  ========================================================================
#  Project:
#  - Automated workflow for dataset discovery and downloading
#    in ML/DL and data analysis projects
#
#  Module:
#  - kaggle_utils_package (configuration)
#
#  File:
#  - config
#
#  Purpose:
#  - Define base directory constants used across Kaggle-related modules.
#
#  Scope:
#  - Includes: Dataset root directory configuration.
#  - Excludes: Download logic, validation, and file operations.
#
#  Notes:
#  - This value can be overridden in future versions via environment variables.
#  - Default directory: "datasets"
#
#  Author: Nobrain711
#  Created: 2026-02-11
#
#  Updated:
#  - 2026-02-11: initial version (beta 0.1.0)
#  - 2026-03-27: dir name exchange (dataset → data) (beta 0.1.0)
#  ========================================================================
import os

KAGGLE_INPUT_DIR = os.getenv("KAGGLE_INPUT_DIR", "data")
