"""39x39 Engineering Contradiction Matrix Resolver, IFR Compiler, Metis Protocol, MVE & Atlas Linker."""

from .engine import compile_ifr, decode_contradiction, reduce_to_mve, run_metis_protocol, verify_atlas_links
from .matrix_data import CURATED_MATRIX_CELLS, ENGINEERING_39_PARAMETERS, INVENTIVE_40_PRINCIPLES
from .models import (
    AtlasLinkReport,
    ContradictionResolution,
    IfrResult,
    InventivePrinciple,
    MetisProtocolResult,
    MveSliceResult,
    SeparationAxis,
)

__all__ = [
    "CURATED_MATRIX_CELLS",
    "ENGINEERING_39_PARAMETERS",
    "INVENTIVE_40_PRINCIPLES",
    "AtlasLinkReport",
    "ContradictionResolution",
    "IfrResult",
    "InventivePrinciple",
    "MetisProtocolResult",
    "MveSliceResult",
    "SeparationAxis",
    "compile_ifr",
    "decode_contradiction",
    "reduce_to_mve",
    "run_metis_protocol",
    "verify_atlas_links",
]

__version__ = "1.0.2"
