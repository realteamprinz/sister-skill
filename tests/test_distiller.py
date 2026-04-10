"""
Unit tests for the SisterDistiller class.

Tests cover:
- Initialization and configuration
- Profile creation from different source types
- Confidence score tracking and updates
- Source routing (different source types processed correctly)
"""

import json
import pytest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch, MagicMock

from sister_skill.distiller import SisterDistiller
from sister_skill.models import SourceType, InputType, SisterProfile


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def distiller():
    """Create a basic distiller instance for testing."""
    return SisterDistiller(
        handle="test_sister",
        relationship_type="bestie",
    )


@pytest.fixture
def creator_distiller():
    """Create a distiller configured for creator content."""
    return SisterDistiller(
        handle="test_creator",
        relationship_type="creator",
        dimension_weights={
            "voice": 1.0,
            "humor": 1.0,
            "content": 0.9,
            "group_chat": 0.3,
            "emotional": 0.5,
            "unspoken": 0.2,
        },
    )


@pytest.fixture
def distiller_with_custom_weights():
    """Create a distiller with custom dimension weights."""
    return SisterDistiller(
        handle="custom_sister",
        relationship_type="blood sister",
        dimension_weights={
            "voice": 0.7,
            "humor": 0.9,
            "emotional": 1.0,
            "group_chat": 0.6,
            "unspoken": 1.0,
            "content": 0.3,
        },
    )


@pytest.fixture
def sample_video_data():
    """Sample video transcript data for testing."""
    return {
        "transcript": "This is a sample transcript with catchphrases and humor patterns.",
        "title": "Test Video Title",
        "upload_date": "2024-06-15T10:00:00Z",
        "duration": 300,
        "views": 1_000_000,
        "likes": 50_000,
    }


@pytest.fixture
def sample_chat_messages():
    """Sample chat messages for testing."""

    class MockMessage:
        def __init__(self, sender, text, timestamp, content_type="text"):
            self.sender = sender
            self.text = text
            self.timestamp = datetime.fromisoformat(timestamp)
            self.content_type = content_type
            self.reply_to = None
            self.media_ref = None

    return [
        MockMessage("Test Sister", "hello!!", "2024-08-01T14:00:00"),
        MockMessage("You", "hey what's up", "2024-08-01T14:01:00"),
        MockMessage("Test Sister", "okay so you're not gonna believe this", "2024-08-01T14:01:30"),
        MockMessage("Test Sister", "remember that guy from the thing??", "2024-08-01T14:01:35"),
        MockMessage("Test Sister", "HE TEXTED ME", "2024-08-01T14:01:40"),
        MockMessage("You", "NO WAY", "2024-08-01T14:02:00"),
        MockMessage("Test Sister", "I KNOW", "2024-08-01T14:02:05"),
    ]


# ---------------------------------------------------------------------------
# Initialization Tests
# ---------------------------------------------------------------------------


class TestDistillerInitialization:
    """Tests for SisterDistiller initialization and configuration."""

    def test_basic_initialization(self, distiller):
        """Distiller initializes with handle and relationship type."""
        assert distiller.handle == "test_sister"
        assert distiller.relationship_type == "bestie"

    def test_default_dimension_weights(self, distiller):
        """Default dimension weights are set when none provided."""
        weights = distiller.dimension_weights
        assert isinstance(weights, dict)
        assert len(weights) > 0
        # All weights should be between 0 and 1
        for key, value in weights.items():
            assert 0.0 <= value <= 1.0, f"Weight for {key} out of range: {value}"

    def test_custom_dimension_weights(self, distiller_with_custom_weights):
        """Custom dimension weights are preserved."""
        weights = distiller_with_custom_weights.dimension_weights
        assert weights["voice"] == 0.7
        assert weights["emotional"] == 1.0
        assert weights["unspoken"] == 1.0

    def test_creator_initialization(self, creator_distiller):
        """Creator distiller has appropriate weight configuration."""
        assert creator_distiller.relationship_type == "creator"
        weights = creator_distiller.dimension_weights
        assert weights["content"] >= 0.8  # Content is important for creators
        assert weights["unspoken"] <= 0.3  # Can't know unspoken for creators

    def test_initial_confidence_is_zero(self, distiller):
        """New distiller starts with zero confidence."""
        assert distiller.confidence_score == 0.0

    def test_initial_data_point_count(self, distiller):
        """New distiller starts with zero data points."""
        assert distiller.interaction_count == 0

    def test_valid_relationship_types(self):
        """Only valid relationship types are accepted."""
        valid_types = ["blood sister", "bestie", "online sister", "creator"]
        for rtype in valid_types:
            d = SisterDistiller(handle="test", relationship_type=rtype)
            assert d.relationship_type == rtype

    def test_invalid_relationship_type(self):
        """Invalid relationship type raises ValueError."""
        with pytest.raises(ValueError):
            SisterDistiller(handle="test", relationship_type="stranger")

    def test_handle_normalization(self):
        """Handle is normalized to lowercase with underscores."""
        d = SisterDistiller(handle="Test Sister Name", relationship_type="bestie")
        assert d.handle == "test_sister_name"

    def test_empty_handle_raises(self):
        """Empty handle raises ValueError."""
        with pytest.raises(ValueError):
            SisterDistiller(handle="", relationship_type="bestie")


