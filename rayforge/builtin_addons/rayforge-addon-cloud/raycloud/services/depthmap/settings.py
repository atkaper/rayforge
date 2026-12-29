"""Conversion settings for the depth map service.

The service serializes these values to an in-memory dict only. The
addon's settings store owns persistence and file names.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

#: The model library defaults to 504 px, which discards the surface
#: detail an engraving needs. 1024 is the measured sweet spot: 1536
#: costs roughly twice the time for no visible gain.
DEFAULT_PROCESS_RES = 1024

MIN_PROCESS_RES = 256
MAX_PROCESS_RES = 1536

#: ``engraving`` is the shaded raster-engraving hybrid; ``ablation`` is
#: the strict depth-only height map for multi-pass material removal.
DEFAULT_MODE = "engraving"
MODES = ("engraving", "ablation")


@dataclass
class DepthMapSettings:
    process_res: int = DEFAULT_PROCESS_RES
    enhance: bool = False
    invert: bool = False
    clip_limit: float = 2.0
    mode: str = DEFAULT_MODE

    def __post_init__(self) -> None:
        self.process_res = max(
            MIN_PROCESS_RES, min(MAX_PROCESS_RES, int(self.process_res))
        )
        self.enhance = bool(self.enhance)
        self.invert = bool(self.invert)
        self.clip_limit = float(self.clip_limit)
        if self.mode not in MODES:
            self.mode = DEFAULT_MODE

    @classmethod
    def from_dict(cls, data: dict) -> DepthMapSettings:
        known = set(cls.__dataclass_fields__)
        values = {k: v for k, v in (data or {}).items() if k in known}
        return cls(**values)

    @classmethod
    def from_params(cls, params: dict | None) -> DepthMapSettings:
        """Builds settings from one request's conversion options."""
        options = dict(params or {})
        return cls(
            process_res=options.get("process_res", DEFAULT_PROCESS_RES),
            enhance=options.get("enhance", False),
            invert=options.get("invert", False),
            clip_limit=options.get("clip_limit", 2.0),
            mode=options.get("mode", DEFAULT_MODE),
        )

    def to_dict(self) -> dict:
        return asdict(self)
