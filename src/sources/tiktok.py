"""TikTok source extractor.

Captures the fast-twitch personality layer: punchlines, trend participation
style, duet energy, sound choices, on-screen text voice, and the gap
between curated persona and comment-section personality.
"""

from __future__ import annotations

from typing import Any

from .base import DataPoint, Source


class TikTokSource(Source):
    """Extract personality data from TikTok content."""

    source_type = "tiktok"

    def extract(self, url_or_clips: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data from TikTok videos.

        Args:
            url_or_clips: A TikTok URL, list of URLs, or list of
                transcribed clip dicts with keys (text, caption, sounds).
            **kwargs:
                include_captions (bool): Analyze caption writing style.
                include_sounds (bool): Map sound choices to personality.

        Returns:
            DataPoints covering humor, voice, content personality,
            and group chat energy dimensions.
        """
        include_captions = kwargs.get("include_captions", True)
        include_sounds = kwargs.get("include_sounds", False)

        clips = self._normalize_input(url_or_clips)
        points: list[DataPoint] = []

        for clip in clips:
            points.extend(self._extract_punchline_style(clip))
            points.extend(self._extract_trend_participation(clip))
            if include_captions:
                points.extend(self._extract_caption_voice(clip))
            if include_sounds:
                points.extend(self._extract_sound_personality(clip))

        # Aggregate across clips for consistency signals
        points.extend(self._aggregate_consistency(points))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _normalize_input(self, url_or_clips: Any) -> list[dict]:
        """Convert input to list of clip dicts."""
        if isinstance(url_or_clips, str):
            # TODO: Fetch TikTok transcript/metadata via API or scraper
            return [{"text": f"[PLACEHOLDER for {url_or_clips}]", "caption": "", "sounds": []}]
        if isinstance(url_or_clips, list) and all(isinstance(c, str) for c in url_or_clips):
            return [{"text": f"[PLACEHOLDER for {u}]", "caption": "", "sounds": []} for u in url_or_clips]
        if isinstance(url_or_clips, list):
            return url_or_clips
        return [{"text": str(url_or_clips), "caption": "", "sounds": []}]

    def _extract_punchline_style(self, clip: dict) -> list[DataPoint]:
        """Detect comedic timing, callback humor, delivery style."""
        # TODO: Short-form humor classifier
        return [
            DataPoint(
                dimension="humor_style",
                field_name="punchline_timing",
                value="unknown",
                confidence=0.0,
                source_ref="tiktok_clip",
            ),
        ]

    def _extract_trend_participation(self, clip: dict) -> list[DataPoint]:
        """Map how she engages with trends: early adopter, ironic, or remix."""
        # TODO: Trend database cross-reference
        return [
            DataPoint(
                dimension="content_personality",
                field_name="trend_style",
                value="unknown",
                confidence=0.0,
                source_ref="tiktok_clip",
            ),
        ]

    def _extract_caption_voice(self, clip: dict) -> list[DataPoint]:
        """Analyze caption writing for tone, emoji use, hashtag style."""
        # TODO: Caption NLP analysis
        return [
            DataPoint(
                dimension="voice_language",
                field_name="caption_tone",
                value="unknown",
                confidence=0.0,
                source_ref="tiktok_caption",
            ),
        ]

    def _extract_sound_personality(self, clip: dict) -> list[DataPoint]:
        """Map sound selection patterns to personality."""
        # TODO: Audio fingerprint + mood mapping
        return []

    def _aggregate_consistency(self, points: list[DataPoint]) -> list[DataPoint]:
        """Check if personality signals are consistent across clips."""
        # TODO: Cross-clip consistency scoring
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="persona_consistency",
                value=0.0,
                confidence=0.0,
                source_ref="tiktok_aggregate",
            ),
        ]
