"""Main distillation engine.

The SisterDistiller is the primary interface for the sister-skill
project. It coordinates source extraction, profile building, storage,
and confidence tracking into a single workflow:

    distiller = SisterDistiller("Mei")
    distiller.distill("youtube", "https://youtube.com/watch?v=...")
    distiller.distill("manual", "She always sends 47 texts in a row...")
    distiller.distill("wechat", screenshots)
    profile = distiller.get_profile()
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from .profile import ProfileBuilder, DIMENSIONS
from .sources import SOURCE_REGISTRY
from .utils import SisterStorage


class SisterDistiller:
    """Distill a sister's personality from multiple data sources.

    Orchestrates the full pipeline: source -> extract -> build/update
    profile -> store. Each distill() call adds more data points and
    increases confidence across dimensions.
    """

    def __init__(self, name: str, storage_path: str | None = None):
        """Initialize a distiller for a specific sister.

        Args:
            name: The sister's name.
            storage_path: Optional custom storage directory. Defaults to
                ~/.sister-skill/
        """
        self.name = name
        self.storage = SisterStorage(storage_path)
        self.builder = ProfileBuilder()
        self._profile: dict | None = self.storage.load_profile(name)

    def distill(self, source_type: str, input_data: Any, **kwargs) -> dict:
        """Run a distillation pass from a given source.

        This is the main method. It:
        1. Resolves the appropriate source handler
        2. Extracts personality data points
        3. Builds or updates the profile
        4. Saves everything to disk
        5. Logs the distillation run

        Args:
            source_type: One of the registered source types
                ('youtube', 'tiktok', 'xiaohongshu', 'xhs', 'instagram',
                 'twitter', 'discord', 'wechat', 'groupchat', 'manual').
            input_data: Source-specific input data.
            **kwargs: Additional arguments passed to the source extractor.

        Returns:
            Updated profile dict.

        Raises:
            ValueError: If source_type is not recognized.
        """
        # Resolve source handler
        source_cls = SOURCE_REGISTRY.get(source_type)
        if source_cls is None:
            available = ", ".join(sorted(SOURCE_REGISTRY.keys()))
            raise ValueError(
                f"Unknown source type '{source_type}'. "
                f"Available sources: {available}"
            )

        # Extract data points
        source = source_cls()
        data_points = source.extract(input_data, **kwargs)
        point_dicts = [p.to_dict() for p in data_points]

        # Build or update profile
        if self._profile is None:
            self._profile = self.builder.build(self.name, point_dicts)
        else:
            self._profile = self.builder.update(self._profile, point_dicts)

        # Track which sources have been used
        sources_used = self._profile.get("meta", {}).get("sources_used", [])
        if source_type not in sources_used:
            sources_used.append(source_type)
            self._profile["meta"]["sources_used"] = sources_used

        # Save to disk
        self.storage.save_profile(self.name, self._profile)
        markdown = self.builder.to_markdown(self._profile)
        self.storage.save_profile_markdown(self.name, markdown)

        # Log the distillation run
        self.storage.append_log(self.name, {
            "source_type": source_type,
            "data_points_extracted": len(point_dicts),
            "dimensions_touched": list({p["dimension"] for p in point_dicts}),
            "kwargs": {k: str(v) for k, v in kwargs.items()},
        })

        return self._profile

    def get_profile(self) -> dict | None:
        """Return the current profile.

        Returns:
            Profile dict, or None if no distillation has been run yet.
        """
        if self._profile is None:
            self._profile = self.storage.load_profile(self.name)
        return self._profile

    def update_profile(self, dimension: str, data_points: list[dict]) -> dict:
        """Manually update a specific dimension.

        Useful for corrections or manual overrides when you know
        something the extractors missed.

        Args:
            dimension: Dimension name to update.
            data_points: List of dicts with 'field_name', 'value',
                and optional 'confidence' keys.

        Returns:
            Updated profile dict.

        Raises:
            ValueError: If the dimension is not recognized.
            RuntimeError: If no profile exists yet.
        """
        if dimension not in DIMENSIONS:
            available = ", ".join(sorted(DIMENSIONS.keys()))
            raise ValueError(
                f"Unknown dimension '{dimension}'. "
                f"Available: {available}"
            )

        if self._profile is None:
            self._profile = self.storage.load_profile(self.name)
        if self._profile is None:
            raise RuntimeError(
                f"No profile exists for '{self.name}'. "
                f"Run distill() first to create one."
            )

        # Normalize data points to include dimension
        full_points = []
        for dp in data_points:
            full_points.append({
                "dimension": dimension,
                "field_name": dp["field_name"],
                "value": dp["value"],
                "confidence": dp.get("confidence", 0.7),
                "source_type": "manual_override",
                "source_ref": "direct_update",
            })

        self._profile = self.builder.update(self._profile, full_points)
        self.storage.save_profile(self.name, self._profile)
        markdown = self.builder.to_markdown(self._profile)
        self.storage.save_profile_markdown(self.name, markdown)

        return self._profile

    def get_confidence(self) -> dict[str, dict[str, float]]:
        """Return confidence scores per dimension and field.

        Returns:
            Nested dict: {dimension_name: {field_name: confidence}}.
            Returns empty dict if no profile exists.
        """
        if self._profile is None:
            self._profile = self.storage.load_profile(self.name)
        if self._profile is None:
            return {}

        confidence = {}
        for dim_name, dim_data in self._profile.get("dimensions", {}).items():
            fields = dim_data.get("fields", {})
            confidence[dim_name] = {
                field_name: field_data.get("confidence", 0.0)
                for field_name, field_data in fields.items()
            }

        return confidence

    def get_confidence_summary(self) -> dict[str, float]:
        """Return average confidence per dimension.

        Returns:
            Dict mapping dimension name to average confidence (0-1).
        """
        full = self.get_confidence()
        summary = {}
        for dim_name, fields in full.items():
            values = list(fields.values())
            summary[dim_name] = sum(values) / len(values) if values else 0.0
        return summary
