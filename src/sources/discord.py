"""Discord source extractor.

Captures the real-time social layer: how she shows up in servers,
voice-channel energy, reaction-emoji identity, thread participation,
and the specific flavor of community personality that Discord reveals.
"""

from __future__ import annotations

from typing import Any, Optional

from .base import DataPoint, Source


class DiscordSource(Source):
    """Extract personality data from Discord chat exports."""

    source_type = "discord"

    def extract(self, chat_export: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data from a Discord chat export.

        Args:
            chat_export: Path to a DiscordChatExporter JSON/HTML file,
                or a list of message dicts with keys (author, content,
                timestamp, reactions, channel).
            **kwargs:
                target_user (str): Username to focus on (required if
                    export contains multiple users).
                include_reactions (bool): Analyze reaction patterns.
                    Default True.
                include_voice (bool): Include voice-channel join patterns.
                    Default False.

        Returns:
            DataPoints covering voice, humor, group chat energy,
            and emotional intelligence dimensions.
        """
        target_user = kwargs.get("target_user")
        include_reactions = kwargs.get("include_reactions", True)
        include_voice = kwargs.get("include_voice", False)

        messages = self._parse_export(chat_export, target_user)
        points: list[DataPoint] = []

        points.extend(self._extract_message_style(messages))
        points.extend(self._extract_server_persona(messages))
        points.extend(self._extract_thread_behavior(messages))

        if include_reactions:
            points.extend(self._extract_reaction_identity(messages))

        if include_voice:
            points.extend(self._extract_voice_channel_patterns(messages))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _parse_export(self, chat_export: Any, target_user: str | None) -> list[dict]:
        """Parse export file or normalize message list."""
        if isinstance(chat_export, str):
            # TODO: Parse DiscordChatExporter JSON/HTML format
            return [{"author": target_user or "unknown", "content": "[PLACEHOLDER]", "channel": "general"}]
        if isinstance(chat_export, list):
            if target_user:
                return [m for m in chat_export if m.get("author") == target_user]
            return chat_export
        return []

    def _extract_message_style(self, messages: list[dict]) -> list[DataPoint]:
        """Detect message length, capitalization habits, punctuation style."""
        # TODO: Message style analyzer
        return [
            DataPoint(
                dimension="voice_language",
                field_name="message_length_distribution",
                value=[],
                confidence=0.0,
                source_ref="discord_messages",
            ),
            DataPoint(
                dimension="voice_language",
                field_name="capitalization_style",
                value="unknown",
                confidence=0.0,
                source_ref="discord_messages",
            ),
        ]

    def _extract_server_persona(self, messages: list[dict]) -> list[DataPoint]:
        """Detect cross-channel personality: different in #general vs #vent."""
        # TODO: Per-channel persona comparison
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="channel_persona_variance",
                value=0.0,
                confidence=0.0,
                source_ref="discord_channels",
            ),
        ]

    def _extract_thread_behavior(self, messages: list[dict]) -> list[DataPoint]:
        """Detect thread participation: starter, responder, lurker."""
        # TODO: Thread role classifier
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="thread_role",
                value="unknown",
                confidence=0.0,
                source_ref="discord_threads",
            ),
        ]

    def _extract_reaction_identity(self, messages: list[dict]) -> list[DataPoint]:
        """Map reaction-emoji patterns: which emojis, how often, what triggers."""
        # TODO: Reaction pattern analyzer
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="reaction_emoji_favorites",
                value=[],
                confidence=0.0,
                source_ref="discord_reactions",
            ),
        ]

    def _extract_voice_channel_patterns(self, messages: list[dict]) -> list[DataPoint]:
        """Detect VC habits: lurker, main-character, background-vibes."""
        # TODO: Voice channel activity pattern detection
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="voice_channel_energy",
                value="unknown",
                confidence=0.0,
                source_ref="discord_voice",
            ),
        ]