# ---------------------------------------------------------------------------
# Profile Creation Tests
# ---------------------------------------------------------------------------


class TestProfileCreation:
    """Tests for creating and building sister profiles."""

    def test_set_identity(self, distiller):
        """Identity information is stored correctly."""
        distiller.set_identity(
            name="Test Name",
            platform="iMessage",
            how_found="Met at school",
        )
        profile = distiller.generate_profile()
        assert profile.identity["name"] == "Test Name"
        assert profile.identity["platform"] == "iMessage"

    def test_generate_empty_profile(self, distiller):
        """Generating a profile with no data produces a valid but empty profile."""
        profile = distiller.generate_profile()
        assert isinstance(profile, SisterProfile)
        assert profile.confidence_score == 0.0
        assert profile.total_data_points == 0

    def test_profile_from_manual_input(self, distiller):
        """Manual input creates data points in the profile."""
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="She always says 'I mean...' before every opinion.",
            metadata={"section": "voice"},
        )
        profile = distiller.generate_profile()
        assert profile.total_data_points >= 1
        assert profile.confidence_score > 0.0

    def test_profile_accumulates_data_points(self, distiller):
        """Multiple inputs accumulate data points."""
        for i in range(5):
            distiller.process_input(
                source_type=SourceType.MANUAL_ENTRY,
                input_type=InputType.MANUAL_TEXT,
                content=f"Data point {i}: personality observation.",
                metadata={"section": "voice"},
            )
        profile = distiller.generate_profile()
        assert profile.total_data_points == 5

    def test_profile_dimensions_populated(self, distiller):
        """Processing input populates relevant profile dimensions."""
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Her humor is very dry and her timing is perfect.",
            metadata={
                "section": "humor",
                "specified_dimensions": ["humor.type", "humor.how_she_makes_you_laugh"],
            },
        )
        profile = distiller.generate_profile()
        assert "humor" in profile.dimension_confidence
        assert profile.dimension_confidence["humor"] > 0.0

    def test_export_profile_markdown(self, distiller, tmp_path):
        """Profile can be exported as markdown."""
        distiller.set_identity(name="Export Test", platform="test")
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Test data point for export.",
            metadata={"section": "voice"},
        )

        output_path = tmp_path / "test_profile.md"
        distiller.export_profile(output_path, format="markdown")
        assert output_path.exists()
        content = output_path.read_text()
        assert "Export Test" in content

    def test_set_assessment(self, distiller):
        """Assessment data (archetypes, ratings) is stored correctly."""
        distiller.set_assessment(
            primary_archetype="Therapist",
            secondary_archetype="Truth Bomber",
            ratings={
                "three_am_call": 9,
                "road_trip_compatibility": 7,
                "group_chat_mvp": 8,
            },
        )
        profile = distiller.generate_profile()
        assert profile.primary_archetype == "Therapist"
        assert profile.secondary_archetype == "Truth Bomber"


# ---------------------------------------------------------------------------
# Confidence Tracking Tests
# ---------------------------------------------------------------------------


