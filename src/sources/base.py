"""Base class for all source extractors."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class DataPoint:
    """A single extracted personality data point."""

    dimension: str
    field_name: str
    value: Any
    confidence: float = 0.5
    source_type: str = ""
    source_ref: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def to_dict(self) -> dict:
        return {
            "dimension": self.dimension,
            "field_name": self.field_name,
            "value": self.value,
            "confidence": self.confidence,
            "source_type": self.source_type,
            "source_ref": self.source_ref,
            "timestamp": self.timestamp,
        }


class Source(ABC):
    """Abstract base class for personality data source extractors.

    Every source handler inherits from this and implements `extract`,
    which takes raw input (URLs, text exports, screenshots) and returns
    a list of DataPoint objects representing personality signals.
    """

    source_type: str = "unknown"

    @abstractmethod
    def extract(self, input_data: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data points from the given input.

        Args:
            input_data: Source-specific input (URL, transcript, export, etc.)
            **kwargs: Additional extraction parameters.

        Returns:
            List of DataPoint objects with extracted personality signals.
        """
        ...

    def _tag_points(self, points: list[DataPoint]) -> list[DataPoint]:
        """Stamp every data point with this source's type."""
        for p in points:
            p.source_type = self.source_type
        return points
