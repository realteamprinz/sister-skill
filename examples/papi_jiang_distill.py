"""
Example: Distilling papi酱 (Papi Jiang) from YouTube/Douyin Content
=====================================================================

This example demonstrates how to build a sister profile for a creator
you follow by analyzing their public video content. Papi Jiang is used
as the example because her content is rich in personality signals:
strong voice, clear humor style, distinctive delivery, and an evolution
arc from early Douyin to established creator.

The process:
1. Collect video transcripts and metadata from public content
2. Feed them through the SisterDistiller with source_type="creator"
3. The distiller extracts personality dimensions from each video
4. Over time, a confident profile emerges

NOTE: This is a demonstration script with example data. In production,
you would connect to actual transcript sources.
"""

import json
from datetime import datetime
from pathlib import Path

# Import from the sister-skill source
from sister_skill.distiller import SisterDistiller
from sister_skill.models import SourceType, InputType


def create_papi_distiller() -> SisterDistiller:
    """
    Initialize a distiller configured for creator content analysis.

    For creator profiles, we set:
    - relationship_type to "creator" (parasocial but real pattern recognition)
    - primary sources to video content
    - higher weight on public persona dimensions
    - lower weight on "unspoken layer" (we can infer but not confirm)
    """
    distiller = SisterDistiller(
        handle="papi_jiang",
        relationship_type="creator",
        # Creator profiles have different confidence thresholds.
        # We can be very confident about voice/humor but less about
        # emotional intelligence since we only see the public persona.
        dimension_weights={
            "voice": 1.0,        # Strongest signal from video content
            "humor": 1.0,        # Very observable in her content
            "content": 0.9,      # Direct observation
            "group_chat": 0.3,   # Can only infer from collab content
            "emotional": 0.5,    # Partially observable
            "unspoken": 0.2,     # Mostly inference for creators
        },
    )
    return distiller


def process_video_transcript(distiller: SisterDistiller, video_data: dict) -> dict:
    """
    Process a single video transcript through the distiller.

    The distiller analyzes the transcript for:
    - Catchphrases and recurring language patterns
    - Humor style (type, delivery, timing)
    - Code-switching patterns (Mandarin formal/informal, internet slang)
    - Emotional range and how she discusses different topics
    - Content evolution markers

    Args:
        distiller: The initialized SisterDistiller instance
        video_data: Dict containing video metadata and transcript

    Returns:
        Dict with the interaction log entry and any profile updates
    """
    # The distiller processes the transcript and extracts personality signals.
    # Each video is one data point that updates multiple profile dimensions.
    result = distiller.process_input(
        source_type=SourceType.YOUTUBE,  # or SourceType.DOUYIN
        input_type=InputType.VIDEO_TRANSCRIPT,
        content=video_data["transcript"],
        metadata={
            "title": video_data["title"],
            "upload_date": video_data["upload_date"],
            "duration_seconds": video_data["duration"],
            "view_count": video_data.get("views"),
            "like_count": video_data.get("likes"),
            # Engagement metrics help weight which content is most
            # "her" vs. what might be experimental or sponsored
        },
        timestamp=video_data["upload_date"],
    )

    return result


def process_douyin_batch(distiller: SisterDistiller, video_list: list) -> None:
    """
    Process a batch of Douyin short videos.

    Douyin/TikTok content is shorter but more frequent, so it's good for:
    - Catching catchphrase frequency (how often does she say X?)
    - Tracking content evolution over time
    - Identifying her most natural/unscripted moments
    - Comparing short-form vs long-form persona differences

    Short videos often reveal more authentic patterns because there's
    less time for the "produced" version of a creator to take over.
    """
    for video in video_list:
        result = distiller.process_input(
            source_type=SourceType.DOUYIN,
            input_type=InputType.VIDEO_TRANSCRIPT,
            content=video["transcript"],
            metadata={
                "title": video.get("title", ""),
                "upload_date": video["upload_date"],
                "duration_seconds": video["duration"],
                # Douyin-specific: duet/stitch context matters
                "is_duet": video.get("is_duet", False),
                "is_reply": video.get("is_reply", False),
            },
            timestamp=video["upload_date"],
        )

        # Log progress -- creator distillation can involve hundreds of videos
        print(
            f"  Processed: {video.get('title', 'untitled')[:40]}... "
            f"| data point #{result['data_point_number']} "
            f"| confidence: {result['confidence']:.3f}"
        )


def analyze_comment_patterns(distiller: SisterDistiller, comments: list) -> None:
    """
    Analyze how she interacts with her audience in comments.

    Comment sections reveal:
    - How she responds to criticism (emotional intelligence)
    - Her humor style in conversational context vs performance
    - Whether she code-switches between creator voice and casual voice
    - Community dynamics she cultivates

    This is a secondary signal -- less reliable than video content
    but useful for the "authenticity markers" dimension.
    """
    for comment in comments:
        # Only process HER comments/replies, not audience comments
        if comment["is_creator_reply"]:
            distiller.process_input(
                source_type=SourceType.DOUYIN,
                input_type=InputType.COMMENT,
                content=comment["text"],
                metadata={
                    "reply_to_sentiment": comment.get("parent_sentiment"),
                    "video_id": comment["video_id"],
                },
                timestamp=comment["timestamp"],
            )


