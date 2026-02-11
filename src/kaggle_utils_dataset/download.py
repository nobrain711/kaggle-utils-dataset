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
#  ========================================================================
import os
import subprocess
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
        # Delegates dataset retrieval to Kaggle CLI.
        # This assumes that Kaggle API credentials are properly configured.
        # -d: dataset reference
        # -p: download path
        # --unzip: automatically extract after download
        subprocess.run(
            [
                "kaggle", 'datasets', 'download',
                "-d", ref,
                "-p", target_dir,
                "--unzip"
            ],
            check=True,
        )

        # Build return structure (same format as check function)
        result: Dict[str, List[str]] = {}
        for dirname, _, filenames in os.walk(target_dir):
            if filenames:
                result[dirname] = filenames

        # If the download command succeeded but no files were extracted,
        # treat it as an invalid dataset state and raise an error.
        if not result:
            raise RuntimeError(
                "Download succeeded but no files were found after extraction."
            )

        # return for dataset path and filename
        return result

    except subprocess.CalledProcessError as e:
        """
        Raised when Kaggle CLI returns a non-zero exit code
        (e.g., dataset not found, invalid credentials, or network issues)
        Re-raise as RuntimeError to abstract subprocess-specific details.
        """
        raise RuntimeError(
            "Kaggle download failed. Check owner/dataset or credentials."
        ) from e
