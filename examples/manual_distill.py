"""
Example: Manual Description-Based Distillation of a Real Sister
=================================================================

This example shows how to build a sister profile without any
content exports or transcripts -- just from what you KNOW about her.

This is the most personal distillation method. You describe your
sister in your own words, and the distiller structures it into a
profile. It's designed for:

- Blood sisters you've known your whole life
- Besties where the data is in your memory, not a chat log
- Relationships that predate digital communication
- Filling in the "unspoken layer" that no algorithm can detect

The manual method works through guided prompts. The distiller
asks questions organized by profile dimension, and your answers
become the data points.
"""

from pathlib import Path

from sister_skill.distiller import SisterDistiller
from sister_skill.models import SourceType, InputType


def create_manual_distiller(handle: str, relationship_type: str) -> SisterDistiller:
    """
    Initialize a distiller for manual entry.

    Manual distillation treats your descriptions as high-confidence
    data points for dimensions you know well (emotional intelligence,
    unspoken layer) and lower-confidence for dimensions that benefit
    from direct observation (exact texting patterns, emoji usage).
    """
    distiller = SisterDistiller(
        handle=handle,
        relationship_type=relationship_type,
        dimension_weights={
            "voice": 0.7,       # You remember how she talks but may not recall exact patterns
            "humor": 0.9,       # You know what makes her laugh
            "emotional": 1.0,   # You KNOW this -- you've lived it
            "group_chat": 0.6,  # Depends on whether you share a group chat
            "unspoken": 1.0,    # This is your superpower -- nobody knows this better than you
            "content": 0.3,     # Only relevant if she's a creator
        },
    )
    return distiller


def guided_identity(distiller: SisterDistiller) -> None:
    """
    Seed the profile with identity information.

    In a real interactive session, these would be prompts to the user.
    Here we show the structure with example data for a fictional sister.
    """
    # In an interactive session, each of these would be a question
    # the distiller asks and the user answers.
    identity_data = {
        "name": "Mei-Lin Chen",
        "relationship_type": "blood sister",
        "platform": "iMessage, FaceTime, IRL",
        "how_found": "Born two years after me. Didn't have a choice.",
        "how_long": "My entire life. 26 years.",
    }

    distiller.set_identity(**identity_data)

    # Each manual entry is logged as a data point
    distiller.process_input(
        source_type=SourceType.MANUAL_ENTRY,
        input_type=InputType.MANUAL_TEXT,
        content=f"Identity established: {identity_data['name']}, {identity_data['relationship_type']}",
        metadata={"section": "identity"},
    )

    print(f"  Identity set: {identity_data['name']}")


def guided_voice(distiller: SisterDistiller) -> None:
    """
    Describe her voice and communication patterns from memory.

    The distiller extracts structure from your natural descriptions.
    You don't need to fill in a form -- just describe her.
    """
    # Each description is processed as a manual data point.
    # The distiller extracts the relevant dimensions.

    descriptions = [
        {
            "prompt": "What are her catchphrases? The things she says all the time.",
            "response": (
                "She says 'I mean...' before every opinion, like she's apologizing "
                "for having one. When she's excited she goes 'WAIT WAIT WAIT' and "
                "grabs your arm. She ends every phone call with 'okay love you bye' "
                "as one word. When she's annoyed she does this thing where she says "
                "'that's so interesting' and it means the opposite."
            ),
            "dimensions": ["voice.catchphrases", "voice.punctuation"],
        },
        {
            "prompt": "How does she text? Short messages or long? Fast or slow?",
            "response": (
                "She sends voice notes for everything. Like she'll send a 3-minute "
                "voice note instead of typing 'yes.' If she IS texting, it's a wall "
                "of text with no punctuation, just stream of consciousness. She never "
                "uses periods. Periods from her mean she's mad. She uses '...' when "
                "she's processing something emotional. She'll type '...' and then "
                "nothing for like an hour and then come back with a fully formed thought."
            ),
            "dimensions": ["voice.texting_style", "voice.punctuation", "voice.warning_signals"],
        },
        {
            "prompt": "What emojis does she use and what do they actually mean?",
            "response": (
                "The skull emoji means she's actually laughing. The slightly smiling "
                "face means she's furious. She uses the red heart only for family. "
                "The prayer hands thing -- she uses that as 'thank you' never as "
                "praying. And if she sends the upside-down smiley face, someone is "
                "about to get a very honest phone call."
            ),
            "dimensions": ["voice.emoji_vocabulary"],
        },
        {
            "prompt": "How does she deliver good news vs bad news?",
            "response": (
                "Good news: she calls. She can't contain it in a text. She'll call "
                "and you can hear her smiling before she even says it. She always "
                "starts with 'okay so' and then builds up to it.\n\n"
                "Bad news: she starts with 'so...' and then asks how YOUR day was "
                "first. She stalls. She'll bring you food or do something nice for "
                "you and THEN drop the news. Like she's trying to buffer it with "
                "acts of service. If it's really bad, she does it in person. She'll "
                "drive an hour to tell you something she could have texted."
            ),
            "dimensions": ["voice.news_delivery", "emotional.advice_style", "unspoken.love_language"],
        },
    ]

    for desc in descriptions:
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content=desc["response"],
            metadata={
                "prompt": desc["prompt"],
                "section": "voice",
                "specified_dimensions": desc["dimensions"],
            },
        )
        print(f"  Voice data: +{result['confidence_delta']:.3f} confidence")


