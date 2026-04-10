"""Group chat simulator.

Simulates a multi-sister group chat with realistic timing, response
ordering, side conversations, and the emergent dynamics that happen
when you put multiple sister archetypes in one chat.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any, Optional

from .voice import SisterVoice


@dataclass
class SimMessage:
    """A single message in a simulated group chat."""

    author: str
    content: str
    timestamp: str
    is_reaction: bool = False
    reply_to: str | None = None

    def to_dict(self) -> dict:
        return {
            "author": self.author,
            "content": self.content,
            "timestamp": self.timestamp,
            "is_reaction": self.is_reaction,
            "reply_to": self.reply_to,
        }


class GroupChatSimulator:
    """Simulate a multi-sister group chat conversation.

    Takes multiple sister profiles and a scenario, then generates
    a realistic conversation with proper turn-taking, response
    timing, and archetype-driven dynamics.
    """

    def __init__(self):
        self.voice = SisterVoice()

    def simulate(
        self,
        sisters: list[dict],
        scenario: str,
        max_messages: int = 30,
        duration_minutes: int = 60,
    ) -> list[dict]:
        """Simulate a group chat conversation.

        Args:
            sisters: List of sister profile dicts (2-8 sisters).
            scenario: The conversation scenario/prompt (e.g.,
                "Someone just got a terrible haircut",
                "Planning a birthday dinner",
                "3am existential crisis").
            max_messages: Maximum messages to generate.
            duration_minutes: Simulated conversation duration.

        Returns:
            List of SimMessage dicts in chronological order.
        """
        if len(sisters) < 2:
            raise ValueError("Need at least 2 sisters for a group chat.")
        if len(sisters) > 8:
            sisters = sisters[:8]

        messages: list[SimMessage] = []
        start_time = datetime.utcnow()

        # Determine who starts based on archetype tendencies
        order = self._generate_response_order(sisters, scenario)
        initiator = order[0]

        # Generate opening message
        opening = self._generate_opening(initiator, scenario)
        messages.append(SimMessage(
            author=self._name(initiator),
            content=opening,
            timestamp=start_time.isoformat(),
        ))

        # Generate the conversation flow
        current_time = start_time
        for i in range(1, max_messages):
            # Pick next responder based on dynamics
            responder = self._pick_next_responder(
                sisters, messages, order, i
            )
            if responder is None:
                break

            # Apply realistic timing
            delay = self._calculate_delay(responder, messages, i)
            current_time += delay

            if current_time > start_time + timedelta(minutes=duration_minutes):
                break

            # Decide response type: text, reaction, or reply
            response_type = self._decide_response_type(responder, messages)

            if response_type == "reaction":
                msg = SimMessage(
                    author=self._name(responder),
                    content=self._generate_reaction(responder),
                    timestamp=current_time.isoformat(),
                    is_reaction=True,
                    reply_to=self._name(messages[-1].author) if messages else None,
                )
            else:
                context = self._build_context(messages[-5:])
                content = self.voice.respond(
                    responder,
                    f"[group chat about: {scenario}] {context}",
                    context="group_chat",
                )
                msg = SimMessage(
                    author=self._name(responder),
                    content=content,
                    timestamp=current_time.isoformat(),
                )

            messages.append(msg)

        messages = self._apply_timing(messages)

        return [m.to_dict() for m in messages]

    def _generate_response_order(self, sisters: list[dict], scenario: str = "") -> list[dict]:
        """Determine likely response order based on archetype tendencies.

        Chaos queens and hype queens respond first. Silent oracles
        respond last. Ghost queens might not respond at all.

        Args:
            sisters: List of sister profiles.
            scenario: Optional scenario for context-aware ordering.

        Returns:
            Ordered list of sister profiles from first to last responder.
        """
        priority_map = {
            "chaos_queen": 1,
            "hype_queen": 2,
            "meme_curator": 3,
            "planner": 4,
            "truth_bomber": 5,
            "therapist": 6,
            "silent_oracle": 7,
            "ghost_queen": 8,
        }

        def sort_key(sister: dict) -> tuple[int, float]:
            archetype = sister.get("archetype", {}).get("key", "ghost_queen")
            base = priority_map.get(archetype, 5)
            jitter = random.uniform(-0.5, 0.5)
            return (base, jitter)

        return sorted(sisters, key=sort_key)

    def _apply_timing(self, messages: list[SimMessage]) -> list[SimMessage]:
        """Apply realistic timing patterns to messages.

        Adjusts timestamps to reflect natural conversation flow:
        rapid-fire exchanges, pauses, delayed responses.

        Args:
            messages: List of messages with initial timestamps.

        Returns:
            Messages with adjusted timestamps.
        """
        # TODO: More sophisticated timing model based on:
        # - Time of day (3am vs 3pm)
        # - Emotional intensity
        # - Number of active participants
        # - Ghost queen probability of disappearing mid-convo
        return messages

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _name(self, profile: dict) -> str:
        """Get a sister's display name."""
        return profile.get("meta", {}).get("name", "Unknown")

    def _generate_opening(self, initiator: dict, scenario: str) -> str:
        """Generate the conversation-starting message."""
        # TODO: Use voice engine for proper generation
        name = self._name(initiator)
        archetype = initiator.get("archetype", {}).get("key", "")

        openers = {
            "chaos_queen": f"OKAY SO {scenario.upper()}",
            "hype_queen": f"omg omg omg you guys {scenario}!!!!!",
            "planner": f"So we need to talk about {scenario}. I made a list.",
            "truth_bomber": f"We need to discuss {scenario}.",
            "therapist": f"Hey loves, can we talk about {scenario}?",
            "meme_curator": f"[sends screenshot] THIS. {scenario}",
            "silent_oracle": scenario,
            "ghost_queen": f"wait sorry just saw this but {scenario}??",
        }

        return openers.get(archetype, f"So about {scenario}...")

    def _pick_next_responder(
        self,
        sisters: list[dict],
        messages: list[SimMessage],
        order: list[dict],
        turn: int,
    ) -> dict | None:
        """Pick who responds next based on dynamics and history."""
        # Avoid same person twice in a row (unless chaos queen)
        last_author = messages[-1].author if messages else None
        candidates = [
            s for s in sisters
            if self._name(s) != last_author
        ]

        if not candidates:
            candidates = sisters

        # Ghost queens have a chance of not responding
        active = []
        for s in candidates:
            arch = s.get("archetype", {}).get("key", "")
            if arch == "ghost_queen" and random.random() < 0.3:
                continue
            active.append(s)

        if not active:
            return None

        # Weight by archetype chattiness
        weights = []
        for s in active:
            arch = s.get("archetype", {}).get("key", "")
            w = {
                "chaos_queen": 3.0,
                "hype_queen": 2.5,
                "meme_curator": 2.0,
                "planner": 1.5,
                "therapist": 1.5,
                "truth_bomber": 1.2,
                "silent_oracle": 0.5,
                "ghost_queen": 0.8,
            }.get(arch, 1.0)
            weights.append(w)

        return random.choices(active, weights=weights, k=1)[0]

    def _calculate_delay(
        self, responder: dict, messages: list[SimMessage], turn: int
    ) -> timedelta:
        """Calculate realistic delay before responding."""
        arch = responder.get("archetype", {}).get("key", "")
        base_seconds = {
            "chaos_queen": 5,
            "hype_queen": 8,
            "meme_curator": 15,
            "planner": 20,
            "therapist": 25,
            "truth_bomber": 30,
            "silent_oracle": 120,
            "ghost_queen": 300,
        }.get(arch, 20)

        jitter = random.uniform(0.5, 2.0)
        return timedelta(seconds=int(base_seconds * jitter))

    def _decide_response_type(self, responder: dict, messages: list[SimMessage]) -> str:
        """Decide if the response is text, reaction, or reply."""
        arch = responder.get("archetype", {}).get("key", "")

        # Some archetypes react more than they type
        reaction_chance = {
            "silent_oracle": 0.5,
            "ghost_queen": 0.3,
            "meme_curator": 0.2,
            "hype_queen": 0.15,
        }.get(arch, 0.1)

        if random.random() < reaction_chance:
            return "reaction"
        return "text"

    def _generate_reaction(self, responder: dict) -> str:
        """Generate a reaction emoji/message."""
        arch = responder.get("archetype", {}).get("key", "")
        reactions = {
            "hype_queen": ["\U0001F62D\U0001F62D\U0001F62D", "\U0001F4AF", "\U0001F525\U0001F525", "YESSS", "IM SCREAMING"],
            "silent_oracle": ["\U0001F440", "\U0001FAE3", "\u2764\uFE0F"],
            "meme_curator": ["\U0001F602\U0001F602\U0001F602", "LMAOOO", "sending this to everyone"],
            "chaos_queen": ["WAIT WHAT", "NO WAY", "\U0001F4A3\U0001F4A3\U0001F4A3"],
            "ghost_queen": ["lol", "\U0001F602", "\u2764\uFE0F"],
            "truth_bomber": ["\U0001F480", "....", "girl."],
            "therapist": ["\u2764\uFE0F", "\U0001FAC2", "sending love"],
            "planner": ["\U0001F44D", "noted!", "\u2705"],
        }
        options = reactions.get(arch, ["\U0001F44D"])
        return random.choice(options)

    def _build_context(self, recent_messages: list[SimMessage]) -> str:
        """Build context string from recent messages."""
        lines = []
        for m in recent_messages:
            prefix = "(reaction) " if m.is_reaction else ""
            lines.append(f"{m.author}: {prefix}{m.content}")
        return " | ".join(lines)
