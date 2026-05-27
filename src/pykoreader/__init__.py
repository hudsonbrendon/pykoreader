"""pykoreader — KOReader telemetry + Home Assistant command protocol."""

from __future__ import annotations

from . import commands
from .commands import CommandQueue
from .snapshot import Snapshot
from .webhook import parse_payload

__version__ = "0.1.0"

__all__ = ["commands", "CommandQueue", "Snapshot", "parse_payload", "__version__"]
