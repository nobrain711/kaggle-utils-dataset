#  ========================================================================
#  Project:
#  - Automated workflow for dataset discovery and downloading
#    in ML/DL and data analysis projects
#
#  Module:
#  - kaggle_utils_package
#
#  File: check
#
#  Purpose:
#  - Provide reusable utilities for managing Kaggle datasets
#    within ML/DL and data analysis workflows.
#
#  Scope:
#  - Includes: Dataset existence checks and automated download handling.
#  - Excludes: Data preprocessing, validation, modeling, and training logic.
#
#  Notes:
#  - Requires Kaggle CLI with valid API credentials (kaggle_utils_package.json).
#  - Designed for local and notebook environments (excluding Kaggle Notebook runtime).
#  - Base dataset directory defaults to "datasets" and may be overridden
#    via environment variables in future versions.
#
#  Author: Nobrain711
#  Created: 2026-02-11
#
#  Updated:
#  - 2026-02-11: initial version (beta0.1.0)
#  ========================================================================

import os
from typing import Dict, List

from .config import KAGGLE_INPUT_DIR


def check(dataset: str) -> Dict[str, List[str]]:
    """
    Check whether the dataset exists and contains at least one file

    :param dataset: Kaggle dataset name (slug)
    :return:
        0 if dataset does not exist or has no files
        {
            target_dir: [filename1, filename2, ...],
        } if dataset exists
    """
    dataset_dir = os.path.join(KAGGLE_INPUT_DIR, dataset)

    if not os.path.exists(dataset_dir):
        return {}

    # return var
    result: Dict[str, List[str]] = {}

    for dirname, _, filenames in os.walk(dataset_dir):
        if filenames:
            result[dirname] = filenames

    return result