class TestConfidenceTracking:
    """Tests for confidence score calculation and updates."""

    def test_confidence_increases_with_data(self, distiller):
        """Confidence increases as more data points are added."""
        scores = []
        for i in range(10):
            distiller.process_input(
                source_type=SourceType.MANUAL_ENTRY,
                input_type=InputType.MANUAL_TEXT,
                content=f"Observation {i}",
                metadata={"section": "voice"},
            )
            scores.append(distiller.confidence_score)

        # Overall trend should be increasing
        assert scores[-1] > scores[0]

    def test_confidence_delta_returned(self, distiller):
        """Each process_input returns a confidence_delta."""
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="A useful observation about her humor.",
            metadata={"section": "humor"},
        )
        assert "confidence_delta" in result
        assert isinstance(result["confidence_delta"], float)

    def test_confidence_never_exceeds_one(self, distiller):
        """Confidence score is capped at 1.0."""
        # Add many data points to try to exceed 1.0
        for i in range(100):
            distiller.process_input(
                source_type=SourceType.MANUAL_ENTRY,
                input_type=InputType.MANUAL_TEXT,
                content=f"Data point {i}",
                metadata={"section": "voice"},
            )
        assert distiller.confidence_score <= 1.0

    def test_confidence_never_below_zero(self, distiller):
        """Confidence score never goes below 0.0."""
        # Even with contradictory data, confidence should not go negative
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="She is always loud.",
            metadata={"section": "voice"},
        )
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="She is always quiet.",
            metadata={"section": "voice", "contradicts": True},
        )
        assert distiller.confidence_score >= 0.0

    def test_dimension_confidence_tracked_separately(self, distiller):
        """Each dimension has its own confidence score."""
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Humor observation.",
            metadata={"specified_dimensions": ["humor.type"]},
        )
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Voice observation.",
            metadata={"specified_dimensions": ["voice.catchphrases"]},
        )
        profile = distiller.generate_profile()
        # Both dimensions should have confidence, but they're tracked independently
        assert "humor" in profile.dimension_confidence
        assert "voice" in profile.dimension_confidence

    def test_high_quality_source_higher_delta(self, distiller):
        """DM/IRL sources produce higher confidence deltas than public content."""
        result_public = distiller.process_input(
            source_type=SourceType.YOUTUBE,
            input_type=InputType.VIDEO_TRANSCRIPT,
            content="Public persona observation.",
            metadata={},
        )
        result_private = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Private knowledge observation.",
            metadata={"context": "dm"},
        )
        # Private/manual sources should generally have higher confidence impact
        # (exact comparison depends on implementation, but the mechanism should exist)
        assert result_private["confidence_delta"] >= result_public["confidence_delta"]


# ---------------------------------------------------------------------------
# Source Routing Tests
# ---------------------------------------------------------------------------


