"""
This module provides convenient access to
`SNT's auto classes <https://javadoc.scijava.org/SNT/index.html?sc/fiji/snt/tracing/auto/package-summary.html>`__.
"""

import logging
import scyjava
from typing import Dict, Any, List

from ...common_module import setup_module_classes

logger = logging.getLogger(__name__)

# =============================================================================
# CLASS LISTS - EDIT THESE FOR YOUR MODULE
# =============================================================================

# Curated classes - always available for direct import
# These are the most commonly used classes that users will import directly
CURATED_CLASSES = [
    "AutoTraceConfig",
    "AutoTracer",
    "BinaryTracer",
    "DiskBackedGWDTTracer",
    "GWDTTracer",
    "GWDTTracerFactory",
    "RootDetector",
    "SomaUtils",
    "SparseGWDTTracer",
    "TuftDetector",
]

# Extended classes - available via get_class() after discovery
# These are less commonly used classes that are loaded on-demand
EXTENDED_CLASSES = [
    "AbstractAutoTracer",
    "AbstractGWDTTracer",
    "AutoTraceTrainer",
    "ComponentReconnector",
    "ImageProbe",
    "OccupancyMask",
    "SavedTipDetection",
    "TipDetectionConfig",
    "TipDetector",
    "TipFinder",
    "TipTrainingPaths",
]

# =============================================================================
# MODULE SETUP - USUALLY NO CHANGES NEEDED
# =============================================================================

# Setup common module functionality
_module_funcs = setup_module_classes(
    package_name="sc.fiji.snt.tracing.auto",  # Edit this: e.g., "sc.fiji.snt.analysis.morphology"
    curated_classes=CURATED_CLASSES,
    extended_classes=EXTENDED_CLASSES,
    globals_dict=globals(),
    # Optional parameters (uncomment and modify if needed):
    # discovery_packages=["sc.fiji.snt", "sc.fiji.snt.util"],  # Search multiple packages
    # include_interfaces=True,  # Include Java interfaces (useful for tracing modules)
)

# Import functions into module namespace
get_available_classes = _module_funcs['get_available_classes']
get_class = _module_funcs['get_class']
list_classes = _module_funcs['list_classes']
get_curated_classes = _module_funcs['get_curated_classes']
get_extended_classes = _module_funcs['get_extended_classes']

# Create module-level __getattr__ and __dir__
__getattr__ = _module_funcs['create_getattr']('pysnt.tracing.auto')  # Edit this: e.g., 'pysnt.analysis.morphology'
__dir__ = _module_funcs['create_dir']()

# =============================================================================
# MODULE EXPORTS - EDIT IF YOU HAVE SUBMODULES
# =============================================================================

# Static __all__ with curated classes always available
# This ensures IDEs know these symbols are available for import
__all__ = [
    # Functions (standard for all modules)
    "get_available_classes",
    "get_class", 
    "list_classes",
    "get_curated_classes",
    "get_extended_classes",
    # Constants (standard for all modules)
    "CURATED_CLASSES",
    "EXTENDED_CLASSES",
    # Curated classes (automatically available via dynamic placeholders)
] + CURATED_CLASSES

# =============================================================================
# SUBMODULE IMPORTS - ADD IF YOUR MODULE HAS SUBMODULES
# =============================================================================

# Uncomment and modify if your module has submodules:
# from . import submodule1, submodule2
# 
# # Update __getattr__ to handle submodules:
# __getattr__ = _module_funcs['create_getattr']('pysnt.tracing.auto', submodules=['submodule1', 'submodule2'])