def guided_emotional_intelligence(distiller: SisterDistiller) -> None:
    """
    Describe her emotional patterns -- the deepest layer.

    This section often produces the most valuable data points because
    manual entry captures nuance that no transcript analysis can.
    """
    descriptions = [
        {
            "prompt": "How does she give advice?",
            "response": (
                "She doesn't give advice directly. She asks questions until you "
                "figure it out yourself and then she goes 'see?' Like she knew the "
                "whole time but wanted you to get there. If you ask her directly "
                "what to do, she'll say 'what do YOU think you should do' and it's "
                "infuriating but she's always right to do it that way."
            ),
            "dimensions": ["emotional.advice_style"],
        },
        {
            "prompt": "How does she act when YOU'RE falling apart?",
            "response": (
                "She shows up. Physically. She doesn't call first, she just appears "
                "with food and doesn't make you talk about it. She'll just sit with "
                "you and put on a movie or something. She doesn't try to fix it "
                "right away. She waits until you're ready. And then when you do talk, "
                "she listens without interrupting which is wild because she interrupts "
                "EVERYONE normally. That's actually how you know she's taking it "
                "seriously -- she stops interrupting."
            ),
            "dimensions": ["emotional.crisis_support", "unspoken.something_wrong", "unspoken.love_language"],
        },
        {
            "prompt": "How does SHE act when she's falling apart?",
            "response": (
                "She goes quiet. That's the biggest sign. She's normally so loud "
                "and present and when she goes quiet for more than a day, something "
                "is wrong. She'll say 'I'm fine' but she stops sending voice notes. "
                "She switches to short texts. She stops using exclamation points. "
                "If you push, she'll joke about it first. You have to push past "
                "the joke. The real stuff comes out at like 11pm when her guard is "
                "down. She'll send a really long text at night that she'd never "
                "say out loud."
            ),
            "dimensions": [
                "emotional.her_crisis_style",
                "unspoken.im_fine",
                "unspoken.something_wrong",
                "voice.warning_signals",
            ],
        },
        {
            "prompt": "How does she apologize?",
            "response": (
                "She doesn't say sorry with words easily. She was raised in a house "
                "where nobody apologized directly. So she apologizes with actions. "
                "She'll cook your favorite meal. She'll 'happen to find' something "
                "you mentioned wanting. She'll bring it up weeks later in a sideways "
                "way, like 'remember when I was being stupid about...' and that's "
                "the closest to 'I'm sorry' you'll get. But the actions are always "
                "immediate. The words come later."
            ),
            "dimensions": ["emotional.apology", "unspoken.love_language"],
        },
    ]

    for desc in descriptions:
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content=desc["response"],
            metadata={
                "prompt": desc["prompt"],
                "section": "emotional",
                "specified_dimensions": desc["dimensions"],
            },
        )
        print(f"  Emotional data: +{result['confidence_delta']:.3f} confidence")


def guided_humor(distiller: SisterDistiller) -> None:
    """Describe her humor -- what makes her laugh and how she makes you laugh."""
    descriptions = [
        {
            "prompt": "What kind of humor does she have? What makes her laugh?",
            "response": (
                "Her humor is very dry and she has the best timing of anyone I know. "
                "She'll wait a beat too long before delivering the punchline and it "
                "makes it twice as funny. She does impressions of our mom that are "
                "devastatingly accurate. Dark humor about her own life but she's "
                "protective about other people -- she won't joke about someone else's "
                "pain. She thinks absurd things are the funniest. Like a video of a "
                "raccoon doing something weird will make her cry laughing."
            ),
            "dimensions": ["humor.type", "humor.what_she_finds_funny", "humor.how_she_makes_you_laugh"],
        },
        {
            "prompt": "Does she use humor to cope?",
            "response": (
                "Yes, always. It's her first defense. If something hurts, she makes "
                "it funny. We joke about our dad leaving and honestly it's how we "
                "survived it. But there's a line -- if the humor gets too real, too "
                "accurate, you can see her face change for a second before she "
                "recovers. Those are the moments where the joke IS the vulnerability. "
                "She's telling you it hurts but she can only do it through the joke."
            ),
            "dimensions": ["humor.coping", "humor.dark_topics", "unspoken.avoided_topics"],
        },
    ]

    for desc in descriptions:
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content=desc["response"],
            metadata={
                "prompt": desc["prompt"],
                "section": "humor",
                "specified_dimensions": desc["dimensions"],
            },
        )
        print(f"  Humor data: +{result['confidence_delta']:.3f} confidence")


