"""Instagram source extractor.

Captures the visual communication layer: story arc pacing, reel energy,
caption voice, close-friends vs. public persona split, DM texting style,
and the curated aesthetic identity that defines her Instagram presence.
"""

from __future__ import annotations

from typing import Any

from .base import DataPoint, Source


class InstagramSource(Source):
    """Extract personality data from Instagram content.

    Works with stories, reels, captions, DM exports, and profile data
    to build a multi-dimensional portrait of visual communication style.
    """

    source_type = "instagram"

    def extract(self, stories_reels_dms: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data from Instagram content.

        Args:
            stories_reels_dms: Dict or list containing any combination of:
                - stories: list of story transcripts/screenshots
                - reels: list of reel transcripts/captions
                - dms: DM export text
                - captions: list of post caption strings
                - profile: bio and highlight names
            **kwargs:
                include_visual (bool): Analyze image aesthetics (requires
                    vision model). Default False.
                close_friends_mode (bool): Flag content as close-friends
                    tier for persona-split detection. Default False.

        Returns:
            DataPoints covering voice, content personality, emotional
            intelligence, and unspoken layer dimensions.
        """
        include_visual = kwargs.get("include_visual", False)
        close_friends = kwargs.get("close_friends_mode", False)

        content = self._normalize_content(stories_reels_dms)
        points: list[DataPoint] = []

        if content.get("stories"):
            points.extend(self._extract_story_arc(content["stories"], close_friends))

        if content.get("reels"):
            points.extend(self._extract_reel_energy(content["reels"]))

        if content.get("captions"):
            points.extend(self._extract_caption_voice(content["captions"]))

        if content.get("dms"):
            points.extend(self._extract_dm_style(content["dms"]))

        if content.get("profile"):
            points.extend(self._extract_profile_identity(content["profile"]))

        if include_visual and content.get("images"):
            points.extend(self._extract_visual_aesthetic(content["images"]))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _normalize_content(self, raw: Any) -> dict:
        """Convert various input shapes into a standard content dict."""
        if isinstance(raw, dict):
            return raw
        if isinstance(raw, list):
            return {"captions": raw}
        return {"captions": [str(raw)]}

    def _extract_story_arc(self, stories: list, close_friends: bool) -> list[DataPoint]:
        """Detect story pacing, multi-slide narrative style, poll usage."""
        # TODO: Story sequence analyzer
        tier = "close_friends" if close_friends else "public"
        return [
            DataPoint(
                dimension="content_personality",
                field_name="story_pacing",
                value="unknown",
                confidence=0.0,
                source_ref=f"ig_stories_{tier}",
            ),
            DataPoint(
                dimension="group_chat_energy",
                field_name="story_interaction_style",
                value="unknown",
                confidence=0.0,
                source_ref=f"ig_stories_{tier}",
            ),
        ]

    def _extract_reel_energy(self, reels: list) -> list[DataPoint]:
        """Detect reel pacing, transition style, audio choices."""
        # TODO: Short-form video personality classifier
        return [
            DataPoint(
                dimension="content_personality",
                field_name="reel_energy",
                value="unknown",
                confidence=0.0,
                source_ref="ig_reels",
            ),
        ]

    def _extract_caption_voice(self, captions: list) -> list[DataPoint]:
        """Analyze caption length, tone, emoji density, hashtag style."""
        # TODO: Caption NLP pipeline
        return [
            DataPoint(
                dimension="voice_language",
                field_name="caption_length_preference",
                value="unknown",
                confidence=0.0,
                source_ref="ig_captions",
            ),
            DataPoint(
                dimension="voice_language",
                field_name="emoji_density",
                value=0.0,
                confidence=0.0,
                source_ref="ig_captions",
            ),
        ]

    def _extract_dm_style(self, dms: Any) -> list[DataPoint]:
        """Analyze DM texting patterns: response time, message length, tone."""
        # TODO: Chat style analyzer
        return [
            DataPoint(
                dimension="voice_language",
                field_name="dm_texting_style",
                value="unknown",
                confidence=0.0,
                source_ref="ig_dms",
            ),
            DataPoint(
                dimension="emotional_intelligence",
                field_name="dm_emotional_range",
                value=[],
                confidence=0.0,
                source_ref="ig_dms",
            ),
        ]

    def _extract_profile_identity(self, profile: Any) -> list[DataPoint]:
        """Extract identity signals from bio, highlight names, username."""
        # TODO: Bio parser + identity signal extraction
        return [
            DataPoint(
                dimension="content_personality",
                field_name="bio_identity_signals",
                value=[],
                confidence=0.0,
                source_ref="ig_profile",
            ),
        ]

    def _extract_visual_aesthetic(self, images: list) -> list[DataPoint]:
        """Classify visual aesthetic: color palette, composition, mood."""
        # TODO: Vision model for grid aesthetic analysis
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="visual_aesthetic",
                value="unknown",
                confidence=0.0,
                source_ref="ig_images",
            ),
        ]
