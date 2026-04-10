"""WeChat source extractor.

Captures the real texting personality: voice note habits, sticker
vocabulary, emoji patterns, message pacing, the specific way she
texts her closest people. WeChat is where the unfiltered communication
style lives -- less performative than public platforms, more revealing
of genuine interaction patterns.
"""

from __future__ import annotations

from typing import Any, Optional

from .base import DataPoint, Source


class WeChatSource(Source):
    """Extract personality data from WeChat chat exports or screenshots.

    WeChat exports are notoriously difficult to get -- this handler
    supports both structured exports and OCR-from-screenshot flows.
    """

    source_type = "wechat"

    def extract(self, chat_export_or_screenshots: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data from WeChat conversations.

        Args:
            chat_export_or_screenshots: A chat export file path (txt/html),
                a list of message dicts, or a list of screenshot paths
                for OCR extraction.
            **kwargs:
                target_user (str): Display name of the sister in the chat.
                include_voice_notes (bool): Analyze voice note frequency
                    and estimated duration patterns. Default True.
                include_stickers (bool): Map sticker/GIF usage. Default True.
                include_moments (bool): Include Moments posts. Default False.

        Returns:
            DataPoints covering voice, emotional intelligence, humor,
            group chat energy, and unspoken layer dimensions.
        """
        target_user = kwargs.get("target_user")
        include_voice_notes = kwargs.get("include_voice_notes", True)
        include_stickers = kwargs.get("include_stickers", True)
        include_moments = kwargs.get("include_moments", False)

        messages = self._parse_input(chat_export_or_screenshots, target_user)
        points: list[DataPoint] = []

        points.extend(self._extract_texting_style(messages))
        points.extend(self._extract_message_pacing(messages))
        points.extend(self._extract_emoji_patterns(messages))

        if include_voice_notes:
            points.extend(self._extract_voice_note_habits(messages))

        if include_stickers:
            points.extend(self._extract_sticker_vocabulary(messages))

        if include_moments:
            points.extend(self._extract_moments_personality(messages))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _parse_input(self, raw: Any, target_user: str | None) -> list[dict]:
        """Parse export or run OCR on screenshots."""
        if isinstance(raw, str):
            # TODO: WeChat export parser (multiple formats)
            return [{"author": target_user or "unknown", "content": "[PLACEHOLDER]", "type": "text"}]
        if isinstance(raw, list) and raw:
            first = raw[0]
            if isinstance(first, str) and first.endswith((".png", ".jpg", ".jpeg")):
                # TODO: OCR pipeline for WeChat screenshot extraction
                return [{"author": target_user or "unknown", "content": f"[OCR: {s}]", "type": "text"} for s in raw]
            if isinstance(first, dict):
                if target_user:
                    return [m for m in raw if m.get("author") == target_user]
                return raw
        return []

    def _extract_texting_style(self, messages: list[dict]) -> list[DataPoint]:
        """Detect core texting patterns: length, fragmentation, tone."""
        # TODO: Chinese + English chat style analyzer
        return [
            DataPoint(
                dimension="voice_language",
                field_name="texting_fragmentation",
                value="unknown",
                confidence=0.0,
                source_ref="wechat_messages",
            ),
            DataPoint(
                dimension="voice_language",
                field_name="avg_message_length",
                value=0.0,
                confidence=0.0,
                source_ref="wechat_messages",
            ),
        ]

    def _extract_message_pacing(self, messages: list[dict]) -> list[DataPoint]:
        """Detect reply speed, burst patterns, read-but-delay habits."""
        # TODO: Timestamp-based pacing analyzer
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="reply_speed_pattern",
                value="unknown",
                confidence=0.0,
                source_ref="wechat_timing",
            ),
            DataPoint(
                dimension="unspoken_layer",
                field_name="selective_reply_pattern",
                value="unknown",
                confidence=0.0,
                source_ref="wechat_timing",
            ),
        ]

    def _extract_emoji_patterns(self, messages: list[dict]) -> list[DataPoint]:
        """Map emoji usage: favorites, frequency, contextual meaning."""
        # TODO: Emoji/emoticon frequency + context analyzer
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="emoji_favorites",
                value=[],
                confidence=0.0,
                source_ref="wechat_emoji",
            ),
        ]

    def _extract_voice_note_habits(self, messages: list[dict]) -> list[DataPoint]:
        """Detect voice note frequency, avg length, when she switches to voice."""
        # TODO: Voice note pattern detection from message type metadata
        return [
            DataPoint(
                dimension="voice_language",
                field_name="voice_note_frequency",
                value=0.0,
                confidence=0.0,
                source_ref="wechat_voice_notes",
            ),
            DataPoint(
                dimension="unspoken_layer",
                field_name="voice_note_triggers",
                value=[],
                confidence=0.0,
                source_ref="wechat_voice_notes",
            ),
        ]

    def _extract_sticker_vocabulary(self, messages: list[dict]) -> list[DataPoint]:
        """Map sticker/GIF usage patterns -- the visual shorthand."""
        # TODO: Sticker classification + frequency mapping
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="sticker_vocabulary",
                value=[],
                confidence=0.0,
                source_ref="wechat_stickers",
            ),
        ]

    def _extract_moments_personality(self, messages: list[dict]) -> list[DataPoint]:
        """Analyze Moments posts for public vs private persona split."""
        # TODO: Moments content analyzer
        return [
            DataPoint(
                dimension="content_personality",
                field_name="moments_persona",
                value="unknown",
                confidence=0.0,
                source_ref="wechat_moments",
            ),
        ]
