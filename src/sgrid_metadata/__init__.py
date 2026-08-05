"""Copyright (c) 2026 Nick Hodgskin. All rights reserved.

sgrid-metadata: SGRID metadata tooling.
"""

from __future__ import annotations

from ._version import version as __version__


from .accessor import SgridAccessor
from .core import (
    FaceNodePadding,
    Padding,
    SGrid2DMetadata,
    SGrid3DMetadata,
    _attach_sgrid_metadata,
    dump_mappings,
    get_n_faces,
    get_n_nodes,
    load_mappings,
)

__all__ = [
    "FaceNodePadding",
    "Padding",
    "SGrid2DMetadata",
    "SGrid3DMetadata",
    "SgridAccessor",
    "_attach_sgrid_metadata",
    "dump_mappings",
    "get_n_faces",
    "get_n_nodes",
    "load_mappings",
    "__version__",
]
