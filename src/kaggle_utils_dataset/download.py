#  ========================================================================
#  Project:
#  - Automated workflow for dataset discovery and downloading
#    in ML/DL and data analysis projects
#
#  Module:
#  - kaggle_utils_package
#
#  File: download
#
#  Purpose:
#  - Download and unzip a Kaggle dataset for ML/DL and data analysis workflows.
#
#  Scope:
#  - Includes: Downloading and extracting datasets into KAGGLE_INPUT_DIR.
#  - Excludes: Dataset validation, preprocessing, and model training.
#
#  Notes:
#  - Uses Kaggle CLI and requires an authenticated Kaggle environment (API token configured).
#  - Dataset reference format: "{owner}/{dataset}".
#  - Not intended for Kaggle Notebook environments; attach datasets via the UI (Add Data).
#
#  Author: Nobrain711
#  Created: 2026-02-11
#
#  Updated:
#  - 2026-02-11: initial version (beta 0.1.0)
#  - 2026-03-27: subprocess delete and kaggle add(beta 0.1.0)
#  ========================================================================
import os
import kaggle
from typing import Dict, List

from .config import KAGGLE_INPUT_DIR


def download(owner: str, dataset: str) -> Dict[str, List[str]]:
    """
    Download and unzip a Kaggle dataset into the datasets folder.

    :param owner: Kaggle dataset owner
    :param dataset: Kaggle dataset slug
    :return:
        {
            target_dir: [filename1, filename2, ...],
        } if download succeeded

        RuntimeError -> failed method function
    """

    if os.path.exists("/kaggle_utils_package/input"):
        """
        Prevent execution inside Kaggle Notebook environment
        (Datasets must be attached via the Kaggle UI instead)
        """
        raise RuntimeError(
            "Kaggle NoteBook environment detected."
            "Dataset must be attached via kaggle_utils_package UI (Add Data)."
        )

    # Ensure dataset root directory exists before download
    os.makedirs(KAGGLE_INPUT_DIR, exist_ok=True)

    # Build Kaggle dataset reference in the required format: "owner/dataset"
    ref = f"{owner}/{dataset}"

    # Define target directory for dataset storage
    target_dir = os.path.join(KAGGLE_INPUT_DIR, dataset)

    # Ensure dataset-specific directory exists before download
    os.makedirs(target_dir, exist_ok=True)

    try:
        # Explicitly authenticates using kaggle.json.
        # Although authentication is attempted automatically at import time,
        # calling this explicitly ensures that an authentication failure raises
        # an exception here — making it easy to distinguish auth failures
        # from download failures.
        kaggle.api.authenticate()

    except Exception as e:
        raise RuntimeError(
            "Kaggle authentication failed. "
            "Ensure kaggle.json exists at ~/.kaggle/kaggle.json."
        ) from e

    try:
        # Performs the download and extraction purely via a Python function call —
        # no subprocess or CLI involved.
        # Equivalent to: "kaggle datasets download -d REF -p PATH --unzip"
        kaggle.api.dataset_download_files(
            dataset=ref,
            path=target_dir,
            unzip=True,  # Automatically extract archive after download
            quiet=False,  # Print download progress to the terminal
        )

    except Exception as e:
        raise RuntimeError(
            f"Kaggle download failed for '{ref}'. "
            "Check that the owner/dataset slug is correct and you have access."
        ) from e

    # Collect the list of downloaded files.
    # os.walk recursively traverses all subdirectories under target_dir.
    result: Dict[str, List[str]] = {}
    for dirpath, _, filenames in os.walk(target_dir):
        if filenames:
            result[dirpath] = filenames

    # Even if the download appeared to succeed, treat an empty result
    # as an invalid state — no files means something went wrong silently.
    if not result:
        raise RuntimeError(
            "Download appeared to succeed but no files were found after extraction. "
            f"Check the target directory: {target_dir}"
        )

    return result
