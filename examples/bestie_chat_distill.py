"""
Example: Distilling a Bestie from Group Chat Export
=====================================================

This example shows how to build a sister profile from a WeChat or
iMessage chat export. Group chats are the richest source of sister
data because they capture:

- Real-time communication patterns (response time, message bursts)
- Authentic voice (not a public persona)
- Emotional range across different situations
- Group dynamics and role within the friend circle
- Code-switching between group and DM contexts
- The unspoken layer (what "lol" actually means from HER)

Privacy note: Chat exports contain private data. The distiller
summarizes patterns without storing raw messages. The interaction
log uses content_summary, never verbatim quotes.

Supported export formats:
- WeChat: exported via WeChat desktop backup feature
- iMessage: exported via iMessage database or third-party tool
- WhatsApp: exported via WhatsApp chat export
- Telegram: exported via Telegram desktop
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

from sister_skill.distiller import SisterDistiller
from sister_skill.models import SourceType, InputType
from sister_skill.parsers import (
    WeChatParser,
    IMessageParser,
    ChatMessage,
)


def load_chat_export(
    export_path: str,
    platform: str = "wechat",
) -> list:
    """
    Load and parse a chat export file.

    Each parser normalizes messages into a common ChatMessage format:
    - sender: display name or handle
    - timestamp: datetime
    - content_type: text / image / voice / video / sticker / link
    - text: message text (if applicable)
    - media_ref: reference to media file (if applicable)
    - reply_to: reference to quoted message (if applicable)

    Args:
        export_path: Path to the export file or directory
        platform: One of 'wechat', 'imessage', 'whatsapp', 'telegram'

    Returns:
        List of ChatMessage objects, sorted by timestamp
    """
    parsers = {
        "wechat": WeChatParser,
        "imessage": IMessageParser,
    }

    parser_class = parsers.get(platform)
    if not parser_class:
        raise ValueError(f"Unsupported platform: {platform}. Use: {list(parsers.keys())}")

    parser = parser_class(export_path)
    messages = parser.parse()

    # Sort by timestamp to ensure chronological processing
    messages.sort(key=lambda m: m.timestamp)

    return messages


def identify_target_sister(
    messages: list,
    target_name: str,
) -> dict:
    """
    Extract metadata about the target sister from chat history.

    Before distilling, we gather basic stats:
    - Total message count from her
    - Active hours pattern
    - Average response time
    - Most common message types (text vs voice vs sticker)

    This helps calibrate the distiller's expectations.
    """
    sister_messages = [m for m in messages if m.sender == target_name]

    if not sister_messages:
        raise ValueError(
            f"No messages found from '{target_name}'. "
            f"Available senders: {set(m.sender for m in messages)}"
        )

    # Calculate basic patterns
    timestamps = [m.timestamp for m in sister_messages]
    hours = [t.hour for t in timestamps]

    # Find peak activity hours
    hour_counts = {}
    for h in hours:
        hour_counts[h] = hour_counts.get(h, 0) + 1
    peak_hours = sorted(hour_counts, key=hour_counts.get, reverse=True)[:3]

    # Message type breakdown
    type_counts = {}
    for m in sister_messages:
        type_counts[m.content_type] = type_counts.get(m.content_type, 0) + 1

    return {
        "name": target_name,
        "total_messages": len(sister_messages),
        "date_range": (
            min(timestamps).isoformat(),
            max(timestamps).isoformat(),
        ),
        "peak_hours": peak_hours,
        "message_types": type_counts,
    }


def process_chat_window(
    distiller: SisterDistiller,
    messages: list,
    target_name: str,
    window_size: int = 50,
) -> None:
    """
    Process chat messages in sliding windows.

    We don't process messages individually -- context matters.
    A sliding window of ~50 messages captures:
    - Conversation flow and her role in it
    - Response patterns (who she replies to, how fast)
    - Topic transitions and who drives them
    - Emotional arcs within a conversation

    The distiller analyzes the window as a unit and extracts
    personality signals from the TARGET sister within context.

    Args:
        distiller: Initialized SisterDistiller
        messages: All chat messages (all participants)
        target_name: The sister we're building a profile for
        window_size: Number of messages per analysis window
    """
    total_windows = len(messages) // window_size
    print(f"  Processing {total_windows} conversation windows...")

    for i in range(0, len(messages), window_size):
        window = messages[i : i + window_size]

        # Skip windows where the target sister didn't participate
        sister_in_window = any(m.sender == target_name for m in window)
        if not sister_in_window:
            continue

        # Build context: who's in this conversation segment?
        participants = set(m.sender for m in window)
        sister_msg_count = sum(1 for m in window if m.sender == target_name)

        # The distiller takes the full window but focuses on target
        result = distiller.process_input(
            source_type=SourceType.WECHAT_EXPORT,
            input_type=InputType.CHAT_MESSAGE,
            content=window,  # List of ChatMessage objects
            metadata={
                "target_name": target_name,
                "window_participants": list(participants),
                "sister_message_ratio": sister_msg_count / len(window),
                "window_start": window[0].timestamp.isoformat(),
                "window_end": window[-1].timestamp.isoformat(),
                "is_group_chat": len(participants) > 2,
            },
            timestamp=window[-1].timestamp.isoformat(),
        )

        # Progress update every 10 windows
        window_num = i // window_size
        if window_num % 10 == 0:
            print(
                f"    Window {window_num}/{total_windows} "
                f"| confidence: {result['confidence']:.3f} "
                f"| data points: {result['data_point_number']}"
            )


def process_dm_context(
    distiller: SisterDistiller,
    dm_messages: list,
    target_name: str,
) -> None:
    """
    Process DM (direct message) conversations separately.

    DMs are a different register than group chats. The same person
    might be completely different in a DM vs group setting:
    - More vulnerable / honest
    - Different humor style (less performative)
    - Topics she won't bring up in the group
    - Her actual texting style vs group chat style

    Processing DMs separately lets the distiller capture
    code-switching patterns between group and private contexts.
    """
    print(f"\n  Processing DM conversations ({len(dm_messages)} messages)...")

    # DMs get processed in smaller windows because conversations
    # are more intimate and each message carries more weight
    window_size = 20

    for i in range(0, len(dm_messages), window_size):
        window = dm_messages[i : i + window_size]

        result = distiller.process_input(
            source_type=SourceType.WECHAT_EXPORT,
            input_type=InputType.CHAT_MESSAGE,
            content=window,
            metadata={
                "target_name": target_name,
                "is_group_chat": False,
                "context": "dm",
                "window_start": window[0].timestamp.isoformat(),
                "window_end": window[-1].timestamp.isoformat(),
            },
            timestamp=window[-1].timestamp.isoformat(),
        )


def detect_crisis_moments(
    messages: list,
    target_name: str,
) -> list:
    """
    Identify potential crisis/emotional peak moments in the chat.

    These moments are gold for the emotional intelligence dimensions:
    - How she delivers bad news
    - Her crisis support style (when someone else is struggling)
    - Her OWN crisis style (how she acts when she's falling apart)
    - Validation patterns
    - The "unspoken layer" signals

    Detection heuristics:
    - Sudden increase in message frequency
    - Voice notes in a normally text-based conversation
    - Shift in emoji usage or absence of emojis
    - Late-night message bursts
    - Certain trigger phrases
    """
    crisis_windows = []
    sister_messages = [m for m in messages if m.sender == target_name]

    for i, msg in enumerate(sister_messages):
        # Heuristic: burst of 5+ messages in under 3 minutes
        if i + 4 < len(sister_messages):
            time_span = sister_messages[i + 4].timestamp - msg.timestamp
            if time_span < timedelta(minutes=3):
                crisis_windows.append({
                    "start_idx": i,
                    "trigger": "message_burst",
                    "timestamp": msg.timestamp.isoformat(),
                })

        # Heuristic: voice note after midnight
        if msg.content_type == "voice" and msg.timestamp.hour >= 0 and msg.timestamp.hour < 5:
            crisis_windows.append({
                "start_idx": i,
                "trigger": "late_night_voice",
                "timestamp": msg.timestamp.isoformat(),
            })

    return crisis_windows


def main():
    """
    Full distillation pipeline for a bestie from chat export.
    """
    print("=" * 60)
    print("Sister Skill: Bestie Group Chat Distillation")
    print("=" * 60)

    # --- Configuration ---
    # Replace these with your actual values
    EXPORT_PATH = "path/to/wechat/export"
    PLATFORM = "wechat"
    TARGET_SISTER = "Xiao Wei"  # The sister you're profiling

    # --- Step 1: Initialize ---
    distiller = SisterDistiller(
        handle="xiao_wei",
        relationship_type="bestie",
        # Bestie profiles weight private dimensions higher than public
        dimension_weights={
            "voice": 1.0,
            "humor": 1.0,
            "emotional": 1.0,     # Very observable in private chats
            "group_chat": 0.9,    # Direct observation
            "unspoken": 0.8,      # Can infer a lot from chat patterns
            "content": 0.3,       # Less relevant unless she's also a creator
        },
    )
    print(f"\nDistiller initialized for: {TARGET_SISTER}")

    # --- Step 2: Load and parse chat export ---
    print(f"\n--- Loading {PLATFORM} export ---")
    try:
        all_messages = load_chat_export(EXPORT_PATH, PLATFORM)
        print(f"  Loaded {len(all_messages)} total messages")
    except FileNotFoundError:
        # Demo mode: create example messages for illustration
        print("  [Demo mode: using example data]")
        print("  In production, provide path to actual chat export.")
        all_messages = _create_demo_messages(TARGET_SISTER)
        print(f"  Created {len(all_messages)} demo messages")

    # --- Step 3: Analyze target sister metadata ---
    print(f"\n--- Analyzing {TARGET_SISTER}'s patterns ---")
    try:
        sister_info = identify_target_sister(all_messages, TARGET_SISTER)
        print(f"  Total messages from her: {sister_info['total_messages']}")
        print(f"  Date range: {sister_info['date_range'][0][:10]} to {sister_info['date_range'][1][:10]}")
        print(f"  Peak hours: {sister_info['peak_hours']}")
        print(f"  Message types: {sister_info['message_types']}")
    except ValueError:
        print("  [Demo mode: skipping metadata analysis]")

    # --- Step 4: Process group chat windows ---
    print("\n--- Processing Group Chat ---")

    # Separate group messages from DMs
    # (In a real export, these might be separate files)
    group_messages = [m for m in all_messages if getattr(m, "is_group", True)]
    dm_messages = [m for m in all_messages if not getattr(m, "is_group", True)]

    process_chat_window(distiller, group_messages, TARGET_SISTER)

    # --- Step 5: Process DM context ---
    if dm_messages:
        process_dm_context(distiller, dm_messages, TARGET_SISTER)

    # --- Step 6: Identify and process crisis moments ---
    print("\n--- Analyzing Crisis Moments ---")
    crisis_points = detect_crisis_moments(all_messages, TARGET_SISTER)
    print(f"  Found {len(crisis_points)} potential crisis moments")

    for crisis in crisis_points:
        # Extract a wider window around each crisis point for deeper analysis
        idx = crisis["start_idx"]
        context_window = all_messages[max(0, idx - 10) : idx + 20]

        distiller.process_input(
            source_type=SourceType.WECHAT_EXPORT,
            input_type=InputType.CHAT_MESSAGE,
            content=context_window,
            metadata={
                "target_name": TARGET_SISTER,
                "context": "crisis_moment",
                "crisis_trigger": crisis["trigger"],
            },
            timestamp=crisis["timestamp"],
        )

    # --- Step 7: Generate and export profile ---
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

    # Export
    output_dir = Path("profiles/xiao_wei")
    output_dir.mkdir(parents=True, exist_ok=True)

    distiller.export_profile(output_dir / "profile.md", format="markdown")
    print(f"\nProfile saved to: {output_dir / 'profile.md'}")
    print(f"Interaction log: {output_dir / 'interactions.jsonl'}")

    print("\n" + "=" * 60)
    print("Distillation complete.")
    print("=" * 60)


def _create_demo_messages(target_name: str) -> list:
    """
    Create minimal demo message objects for illustration purposes.
    In production, these would come from the actual chat parser.
    """

    class DemoMessage:
        def __init__(self, sender, timestamp, text, content_type="text", is_group=True):
            self.sender = sender
            self.timestamp = datetime.fromisoformat(timestamp)
            self.text = text
            self.content_type = content_type
            self.is_group = is_group
            self.reply_to = None
            self.media_ref = None

    # A tiny sample of the kind of data the parser would produce
    return [
        DemoMessage(target_name, "2024-08-01T14:00:00", "[demo message]", "text"),
        DemoMessage("You", "2024-08-01T14:01:00", "[demo reply]", "text"),
        DemoMessage(target_name, "2024-08-01T14:01:30", "[demo response]", "text"),
        DemoMessage(target_name, "2024-08-01T14:01:35", "[demo follow-up]", "text"),
        DemoMessage(target_name, "2024-08-01T14:01:40", "[demo continuation]", "text"),
        DemoMessage("Another Friend", "2024-08-01T14:02:00", "[demo group message]", "text"),
        DemoMessage(target_name, "2024-08-01T14:03:00", "[demo sticker]", "sticker"),
        DemoMessage(target_name, "2024-08-02T02:30:00", "[demo late night voice]", "voice"),
    ]


if __name__ == "__main__":
    main()
