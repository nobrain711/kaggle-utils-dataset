# ========================================================================
# Project:
#  - Automated workflow for dataset discovery and downloading
#    in ML/DL and data analysis projects
#
# Module:
# - kaggle_utils_dataset (package entry point)
#
# File: __init__.py
#
# Purpose:
# - Public API exposure for kaggle_utils_dataset package.
#   Provides top-level access to core utility functions.
#
# Scope:
# - Include: Re-export core functions (check, download)
# - Exclude: Internal implementation details
#
# Notes:
# - This file defines the public interface of the package.
# - Only functions listed in __all__ are considered stable API.
#
# Author: Nobrain711
# Created: 2026-02-11
#
# Updated:
# - 2026-02-11: Initial API exposure
# ========================================================================

from .check import check
from .download import download

__all__ = ["check", "download"]