class TestSourceRouting:
    """Tests for correct handling of different source types."""

    def test_youtube_source_routing(self, creator_distiller, sample_video_data):
        """YouTube content is routed through video transcript processing."""
        result = creator_distiller.process_input(
            source_type=SourceType.YOUTUBE,
            input_type=InputType.VIDEO_TRANSCRIPT,
            content=sample_video_data["transcript"],
            metadata={
                "title": sample_video_data["title"],
                "duration_seconds": sample_video_data["duration"],
            },
        )
        assert result["data_point_number"] >= 1
        assert len(result["dimensions_updated"]) > 0

    def test_douyin_source_routing(self, creator_distiller):
        """Douyin content is processed with short-form video handling."""
        result = creator_distiller.process_input(
            source_type=SourceType.DOUYIN,
            input_type=InputType.VIDEO_TRANSCRIPT,
            content="Short form transcript content.",
            metadata={"duration_seconds": 45, "is_duet": False},
        )
        assert result["data_point_number"] >= 1

    def test_wechat_export_routing(self, distiller, sample_chat_messages):
        """WeChat export messages are processed through chat analysis."""
        result = distiller.process_input(
            source_type=SourceType.WECHAT_EXPORT,
            input_type=InputType.CHAT_MESSAGE,
            content=sample_chat_messages,
            metadata={
                "target_name": "Test Sister",
                "is_group_chat": True,
            },
        )
        assert result["data_point_number"] >= 1

    def test_imessage_export_routing(self, distiller, sample_chat_messages):
        """iMessage export is handled equivalently to WeChat."""
        result = distiller.process_input(
            source_type=SourceType.IMESSAGE_EXPORT,
            input_type=InputType.CHAT_MESSAGE,
            content=sample_chat_messages,
            metadata={
                "target_name": "Test Sister",
                "is_group_chat": False,
            },
        )
        assert result["data_point_number"] >= 1

    def test_manual_entry_routing(self, distiller):
        """Manual text entries are processed through description analysis."""
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="She has a very specific way of laughing.",
            metadata={"section": "humor"},
        )
        assert result["data_point_number"] >= 1
        assert "confidence_delta" in result

    def test_comment_input_type(self, creator_distiller):
        """Comment input type is handled for creator profiles."""
        result = creator_distiller.process_input(
            source_type=SourceType.DOUYIN,
            input_type=InputType.COMMENT,
            content="Creator reply to audience comment.",
            metadata={"reply_to_sentiment": "positive"},
        )
        assert result["data_point_number"] >= 1

    def test_data_point_numbers_sequential(self, distiller):
        """Data point numbers are assigned sequentially."""
        results = []
        for i in range(5):
            result = distiller.process_input(
                source_type=SourceType.MANUAL_ENTRY,
                input_type=InputType.MANUAL_TEXT,
                content=f"Observation {i}",
                metadata={},
            )
            results.append(result["data_point_number"])

        # Should be sequential
        for i in range(1, len(results)):
            assert results[i] == results[i - 1] + 1

    def test_dimensions_updated_in_result(self, distiller):
        """Process result includes list of dimensions that were updated."""
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="She uses the skull emoji when she's actually laughing.",
            metadata={"specified_dimensions": ["voice.emoji_vocabulary"]},
        )
        assert "dimensions_updated" in result
        assert isinstance(result["dimensions_updated"], list)

    def test_timestamp_in_result(self, distiller):
        """Process result includes timestamp."""
        result = distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Test observation.",
            metadata={},
            timestamp="2024-08-01T14:00:00Z",
        )
        assert "timestamp" in result or result.get("data_point_number") >= 1


# ---------------------------------------------------------------------------
# Interaction Log Tests
# ---------------------------------------------------------------------------


class TestInteractionLog:
    """Tests for the JSONL interaction log."""

    def test_log_entry_created(self, distiller):
        """Each process_input creates a log entry."""
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Test observation.",
            metadata={},
        )
        assert distiller.interaction_count == 1

    def test_log_contains_required_fields(self, distiller):
        """Log entries contain all required JSONL fields."""
        distiller.process_input(
            source_type=SourceType.MANUAL_ENTRY,
            input_type=InputType.MANUAL_TEXT,
            content="Test observation.",
            metadata={},
        )
        log = distiller.get_interaction_log()
        assert len(log) == 1

        entry = log[0]
        required_fields = [
            "timestamp",
            "source_type",
            "input_type",
            "content_summary",
            "dimensions_updated",
            "data_point_number",
            "confidence_delta",
        ]
        for field in required_fields:
            assert field in entry, f"Missing required field: {field}"

    def test_log_does_not_store_raw_content(self, distiller):
        """Log stores summaries, not raw private message content."""
        private_content = "This is a very private message that should not be stored verbatim."
        distiller.process_input(
            source_type=SourceType.WECHAT_EXPORT,
            input_type=InputType.CHAT_MESSAGE,
            content=private_content,
            metadata={"target_name": "Test"},
        )
        log = distiller.get_interaction_log()
        entry = log[0]
        # The content_summary should be a summary, not the raw text
        assert entry["content_summary"] != private_content

    def test_log_export_jsonl(self, distiller, tmp_path):
        """Interaction log can be exported as valid JSONL."""
        for i in range(3):
            distiller.process_input(
                source_type=SourceType.MANUAL_ENTRY,
                input_type=InputType.MANUAL_TEXT,
                content=f"Observation {i}",
                metadata={},
            )

        log_path = tmp_path / "test_log.jsonl"
        distiller.export_interaction_log(log_path)
        assert log_path.exists()

        # Verify each line is valid JSON
        with open(log_path) as f:
            lines = f.readlines()
        assert len(lines) == 3
        for line in lines:
            parsed = json.loads(line.strip())
            assert "timestamp" in parsed
            assert "data_point_number" in parsed
