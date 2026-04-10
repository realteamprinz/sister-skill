"""Sister voice generator.

Takes a sister profile and generates responses that match her
communication style -- her vocabulary, her rhythm, her emoji habits,
her emotional temperature. This is the core "be her" engine.
"""

from __future__ import annotations

from typing import Any


class SisterVoice:
    """Generate responses that match a sister's personality profile.

    Uses profile dimensions to construct style parameters that guide
    text generation to sound like her.
    """

    def respond(self, profile: dict, message: str, context: str | None = None) -> str:
        """Generate a response to a message in the sister's voice.

        Args:
            profile: Complete sister profile dict.
            message: The incoming message to respond to.
            context: Optional context (e.g., 'group_chat', 'dm',
                'instagram_comment', 'crisis_support').

        Returns:
            A response string that matches the sister's voice.
        """
        style = self.match_style(profile)
        archetype = profile.get("archetype", {}).get("key", "ghost_queen")

        # Build the voice prompt from style parameters
        voice_prompt = self._build_voice_prompt(style, archetype, context)

        # TODO: Send to LLM with voice_prompt as system message
        # and `message` as user message. For now, return a template.
        response = self._generate_placeholder(profile, message, style, context)

        # Apply post-processing to match texting style
        response = self._apply_texting_style(response, style)

        return response

    def match_style(self, profile: dict) -> dict:
        """Extract style parameters from a profile.

        Returns a dict of generation parameters that capture the
        sister's communication style.

        Args:
            profile: Complete sister profile dict.

        Returns:
            Style parameter dict with keys for every tunable aspect
            of text generation.
        """
        dims = profile.get("dimensions", {})

        voice = dims.get("voice_language", {}).get("fields", {})
        emotional = dims.get("emotional_intelligence", {}).get("fields", {})
        humor = dims.get("humor_style", {}).get("fields", {})
        group = dims.get("group_chat_energy", {}).get("fields", {})
        unspoken = dims.get("unspoken_layer", {}).get("fields", {})

        return {
            # Vocabulary and syntax
            "filler_words": self._get_value(voice, "filler_words", []),
            "slang_density": self._get_value(voice, "slang_density", 0.5),
            "avg_sentence_length": self._get_value(voice, "avg_sentence_length", 12),
            "catchphrases": self._get_value(voice, "catchphrases", []),

            # Texting mechanics
            "fragmentation": self._get_value(voice, "texting_fragmentation", "mixed"),
            "emoji_density": self._get_value(voice, "emoji_density", 2.0),
            "capitalization": self._get_value(voice, "capitalization_style", "Normal"),
            "punctuation": self._get_value(voice, "punctuation_personality", "none"),

            # Emotional register
            "empathy_score": self._get_value(emotional, "empathy_score", 0.5),
            "vulnerability": self._get_value(emotional, "vulnerability_comfort", 0.5),
            "comfort_style": self._get_value(emotional, "comfort_giving_style", "mixed"),
            "warmth": self._get_value(emotional, "reply_warmth", 0.5),

            # Humor parameters
            "humor_type": self._get_value(humor, "dominant_type", "observational"),
            "sarcasm_level": self._get_value(humor, "sarcasm_level", 0.3),
            "roast_ability": self._get_value(humor, "roast_ability", 0.3),
            "timing": self._get_value(humor, "timing_style", "quick-fire"),

            # Group dynamics
            "group_role": self._get_value(group, "group_role", "reactor"),
            "reply_speed": self._get_value(group, "reply_speed_pattern", "normal"),
            "message_frequency": self._get_value(group, "message_frequency", "moderate"),

            # Unspoken texture
            "emoji_vocabulary": self._get_value(unspoken, "emoji_vocabulary", []),
            "reaction_favorites": self._get_value(unspoken, "reaction_emoji_favorites", []),
        }

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _get_value(self, fields: dict, key: str, default: Any) -> Any:
        """Safely extract a field value from dimension fields."""
        field = fields.get(key, {})
        value = field.get("value", default)
        if value in (None, "unknown", 0.0, []):
            return default
        return value

    def _build_voice_prompt(self, style: dict, archetype: str, context: str | None) -> str:
        """Construct an LLM system prompt that embodies the sister's voice."""
        lines = [
            "You are responding as a specific person. Match their style exactly.",
            "",
            f"Archetype: {archetype}",
            f"Capitalization: {style['capitalization']}",
            f"Punctuation style: {style['punctuation']}",
            f"Message structure: {style['fragmentation']}",
            f"Emoji density: {style['emoji_density']} per message",
            f"Sarcasm level: {style['sarcasm_level']:.0%}",
            f"Warmth level: {style['warmth']:.0%}",
            f"Humor type: {style['humor_type']}",
        ]

        if style["catchphrases"]:
            lines.append(f"Catchphrases to use naturally: {', '.join(style['catchphrases'])}")
        if style["filler_words"]:
            lines.append(f"Filler words: {', '.join(style['filler_words'])}")
        if style["emoji_vocabulary"]:
            lines.append(f"Favorite emojis: {' '.join(style['emoji_vocabulary'][:10])}")

        if context:
            lines.append(f"\nContext: {context}")
            if context == "group_chat":
                lines.append(f"Group role: {style['group_role']}")
            elif context == "crisis_support":
                lines.append(f"Comfort style: {style['comfort_style']}")

        return "\n".join(lines)

    def _generate_placeholder(
        self, profile: dict, message: str, style: dict, context: str | None
    ) -> str:
        """Generate a placeholder response until LLM integration is done."""
        name = profile.get("meta", {}).get("name", "her")
        archetype = profile.get("archetype", {}).get("name", "Unknown")
        # TODO: Replace with actual LLM call
        return f"[{name} ({archetype}) would respond to: '{message}']"

    def _apply_texting_style(self, text: str, style: dict) -> str:
        """Post-process text to match texting mechanics."""
        # Apply capitalization style
        cap = style.get("capitalization", "Normal")
        if cap == "all-lowercase":
            text = text.lower()
        elif cap == "ALL CAPS ENERGY":
            text = text.upper()

        # TODO: Apply fragmentation (split into multiple messages)
        # TODO: Insert filler words naturally
        # TODO: Add emoji based on emoji_density
        # TODO: Apply punctuation style

        return text