def guided_unspoken_layer(distiller: SisterDistiller) -> None:
    """
    The unspoken layer -- the stuff nobody else can tell you.

    This is where manual distillation is most powerful. No algorithm
    can extract this from a chat log. Only someone who KNOWS her
    can fill this in.
    """
    descriptions = [
        {
            "prompt": "What does 'I'm fine' mean when she says it?",
            "response": (
                "'I'm fine' with a period means she is decidedly not fine. "
                "'I'm fineeee' with extra letters means she actually is fine "
                "and is being playful about you asking. 'I'm good' means she's "
                "neutral. 'It's whatever' means it is absolutely not whatever "
                "and she's hurt but trying not to be. 'Haha yeah' means she's "
                "checked out of the conversation emotionally."
            ),
            "dimensions": ["unspoken.im_fine"],
        },
        {
            "prompt": "What does she need but never asks for?",
            "response": (
                "She needs someone to check on her without her having to ask. "
                "She's always the one who checks on everyone else and I don't "
                "think anyone asks HER how she's doing enough. She needs "
                "reassurance that she's doing a good job -- at work, at life, "
                "at being a sister. She'll never say that. She also needs "
                "someone to just make decisions sometimes. She's so used to "
                "being the responsible one that she's exhausted from deciding "
                "everything. If you just say 'we're going here, I already "
                "booked it,' she'll pretend to be annoyed but she's relieved."
            ),
            "dimensions": ["unspoken.unasked_needs", "unspoken.love_language"],
        },
    ]

    for desc in descriptions:
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content=desc["response"],
            metadata={
                "prompt": desc["prompt"],
                "section": "unspoken",
                "specified_dimensions": desc["dimensions"],
            },
        )
        print(f"  Unspoken data: +{result['confidence_delta']:.3f} confidence")


def guided_assessment(distiller: SisterDistiller) -> None:
    """Let the distiller suggest archetypes based on accumulated data, then confirm."""
    # The distiller can suggest archetypes based on the data so far
    suggestions = distiller.suggest_archetypes()

    print(f"\n  Suggested primary: {suggestions['primary']}")
    print(f"  Suggested secondary: {suggestions['secondary']}")
    print(f"  Reasoning: {suggestions['reasoning']}")

    # In interactive mode, the user confirms or overrides
    # Here we confirm the suggestion
    distiller.set_assessment(
        primary_archetype=suggestions["primary"],
        secondary_archetype=suggestions["secondary"],
        ratings={
            "three_am_call": 10,       # She answers and she's useful
            "road_trip_compatibility": 8,  # Great except she controls the music
            "group_chat_mvp": 7,       # She's not always active but when she is, she's essential
        },
    )


def main():
    """
    Full manual distillation pipeline.

    This walks through each profile dimension with guided descriptions.
    The result is a structured profile built entirely from personal knowledge.
    """
    print("=" * 60)
    print("Sister Skill: Manual Description-Based Distillation")
    print("=" * 60)

    # --- Initialize ---
    distiller = create_manual_distiller(
        handle="mei_lin",
        relationship_type="blood sister",
    )
    print(f"\nDistiller ready. Manual mode active.\n")

    # --- Walk through each dimension ---
    print("--- Identity ---")
    guided_identity(distiller)

    print("\n--- Voice & Language ---")
    guided_voice(distiller)

    print("\n--- Emotional Intelligence ---")
    guided_emotional_intelligence(distiller)

    print("\n--- Humor ---")
    guided_humor(distiller)

    print("\n--- The Unspoken Layer ---")
    guided_unspoken_layer(distiller)

    print("\n--- Sister Assessment ---")
    guided_assessment(distiller)

    # --- Generate and export ---
    print("\n--- Generating Profile ---")
    profile = distiller.generate_profile()

    print(f"\nProfile confidence: {profile.confidence_score:.3f}")
    print(f"Total data points: {profile.total_data_points}")
    print(f"Primary archetype: {profile.primary_archetype}")
    print(f"Secondary archetype: {profile.secondary_archetype}")

    print("\nDimension confidence:")
    for dim, conf in profile.dimension_confidence.items():
        bar = "#" * int(conf * 20)
        print(f"  {dim:<20} [{bar:<20}] {conf:.2f}")

    # Compare manual vs other methods
    print("\nManual distillation strengths:")
    print("  [HIGH] Emotional Intelligence: captures nuance no export can")
    print("  [HIGH] Unspoken Layer: only a real sister knows this")
    print("  [HIGH] Humor: you know what actually makes her laugh")
    print("  [MED]  Voice: you remember patterns but may miss exact details")
    print("  [LOW]  Group Chat: better to supplement with actual chat data")

    # Export
    output_dir = Path("profiles/mei_lin")
    output_dir.mkdir(parents=True, exist_ok=True)

    distiller.export_profile(output_dir / "profile.md", format="markdown")
    print(f"\nProfile saved to: {output_dir / 'profile.md'}")

    print("\n" + "=" * 60)
    print("Manual distillation complete.")
    print("=" * 60)


if __name__ == "__main__":
    main()
