# flashenscope/__init__.py

from pymmcore_plus import configure_logging

# Turn off pymmcore-plus's log file. On Windows, when more than one Python
# session (e.g. several Jupyter kernels) has pymmcore-plus loaded, the shared
# log file can't be rotated and every log call prints a "--- Logging error ---"
# traceback. Warnings and errors still print to the console.
configure_logging(file=None)

from .core import get_core, reload_core, core
from .functions import initialize, live, takePicture, sequenceAcquisition
from .utils import describeDroppedFrames

__all__ = [
    "core",
    "get_core",
    "reload_core",
    "initialize",
    "live",
    "takePicture",
    "sequenceAcquisition",
    "describeDroppedFrames",
]
