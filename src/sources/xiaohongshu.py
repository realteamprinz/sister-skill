"""Xiaohongshu (Little Red Book / RED) source extractor.

This is sister territory. Xiaohongshu captures the aesthetic voice,
lifestyle philosophy, product gospel, and the specific brand of
aspirational-yet-relatable energy that defines how a sister curates
her world. Posts blend diary entries with product reviews with
mini-essays with photo dumps -- the writing style here reveals the
inner editorial voice.
"""

from __future__ import annotations

from typing import Any

from .base import DataPoint, Source


class XiaohongshuSource(Source):
    """Extract personality data from Xiaohongshu posts.

    Captures: aesthetic vocabulary, lifestyle philosophy, product
    recommendation voice, bilingual code-switching patterns,
    emoji/sticker dialect, and the gap between polished post
    and raw caption energy.
    """

    source_type = "xiaohongshu"

    def extract(self, posts_or_screenshots: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data from Xiaohongshu content.

        Args:
            posts_or_screenshots: List of post dicts with keys
                (text, images, tags, likes) OR list of screenshot
                file paths for OCR-based extraction.
            **kwargs:
                language_mode (str): 'zh', 'en', or 'mixed' (default 'mixed').
                include_comments (bool): Analyze reply style in comments.

        Returns:
            DataPoints covering voice/language, content personality,
            emotional intelligence, and unspoken layer dimensions.
        """
        language_mode = kwargs.get("language_mode", "mixed")
        include_comments = kwargs.get("include_comments", False)

        posts = self._normalize_posts(posts_or_screenshots)
        points: list[DataPoint] = []

        for post in posts:
            points.extend(self._extract_aesthetic_voice(post, language_mode))
            points.extend(self._extract_lifestyle_philosophy(post))
            points.extend(self._extract_recommendation_style(post))
            points.extend(self._extract_bilingual_patterns(post, language_mode))
            points.extend(self._extract_emoji_dialect(post))

            if include_comments and post.get("comments"):
                points.extend(self._extract_reply_personality(post["comments"]))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _normalize_posts(self, posts_or_screenshots: Any) -> list[dict]:
        """Convert screenshots to post dicts via OCR, or pass through."""
        if isinstance(posts_or_screenshots, list) and posts_or_screenshots:
            first = posts_or_screenshots[0]
            if isinstance(first, str) and first.endswith((".png", ".jpg", ".jpeg", ".webp")):
                # TODO: OCR pipeline for screenshot extraction
                return [{"text": f"[OCR PLACEHOLDER for {s}]", "images": [], "tags": []} for s in posts_or_screenshots]
            if isinstance(first, dict):
                return posts_or_screenshots
        return [{"text": str(posts_or_screenshots), "images": [], "tags": []}]

    def _extract_aesthetic_voice(self, post: dict, language_mode: str) -> list[DataPoint]:
        """Detect aesthetic vocabulary: cozy, clean-girl, maximalist, etc."""
        # TODO: Aesthetic classifier trained on XHS corpus
        return [
            DataPoint(
                dimension="content_personality",
                field_name="aesthetic_vocabulary",
                value=[],
                confidence=0.0,
                source_ref="xhs_post",
            ),
            DataPoint(
                dimension="voice_language",
                field_name="editorial_tone",
                value="unknown",
                confidence=0.0,
                source_ref="xhs_post",
            ),
        ]

    def _extract_lifestyle_philosophy(self, post: dict) -> list[DataPoint]:
        """Map lifestyle values: minimalism, maximalism, hustle, slow-living."""
        # TODO: Value extraction from lifestyle content
        return [
            DataPoint(
                dimension="content_personality",
                field_name="lifestyle_values",
                value=[],
                confidence=0.0,
                source_ref="xhs_post",
            ),
        ]

    def _extract_recommendation_style(self, post: dict) -> list[DataPoint]:
        """How she recommends: honest-brutalist, hype-everything, selective."""
        # TODO: Recommendation tone classifier
        return [
            DataPoint(
                dimension="voice_language",
                field_name="recommendation_style",
                value="unknown",
                confidence=0.0,
                source_ref="xhs_post",
            ),
        ]

    def _extract_bilingual_patterns(self, post: dict, language_mode: str) -> list[DataPoint]:
        """Detect code-switching between languages, pinyin habits, etc."""
        if language_mode == "en":
            return []
        # TODO: Bilingual code-switch detector
        return [
            DataPoint(
                dimension="voice_language",
                field_name="code_switching_frequency",
                value=0.0,
                confidence=0.0,
                source_ref="xhs_post",
            ),
        ]

    def _extract_emoji_dialect(self, post: dict) -> list[DataPoint]:
        """Map emoji/sticker usage patterns -- the unspoken vocabulary."""
        # TODO: Emoji frequency + context analysis
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="emoji_vocabulary",
                value=[],
                confidence=0.0,
                source_ref="xhs_post",
            ),
        ]

    def _extract_reply_personality(self, comments: list) -> list[DataPoint]:
        """How she replies to followers -- warm, witty, brief, generous."""
        # TODO: Reply style classifier
        return [
            DataPoint(
                dimension="emotional_intelligence",
                field_name="reply_warmth",
                value=0.0,
                confidence=0.0,
                source_ref="xhs_comments",
            ),
        ]
