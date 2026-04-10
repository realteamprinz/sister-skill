"""Group chat source extractor.

Handles multi-person chat exports from any platform. The key insight
here is role detection: in every group chat, people fall into roles
(the instigator, the reactor, the planner, the ghost). This extractor
isolates individual personalities within group dynamics and captures
how each person's energy shifts in a group context.
"""

from __future__ import annotations

from typing import Any, List, Optional

from .base import DataPoint, Source


class GroupChatSource(Source):
    """Extract personality data from multi-person group chat exports.

    Supports exports from iMessage, WhatsApp, Telegram, LINE, KakaoTalk,
    or any platform that produces timestamped message logs.
    """

    source_type = "groupchat"

    def extract(self, chat_export: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data from a group chat export.

        Args:
            chat_export: File path to a chat export, or a list of message
                dicts with keys (author, content, timestamp).
            **kwargs:
                target_users (list[str]): Specific users to profile.
                    If None, profiles all participants.
                platform (str): Source platform hint for parser selection.
                    One of 'imessage', 'whatsapp', 'telegram', 'line',
                    'kakaotalk', 'generic'. Default 'generic'.
                min_messages (int): Minimum messages to include a user.
                    Default 20.

        Returns:
            DataPoints for each target user covering group chat energy,
            voice, humor, and emotional intelligence dimensions.
        """
        target_users = kwargs.get("target_users")
        platform = kwargs.get("platform", "generic")
        min_messages = kwargs.get("min_messages", 20)

        messages = self._parse_export(chat_export, platform)
        participants = self._identify_participants(messages, target_users, min_messages)
        points: list[DataPoint] = []

        for user in participants:
            user_msgs = [m for m in messages if m["author"] == user]
            points.extend(self._extract_group_role(user, user_msgs, messages))
            points.extend(self._extract_response_patterns(user, user_msgs, messages))
            points.extend(self._extract_topic_initiation(user, user_msgs, messages))
            points.extend(self._extract_reaction_dynamics(user, user_msgs))

        # Group-level dynamics
        points.extend(self._extract_group_dynamics(messages, participants))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _parse_export(self, chat_export: Any, platform: str) -> list[dict]:
        """Parse platform-specific export into normalized message list."""
        if isinstance(chat_export, list) and chat_export and isinstance(chat_export[0], dict):
            return chat_export
        if isinstance(chat_export, str):
            # TODO: Platform-specific parsers (WhatsApp txt, iMessage db, etc.)
            return [{"author": "unknown", "content": f"[PLACEHOLDER for {chat_export}]", "timestamp": ""}]
        return []

    def _identify_participants(
        self, messages: list[dict], target_users: list[str] | None, min_messages: int
    ) -> list[str]:
        """Identify and filter chat participants."""
        if target_users:
            return target_users
        counts: dict[str, int] = {}
        for m in messages:
            author = m.get("author", "unknown")
            counts[author] = counts.get(author, 0) + 1
        return [user for user, count in counts.items() if count >= min_messages]

    def _extract_group_role(
        self, user: str, user_msgs: list[dict], all_msgs: list[dict]
    ) -> list[DataPoint]:
        """Classify the user's group chat archetype."""
        # TODO: Role classifier based on message frequency, timing, content
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="group_role",
                value="unknown",
                confidence=0.0,
                source_ref=f"groupchat_{user}",
            ),
        ]

    def _extract_response_patterns(
        self, user: str, user_msgs: list[dict], all_msgs: list[dict]
    ) -> list[DataPoint]:
        """How quickly and to whom she responds."""
        # TODO: Response chain analysis
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="response_selectivity",
                value="unknown",
                confidence=0.0,
                source_ref=f"groupchat_{user}",
            ),
            DataPoint(
                dimension="emotional_intelligence",
                field_name="attention_distribution",
                value={},
                confidence=0.0,
                source_ref=f"groupchat_{user}",
            ),
        ]

    def _extract_topic_initiation(
        self, user: str, user_msgs: list[dict], all_msgs: list[dict]
    ) -> list[DataPoint]:
        """Detect whether she starts conversations or joins them."""
        # TODO: Conversation initiation detection
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="topic_initiation_rate",
                value=0.0,
                confidence=0.0,
                source_ref=f"groupchat_{user}",
            ),
        ]

    def _extract_reaction_dynamics(self, user: str, user_msgs: list[dict]) -> list[DataPoint]:
        """Detect emoji reaction patterns in group context."""
        # TODO: Group-context reaction analyzer
        return [
            DataPoint(
                dimension="unspoken_layer",
                field_name="group_reaction_style",
                value="unknown",
                confidence=0.0,
                source_ref=f"groupchat_{user}",
            ),
        ]

    def _extract_group_dynamics(
        self, messages: list[dict], participants: list[str]
    ) -> list[DataPoint]:
        """Extract group-level interaction patterns between participants."""
        # TODO: Social graph + interaction pattern analysis
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="group_energy_map",
                value={},
                confidence=0.0,
                source_ref="groupchat_dynamics",
            ),
        ]
