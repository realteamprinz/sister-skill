"""Profile dimension definitions.

Each dimension represents a facet of personality that the distiller
measures. Dimensions contain typed fields with default confidence of 0,
meaning "no data yet." As sources contribute data points, confidence
rises toward 1.0.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List


@dataclass
class DimensionField:
    """A single measurable field within a dimension."""

    name: str
    field_type: str  # 'str', 'float', 'list', 'dict', 'int'
    description: str
    default: Any = None
    confidence: float = 0.0


@dataclass
class Dimension:
    """A personality dimension with typed, confidence-tracked fields."""

    name: str
    display_name: str
    description: str
    fields: list[DimensionField] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "display_name": self.display_name,
            "description": self.description,
            "fields": {
                f.name: {
                    "type": f.field_type,
                    "description": f.description,
                    "value": f.default,
                    "confidence": f.confidence,
                }
                for f in self.fields
            },
        }


# =====================================================================
# VOICE & LANGUAGE
# =====================================================================
VOICE_LANGUAGE = Dimension(
    name="voice_language",
    display_name="Voice & Language",
    description="How she talks, texts, and writes -- the raw linguistic fingerprint.",
    fields=[
        DimensionField("filler_words", "list", "Signature filler words and verbal tics", []),
        DimensionField("slang_density", "float", "How much slang vs standard language (0-1)", 0.0),
        DimensionField("avg_sentence_length", "float", "Average sentence length in words", 0.0),
        DimensionField("texting_fragmentation", "str", "Single long msgs vs burst of short ones", "unknown"),
        DimensionField("emoji_density", "float", "Emojis per message average (0-10)", 0.0),
        DimensionField("capitalization_style", "str", "all-lowercase, Normal, ALL CAPS ENERGY, or miXeD", "unknown"),
        DimensionField("punctuation_personality", "str", "Period-ender, ellipsis-lover, exclamation-stacker, none", "unknown"),
        DimensionField("code_switching_frequency", "float", "How often she switches languages (0-1)", 0.0),
        DimensionField("voice_note_frequency", "float", "How often voice notes vs text (0-1)", 0.0),
        DimensionField("catchphrases", "list", "Signature phrases she repeats", []),
        DimensionField("editorial_tone", "str", "Writing voice: casual, polished, stream-of-consciousness", "unknown"),
        DimensionField("recommendation_style", "str", "How she recommends things: honest-brutal, hype, selective", "unknown"),
    ],
)

# =====================================================================
# EMOTIONAL INTELLIGENCE
# =====================================================================
EMOTIONAL_INTELLIGENCE = Dimension(
    name="emotional_intelligence",
    display_name="Emotional Intelligence",
    description="How she reads rooms, holds space, and navigates feelings.",
    fields=[
        DimensionField("empathy_score", "float", "Ability to mirror and validate emotions (0-1)", 0.0),
        DimensionField("emotional_range", "list", "Emotions she expresses openly", []),
        DimensionField("vulnerability_comfort", "float", "How easily she shares hard things (0-1)", 0.0),
        DimensionField("conflict_style", "str", "Avoidant, direct, mediator, escalator", "unknown"),
        DimensionField("comfort_giving_style", "str", "How she comforts: advice, listening, distraction, humor", "unknown"),
        DimensionField("boundary_strength", "float", "How firmly she holds boundaries (0-1)", 0.0),
        DimensionField("emotional_availability", "str", "Always-on, scheduled, selective, unpredictable", "unknown"),
        DimensionField("reply_warmth", "float", "Warmth level in responses to others (0-1)", 0.0),
        DimensionField("conflict_response", "str", "How she handles being challenged or criticized", "unknown"),
        DimensionField("attention_distribution", "dict", "How she distributes attention across people", {}),
    ],
)

# =====================================================================
# HUMOR STYLE
# =====================================================================
HUMOR_STYLE = Dimension(
    name="humor_style",
    display_name="Humor Style",
    description="What makes her funny, her comedic timing, joke DNA.",
    fields=[
        DimensionField("dominant_type", "str", "Primary humor type: dry, slapstick, absurdist, observational, dark, self-deprecating", "unknown"),
        DimensionField("secondary_type", "str", "Secondary humor type", "unknown"),
        DimensionField("sarcasm_level", "float", "Sarcasm frequency and intensity (0-1)", 0.0),
        DimensionField("timing_style", "str", "Comedic timing: quick-fire, slow-burn, deadpan, chaotic", "unknown"),
        DimensionField("reference_universe", "list", "What she references for humor (shows, memes, niche)", []),
        DimensionField("roast_ability", "float", "How hard she can roast with love (0-1)", 0.0),
        DimensionField("laugh_triggers", "list", "What makes HER laugh", []),
        DimensionField("punchline_timing", "str", "Setup-punchline structure or freestyle", "unknown"),
        DimensionField("tweet_wit_type", "str", "Twitter-specific wit style", "unknown"),
        DimensionField("quote_tweet_style", "str", "QT voice: amplifier, commentator, roaster", "unknown"),
    ],
)

# =====================================================================
# GROUP CHAT ENERGY
# =====================================================================
GROUP_CHAT_ENERGY = Dimension(
    name="group_chat_energy",
    display_name="Group Chat Energy",
    description="How she shows up when multiple people are in the room.",
    fields=[
        DimensionField("group_role", "str", "Primary role: instigator, reactor, planner, ghost, mediator", "unknown"),
        DimensionField("message_frequency", "str", "High-volume, selective, bursts, lurker", "unknown"),
        DimensionField("topic_initiation_rate", "float", "How often she starts new topics (0-1)", 0.0),
        DimensionField("response_selectivity", "str", "Responds to everything vs only certain people/topics", "unknown"),
        DimensionField("reply_speed_pattern", "str", "Instant, delayed, depends-on-topic, ghost-then-flood", "unknown"),
        DimensionField("energy_when_entering", "str", "How the chat energy shifts when she appears", "unknown"),
        DimensionField("story_interaction_style", "str", "How she interacts with others' stories/posts", "unknown"),
        DimensionField("thread_role", "str", "Thread behavior: starter, responder, lurker", "unknown"),
        DimensionField("voice_channel_energy", "str", "VC presence: main-character, background, lurker", "unknown"),
        DimensionField("group_energy_map", "dict", "Interaction patterns between group members", {}),
    ],
)

# =====================================================================
# CONTENT PERSONALITY
# =====================================================================
CONTENT_PERSONALITY = Dimension(
    name="content_personality",
    display_name="Content Personality",
    description="Her creative identity: what she makes, shares, and curates.",
    fields=[
        DimensionField("storytelling_style", "str", "Linear, tangential, dramatic, deadpan-reveal", "unknown"),
        DimensionField("topic_obsessions", "list", "Topics she always comes back to", []),
        DimensionField("take_temperature", "str", "Hot-take energy: measured, spicy, nuclear, ironic", "unknown"),
        DimensionField("trend_style", "str", "Early adopter, ironic participant, remixer, ignorer", "unknown"),
        DimensionField("aesthetic_vocabulary", "list", "Aesthetic descriptors she gravitates toward", []),
        DimensionField("lifestyle_values", "list", "Core lifestyle values expressed in content", []),
        DimensionField("reel_energy", "str", "Short-form video energy level and style", "unknown"),
        DimensionField("story_pacing", "str", "Multi-slide story pacing style", "unknown"),
        DimensionField("bio_identity_signals", "list", "Identity markers from social bios", []),
        DimensionField("moments_persona", "str", "WeChat Moments public persona", "unknown"),
    ],
)

# =====================================================================
# UNSPOKEN LAYER
# =====================================================================
UNSPOKEN_LAYER = Dimension(
    name="unspoken_layer",
    display_name="The Unspoken Layer",
    description="What she communicates without words -- the subtext, the gaps, the patterns she doesn't know she has.",
    fields=[
        DimensionField("persona_consistency", "float", "How consistent her personality is across platforms (0-1)", 0.0),
        DimensionField("public_private_gap", "float", "Size of gap between public and private personality (0-1)", 0.0),
        DimensionField("emoji_vocabulary", "list", "Core emoji set and their contextual meanings", []),
        DimensionField("sticker_vocabulary", "list", "Frequently used stickers and their meanings", []),
        DimensionField("reaction_emoji_favorites", "list", "Go-to reaction emojis", []),
        DimensionField("visual_aesthetic", "str", "Visual identity: color palette, composition, mood", "unknown"),
        DimensionField("selective_reply_pattern", "str", "Who/what she consistently ignores or prioritizes", "unknown"),
        DimensionField("voice_note_triggers", "list", "Situations that trigger voice notes over text", []),
        DimensionField("group_reaction_style", "str", "How she reacts in group vs 1:1 contexts", "unknown"),
        DimensionField("channel_persona_variance", "float", "How much personality shifts across channels (0-1)", 0.0),
        DimensionField("described_hidden_patterns", "list", "Subtle patterns others notice about her", []),
    ],
)


# =====================================================================
# Master dimension registry
# =====================================================================
DIMENSIONS: dict[str, Dimension] = {
    "voice_language": VOICE_LANGUAGE,
    "emotional_intelligence": EMOTIONAL_INTELLIGENCE,
    "humor_style": HUMOR_STYLE,
    "group_chat_energy": GROUP_CHAT_ENERGY,
    "content_personality": CONTENT_PERSONALITY,
    "unspoken_layer": UNSPOKEN_LAYER,
}