def main():
    """
    Full distillation pipeline for papi酱.

    This demonstrates the complete flow from raw content to finished profile.
    In practice, you'd run this incrementally as new content is published.
    """
    print("=" * 60)
    print("Sister Skill: Papi Jiang Creator Distillation")
    print("=" * 60)

    # --- Step 1: Initialize the distiller ---
    # This creates an empty profile and interaction log
    distiller = create_papi_distiller()
    print(f"\nInitialized distiller for: {distiller.handle}")
    print(f"Relationship type: {distiller.relationship_type}")

    # --- Step 2: Seed with basic identity info ---
    # For creators, we often know identity details upfront
    distiller.set_identity(
        name="Jiang Yilei (papi酱)",
        platform="Douyin / YouTube",
        how_found="One of the earliest viral Chinese internet creators",
    )
    print("Identity seeded.")

    # --- Step 3: Process YouTube long-form content ---
    # These are example data structures. In production, you'd pull
    # from YouTube Data API or a transcript service.
    print("\n--- Processing YouTube Content ---")

    youtube_videos = [
        {
            "title": "Example: Things People Say vs What They Mean",
            "upload_date": "2024-06-15T10:00:00Z",
            "duration": 312,
            "views": 2_800_000,
            "likes": 185_000,
            "transcript": (
                "[Example transcript data would go here. In production, "
                "this would be the actual video transcript extracted via "
                "YouTube captions API or speech-to-text processing. The "
                "distiller analyzes natural language patterns, recurring "
                "phrases, code-switching between registers, humor delivery "
                "timing, and emotional range.]"
            ),
        },
        {
            "title": "Example: My Husband and I Have Different Standards",
            "upload_date": "2024-07-20T10:00:00Z",
            "duration": 287,
            "views": 3_100_000,
            "likes": 201_000,
            "transcript": (
                "[Example transcript. Videos featuring her husband reveal "
                "relationship dynamics, vulnerability levels she's comfortable "
                "showing, and how her humor style shifts in interpersonal "
                "contexts vs solo performance.]"
            ),
        },
    ]

    for video in youtube_videos:
        result = process_video_transcript(distiller, video)
        print(
            f"  Processed: {video['title'][:45]}... "
            f"| dimensions: {result['dimensions_updated']}"
        )

    # --- Step 4: Process Douyin short-form content ---
    # Higher volume, shorter format, often more casual/authentic
    print("\n--- Processing Douyin Content ---")

    douyin_videos = [
        {
            "title": "POV: Your Friend Who Always Has Opinions",
            "upload_date": "2024-08-01T14:00:00Z",
            "duration": 45,
            "transcript": "[Short-form example transcript]",
        },
        {
            "title": "When Someone Says 'We Need to Talk'",
            "upload_date": "2024-08-05T11:00:00Z",
            "duration": 38,
            "transcript": "[Short-form example transcript]",
        },
        {
            "title": "Types of People at a Restaurant",
            "upload_date": "2024-08-10T16:00:00Z",
            "duration": 52,
            "transcript": "[Short-form example transcript]",
        },
    ]

    process_douyin_batch(distiller, douyin_videos)

    # --- Step 5: Analyze comment interactions ---
    print("\n--- Processing Comment Interactions ---")

    creator_comments = [
        {
            "text": "[Example creator reply in comments]",
            "is_creator_reply": True,
            "parent_sentiment": "positive",
            "video_id": "abc123",
            "timestamp": "2024-08-02T09:15:00Z",
        },
        {
            "text": "[Example reply to criticism]",
            "is_creator_reply": True,
            "parent_sentiment": "negative",
            "video_id": "abc123",
            "timestamp": "2024-08-02T10:30:00Z",
        },
    ]

    analyze_comment_patterns(distiller, creator_comments)
    print(f"  Processed {len(creator_comments)} comment interactions.")

    # --- Step 6: Generate profile ---
    print("\n--- Generating Profile ---")
    profile = distiller.generate_profile()

    # Display key results
    print(f"\nProfile confidence: {profile.confidence_score:.3f}")
    print(f"Total data points: {profile.total_data_points}")
    print(f"Primary archetype: {profile.primary_archetype}")
    print(f"Secondary archetype: {profile.secondary_archetype}")

    print("\nDimension confidence breakdown:")
    for dimension, confidence in profile.dimension_confidence.items():
        bar = "#" * int(confidence * 20)
        print(f"  {dimension:<20} [{bar:<20}] {confidence:.2f}")

    # --- Step 7: Export ---
    output_dir = Path("profiles/papi_jiang")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save the profile as markdown (from template)
    profile_path = output_dir / "profile.md"
    distiller.export_profile(profile_path, format="markdown")
    print(f"\nProfile exported to: {profile_path}")

    # The interaction log is saved automatically as JSONL
    log_path = output_dir / "interactions.jsonl"
    print(f"Interaction log at: {log_path}")
    print(f"Log entries: {distiller.interaction_count}")

    print("\n" + "=" * 60)
    print("Distillation complete.")
    print("=" * 60)


if __name__ == "__main__":
    main()
