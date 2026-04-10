"""Profile builder: constructs and updates SISTER-PROFILE.md files.

Takes raw DataPoints from source extractors and weaves them into a
structured, human-readable personality profile. Handles confidence
merging, conflict resolution when sources disagree, and Markdown
generation for the final profile document.
"""

from __future__ import annotations

import json
from datetime import datetime
from typing import Any

from .archetypes import SISTER_ARCHETYPES
from .dimensions import DIMENSIONS, Dimension


class ProfileBuilder:
    """Construct, update, and merge sister personality profiles.

    A profile is a dict mapping dimension names to their field values
    and confidence scores, plus metadata like archetype classification
    and source history.
    """

    def build(self, name: str, data_points: list[dict]) -> dict:
        """Build a new profile from scratch.

        Args:
            name: The sister's name.
            data_points: List of DataPoint dicts from source extractors.

        Returns:
            Complete profile dict with all dimensions populated.
        """
        profile = self._empty_profile(name)

        for point in data_points:
            dim_name = point.get("dimension")
            field_name = point.get("field_name")
            value = point.get("value")
            confidence = point.get("confidence", 0.0)

            if dim_name in profile["dimensions"] and field_name:
                dim = profile["dimensions"][dim_name]
                if field_name in dim["fields"]:
                    existing = dim["fields"][field_name]
                    existing["value"] = self._merge_value(
                        existing["value"], value, existing["confidence"], confidence
                    )
                    existing["confidence"] = min(1.0, existing["confidence"] + confidence)
                else:
                    dim["fields"][field_name] = {
                        "value": value,
                        "confidence": confidence,
                    }

        profile["archetype"] = self._detect_archetype(profile)
        profile["meta"]["last_updated"] = datetime.utcnow().isoformat()
        profile["meta"]["data_point_count"] = len(data_points)

        return profile

    def update(self, profile: dict, new_data: list[dict]) -> dict:
        """Update an existing profile with new data points.

        New data is merged with existing data using confidence-weighted
        logic: higher-confidence data takes precedence.

        Args:
            profile: Existing profile dict.
            new_data: New DataPoint dicts to merge in.

        Returns:
            Updated profile dict.
        """
        for point in new_data:
            dim_name = point.get("dimension")
            field_name = point.get("field_name")
            value = point.get("value")
            confidence = point.get("confidence", 0.0)

            if dim_name not in profile["dimensions"]:
                continue

            dim = profile["dimensions"][dim_name]
            if field_name in dim["fields"]:
                existing = dim["fields"][field_name]
                existing["value"] = self._merge_value(
                    existing["value"], value, existing["confidence"], confidence
                )
                existing["confidence"] = min(1.0, existing["confidence"] + confidence * 0.5)
            else:
                dim["fields"][field_name] = {
                    "value": value,
                    "confidence": confidence,
                }

        profile["archetype"] = self._detect_archetype(profile)
        profile["meta"]["last_updated"] = datetime.utcnow().isoformat()
        profile["meta"]["data_point_count"] += len(new_data)

        return profile

    def merge(self, profiles: list[dict]) -> dict:
        """Merge multiple profiles of the same sister into one.

        Useful when different people have described the same sister
        from different angles, or when combining data from multiple
        source types.

        Args:
            profiles: List of profile dicts to merge.

        Returns:
            Merged profile dict.
        """
        if not profiles:
            return self._empty_profile("unknown")
        if len(profiles) == 1:
            return profiles[0]

        base = profiles[0].copy()
        base["dimensions"] = json.loads(json.dumps(base["dimensions"]))

        for other in profiles[1:]:
            for dim_name, dim_data in other.get("dimensions", {}).items():
                if dim_name not in base["dimensions"]:
                    base["dimensions"][dim_name] = dim_data
                    continue
                for field_name, field_data in dim_data.get("fields", {}).items():
                    base_dim = base["dimensions"][dim_name]
                    if field_name in base_dim["fields"]:
                        existing = base_dim["fields"][field_name]
                        existing["value"] = self._merge_value(
                            existing["value"],
                            field_data["value"],
                            existing["confidence"],
                            field_data["confidence"],
                        )
                        existing["confidence"] = min(
                            1.0,
                            (existing["confidence"] + field_data["confidence"]) / 2 + 0.1,
                        )
                    else:
                        base_dim["fields"][field_name] = field_data

        base["archetype"] = self._detect_archetype(base)
        base["meta"]["last_updated"] = datetime.utcnow().isoformat()

        return base

    def to_markdown(self, profile: dict) -> str:
        """Render a profile as a SISTER-PROFILE.md document.

        Args:
            profile: Complete profile dict.

        Returns:
            Markdown string ready to write to file.
        """
        name = profile.get("meta", {}).get("name", "Unknown")
        archetype = profile.get("archetype", {})
        lines = [
            f"# SISTER-PROFILE: {name}",
            "",
            f"**Archetype:** {archetype.get('name', 'Undetermined')} {archetype.get('emoji', '')}",
            f"**Last Updated:** {profile.get('meta', {}).get('last_updated', 'never')}",
            f"**Data Points:** {profile.get('meta', {}).get('data_point_count', 0)}",
            "",
            "---",
            "",
        ]

        for dim_name, dim_data in profile.get("dimensions", {}).items():
            dim_def = DIMENSIONS.get(dim_name)
            display = dim_def.display_name if dim_def else dim_name
            lines.append(f"## {display}")
            lines.append("")

            for field_name, field_data in dim_data.get("fields", {}).items():
                value = field_data.get("value", "unknown")
                conf = field_data.get("confidence", 0.0)
                conf_bar = self._confidence_bar(conf)
                lines.append(f"- **{field_name}**: {value} {conf_bar}")

            lines.append("")

        if archetype.get("description"):
            lines.append("## Archetype Notes")
            lines.append("")
            lines.append(archetype["description"])
            lines.append("")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _empty_profile(self, name: str) -> dict:
        """Create a blank profile with all dimensions initialized."""
        profile = {
            "meta": {
                "name": name,
                "created": datetime.utcnow().isoformat(),
                "last_updated": datetime.utcnow().isoformat(),
                "data_point_count": 0,
                "sources_used": [],
            },
            "dimensions": {},
            "archetype": {},
        }

        for dim_name, dim in DIMENSIONS.items():
            profile["dimensions"][dim_name] = {
                "display_name": dim.display_name,
                "fields": {
                    f.name: {"value": f.default, "confidence": 0.0}
                    for f in dim.fields
                },
            }

        return profile

    def _merge_value(self, old: Any, new: Any, old_conf: float, new_conf: float) -> Any:
        """Merge two values using confidence-weighted logic."""
        if old is None or old == "unknown" or old == 0.0 or old == []:
            return new
        if new is None or new == "unknown" or new == 0.0 or new == []:
            return old
        if new_conf > old_conf:
            return new
        if isinstance(old, list) and isinstance(new, list):
            combined = list(old)
            for item in new:
                if item not in combined:
                    combined.append(item)
            return combined
        if isinstance(old, dict) and isinstance(new, dict):
            merged = dict(old)
            merged.update(new)
            return merged
        return old

    def _detect_archetype(self, profile: dict) -> dict:
        """Score profile against archetypes and return best match.

        TODO: Implement proper signal matching against archetype signal
        definitions. Currently returns a placeholder.
        """
        # TODO: Score each archetype's signals against profile dimensions
        best_match = "ghost_queen"  # Default placeholder
        best_score = 0.0

        for key, archetype in SISTER_ARCHETYPES.items():
            score = self._score_archetype(profile, archetype)
            if score > best_score:
                best_score = score
                best_match = key

        matched = SISTER_ARCHETYPES[best_match]
        return {
            "key": best_match,
            "name": matched["name"],
            "emoji": matched["emoji"],
            "description": matched["description"],
            "confidence": best_score,
        }

    def _score_archetype(self, profile: dict, archetype: dict) -> float:
        """Score how well a profile matches an archetype's signals."""
        # TODO: Parse signal expressions and evaluate against profile
        return 0.0

    def _confidence_bar(self, confidence: float) -> str:
        """Render a visual confidence indicator."""
        filled = round(confidence * 5)
        return "[" + "=" * filled + "-" * (5 - filled) + "]"
