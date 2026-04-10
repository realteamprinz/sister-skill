"""Manual source extractor.

Processes freeform text descriptions of a sister's personality.
This is the bootstrap path: when you don't have data exports, you
describe her in your own words. The extractor uses NLP to pull
structured personality dimensions from unstructured descriptions.

Examples of valid input:
  "She's the one who sends 47 texts in a row then disappears for 3 days.
   Always has the best restaurant recs. Roasts you but also cries at
   commercials. Her group chat energy is chaotic but somehow she's
   also the one who remembers everyone's allergies."
"""

from __future__ import annotations

from typing import Any

from .base import DataPoint, Source


class ManualSource(Source):
    """Extract personality data from freeform text descriptions."""

    source_type = "manual"

    def extract(self, description: str, **kwargs) -> list[DataPoint]:
        """Extract personality data from a freeform description.

        Args:
            description: Natural language description of the sister's
                personality, communication style, habits, and energy.
            **kwargs:
                relationship (str): Describer's relationship to the sister
                    (e.g., 'bestie', 'sister', 'coworker'). Affects
                    confidence weighting -- a bestie's description gets
                    higher weight than an acquaintance's.
                language (str): Primary language of description.
                    Default 'en'.

        Returns:
            DataPoints across all dimensions extracted from the
            description text.
        """
        relationship = kwargs.get("relationship", "friend")
        language = kwargs.get("language", "en")

        # Relationship affects base confidence
        confidence_multiplier = self._relationship_weight(relationship)

        points: list[DataPoint] = []

        points.extend(self._extract_voice_signals(description, confidence_multiplier))
        points.extend(self._extract_emotional_signals(description, confidence_multiplier))
        points.extend(self._extract_humor_signals(description, confidence_multiplier))
        points.extend(self._extract_group_energy_signals(description, confidence_multiplier))
        points.extend(self._extract_content_signals(description, confidence_multiplier))
        points.extend(self._extract_unspoken_signals(description, confidence_multiplier))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _relationship_weight(self, relationship: str) -> float:
        """Map relationship closeness to confidence multiplier."""
        weights = {
            "sister": 0.9,
            "bestie": 0.85,
            "close_friend": 0.8,
            "friend": 0.6,
            "coworker": 0.4,
            "acquaintance": 0.2,
        }
        return weights.get(relationship, 0.5)

    def _extract_voice_signals(self, text: str, conf: float) -> list[DataPoint]:
        """Extract voice and language patterns from description."""
        # TODO: LLM-based structured extraction for voice dimensions
        return [
            DataPoint(
                dimension="voice_language",
                field_name="described_speaking_style",
                value="unknown",
                confidence=0.0 * conf,
                source_ref="manual_description",
            ),
        ]

    def _extract_emotional_signals(self, text: str, conf: float) -> list[DataPoint]:
        """Extract emotional intelligence signals from description."""
        # TODO: LLM extraction for emotional patterns
        return [
            DataPoint(
                dimension="emotional_intelligence",
                field_name="described_empathy_style",
                value="unknown",
                confidence=0.0 * conf,
                source_ref="manual_description",
            ),
        ]

    def _extract_humor_signals(self, text: str, conf: float) -> list[DataPoint]:
        """Extract humor style from description."""
        # TODO: LLM extraction for humor patterns
        return [
            DataPoint(
                dimension="humor_style",
                field_name="described_humor_type",
                value="unknown",
                confidence=0.0 * conf,
                source_ref="manual_description",
            ),
        ]

    def _extract_group_energy_signals(self, text: str, conf: float) -> list[DataPoint]:
        """Extract group chat energy signals from description."""
        # TODO: LLM extraction for group dynamics
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="described_group_role",
                value="unknown",
                confidence=0.0 * conf,
                source_ref="manual_description",
            ),
        ]

    def _extract_content_signals(self, text: str, conf: float) -> list[DataPoint]:
        """Extract content personality signals from description."""
        # TODO: LLM extraction for content preferences
        return [
            DataPoint(
                dimension="content_personality",
                field_name="described_content_style",
                value="unknown",
                confidence=0.0 * conf,
                source_ref="manual_description",
            ),
        ]

    def _extract_unspoken_signals(self, text: str, conf: float) -> list[DataPoint]:
        """Extract unspoken layer signals from description."""
        # TODO: LLM extraction for subtle behavioral patterns
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="described_hidden_patterns",
                value=[],
                confidence=0.0 * conf,
                source_ref="manual_description",
            ),
        ]
