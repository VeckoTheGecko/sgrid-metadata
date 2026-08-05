from __future__ import annotations

import importlib.metadata

import sgrid_metadata as m


def test_version() -> None:
    assert importlib.metadata.version("sgrid_metadata") == m.__version__
