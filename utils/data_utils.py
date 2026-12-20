
"""Reusable data utilities for FIRELINE."""

import json
from pathlib import Path

import numpy as np


def ensure_directory(directory):
    Path(directory).mkdir(parents=True, exist_ok=True)


def save_json(data, filepath):
    filepath = Path(filepath)
    ensure_directory(filepath.parent)

    with filepath.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_json(filepath):
    filepath = Path(filepath)

    with filepath.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_numpy(data, filepath):
    filepath = Path(filepath)
    ensure_directory(filepath.parent)
    np.save(filepath, data)


def load_numpy(filepath):
    return np.load(filepath, allow_pickle=False)
