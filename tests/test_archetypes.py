"""
Unit tests for the sister archetypes system.

Tests cover:
- All 8 archetypes exist and are properly defined
- Required fields are present for each archetype
- Archetype detection logic produces valid results
"""

import pytest

from sister_skill.archetypes import (
    ARCHETYPES,
    ArchetypeDetector,
    get_archetype,
    get_all_archetypes,
    get_archetype_combinations,
)


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXPECTED_ARCHETYPES = [
    "Therapist",
    "Chaos Queen",
    "Truth Bomber",
    "Hype Queen",
    "Silent Oracle",
    "Meme Curator",
    "Planner",
    "Ghost Queen",
]

REQUIRED_FIELDS = [
    "name",
    "emoji",
    "tagline",
    "energy_level",
    "how_to_identify",
    "famous_examples",
    "comedy_style",
    "in_a_group_chat",
    "weakness",
    "pairs_well_with",
    "clashes_with",
]


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def detector():
    """Create an ArchetypeDetector instance for testing."""
    return ArchetypeDetector()


@pytest.fixture
def therapist_signals():
    """Sample data signals that indicate a Therapist archetype."""
    return {
        "advice_style": "asks questions until you figure it out yourself",
        "crisis_support": "shows up physically, sits with you, listens without interrupting",
        "group_chat_role": "DMs you after you made a joke that was too real",
        "humor_type": "dry, observational, one quiet comment that destroys the room",
        "emotional_awareness": "high",
        "response_pattern": "notices when your texting pattern changes",
    }


@pytest.fixture
def chaos_queen_signals():
    """Sample data signals that indicate a Chaos Queen archetype."""
    return {
        "story_style": "every story starts with 'you're not gonna believe this'",
        "life_drama_level": "her life is a telenovela",
        "group_chat_role": "content generator, sends 47 messages where one would do",
        "humor_type": "unintentional, her life IS the comedy",
        "energy_level": "maximum always",
        "message_frequency": "very high bursts",
    }


@pytest.fixture
def ghost_queen_signals():
    """Sample data signals that indicate a Ghost Queen archetype."""
    return {
        "response_time": "3 weeks average",
        "disappearance_pattern": "vanishes for weeks, returns with massive update",
        "group_chat_role": "main character who's rarely present",
        "message_frequency": "intermittent bursts",
        "reentry_style": "sorry I died",
        "presence_pattern": "limited edition drop",
    }


# ---------------------------------------------------------------------------
# Archetype Existence Tests
# ---------------------------------------------------------------------------


class TestArchetypeExistence:
    """Verify all 8 archetypes exist in the system."""

    def test_all_eight_archetypes_exist(self):
        """All 8 expected archetypes are defined."""
        all_archetypes = get_all_archetypes()
        archetype_names = [a["name"] for a in all_archetypes]
        for expected in EXPECTED_ARCHETYPES:
            assert expected in archetype_names, f"Missing archetype: {expected}"

    def test_exactly_eight_archetypes(self):
        """There are exactly 8 archetypes, no more, no less."""
        all_archetypes = get_all_archetypes()
        assert len(all_archetypes) == 8

    def test_archetypes_dict_accessible(self):
        """ARCHETYPES constant is a dict keyed by archetype name."""
        assert isinstance(ARCHETYPES, dict)
        assert len(ARCHETYPES) == 8

    def test_get_individual_archetype(self):
        """Each archetype can be retrieved by name."""
        for name in EXPECTED_ARCHETYPES:
            archetype = get_archetype(name)
            assert archetype is not None
            assert archetype["name"] == name

    def test_get_nonexistent_archetype(self):
        """Requesting a nonexistent archetype returns None or raises."""
        result = get_archetype("Nonexistent Queen")
        assert result is None

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_each_archetype_has_emoji(self, archetype_name):
        """Each archetype has an associated emoji."""
        archetype = get_archetype(archetype_name)
        assert "emoji" in archetype
        assert len(archetype["emoji"]) > 0

    def test_therapist_exists(self):
        """The Therapist archetype exists with correct emoji."""
        a = get_archetype("Therapist")
        assert a is not None
        assert a["emoji"] == "\U0001fac2"  # people hugging

    def test_chaos_queen_exists(self):
        """The Chaos Queen archetype exists with correct emoji."""
        a = get_archetype("Chaos Queen")
        assert a is not None
        assert a["emoji"] == "\U0001f485"  # nail polish

    def test_truth_bomber_exists(self):
        """The Truth Bomber archetype exists with correct emoji."""
        a = get_archetype("Truth Bomber")
        assert a is not None
        assert a["emoji"] == "\U0001f4a3"  # bomb

    def test_hype_queen_exists(self):
        """The Hype Queen archetype exists with correct emoji."""
        a = get_archetype("Hype Queen")
        assert a is not None
        assert a["emoji"] == "\U0001f451"  # crown

    def test_silent_oracle_exists(self):
        """The Silent Oracle archetype exists with correct emoji."""
        a = get_archetype("Silent Oracle")
        assert a is not None
        assert a["emoji"] == "\U0001f52e"  # crystal ball

    def test_meme_curator_exists(self):
        """The Meme Curator archetype exists with correct emoji."""
        a = get_archetype("Meme Curator")
        assert a is not None
        assert a["emoji"] == "\U0001f4f2"  # mobile phone with arrow

    def test_planner_exists(self):
        """The Planner archetype exists with correct emoji."""
        a = get_archetype("Planner")
        assert a is not None
        assert a["emoji"] == "\U0001f4cb"  # clipboard

    def test_ghost_queen_exists(self):
        """The Ghost Queen archetype exists with correct emoji."""
        a = get_archetype("Ghost Queen")
        assert a is not None
        assert a["emoji"] == "\U0001f47b"  # ghost


# ---------------------------------------------------------------------------
# Required Fields Tests
# ---------------------------------------------------------------------------


class TestRequiredFields:
    """Verify each archetype has all required fields."""

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_all_required_fields_present(self, archetype_name):
        """Each archetype contains all required fields."""
        archetype = get_archetype(archetype_name)
        for field in REQUIRED_FIELDS:
            assert field in archetype, (
                f"Archetype '{archetype_name}' missing required field: '{field}'"
            )

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_fields_are_non_empty(self, archetype_name):
        """All required fields have non-empty values."""
        archetype = get_archetype(archetype_name)
        for field in REQUIRED_FIELDS:
            value = archetype.get(field)
            assert value is not None, f"{archetype_name}.{field} is None"
            if isinstance(value, str):
                assert len(value.strip()) > 0, f"{archetype_name}.{field} is empty string"
            elif isinstance(value, list):
                assert len(value) > 0, f"{archetype_name}.{field} is empty list"

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_pairs_well_with_references_valid_archetypes(self, archetype_name):
        """'pairs_well_with' only references existing archetypes."""
        archetype = get_archetype(archetype_name)
        pairs = archetype["pairs_well_with"]
        if isinstance(pairs, list):
            for pair in pairs:
                assert pair in EXPECTED_ARCHETYPES, (
                    f"{archetype_name} pairs_well_with references unknown archetype: '{pair}'"
                )

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_clashes_with_references_valid_archetypes(self, archetype_name):
        """'clashes_with' only references existing archetypes."""
        archetype = get_archetype(archetype_name)
        clashes = archetype["clashes_with"]
        if isinstance(clashes, list):
            for clash in clashes:
                assert clash in EXPECTED_ARCHETYPES, (
                    f"{archetype_name} clashes_with references unknown archetype: '{clash}'"
                )

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_no_self_pairing(self, archetype_name):
        """An archetype should not list itself in pairs_well_with."""
        archetype = get_archetype(archetype_name)
        pairs = archetype["pairs_well_with"]
        if isinstance(pairs, list):
            assert archetype_name not in pairs, (
                f"{archetype_name} lists itself in pairs_well_with"
            )

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_no_self_clash(self, archetype_name):
        """An archetype should not list itself in clashes_with."""
        archetype = get_archetype(archetype_name)
        clashes = archetype["clashes_with"]
        if isinstance(clashes, list):
            assert archetype_name not in clashes, (
                f"{archetype_name} lists itself in clashes_with"
            )

    @pytest.mark.parametrize("archetype_name", EXPECTED_ARCHETYPES)
    def test_tagline_is_string(self, archetype_name):
        """Tagline is a non-empty string."""
        archetype = get_archetype(archetype_name)
        assert isinstance(archetype["tagline"], str)
        assert len(archetype["tagline"]) > 10  # Should be a meaningful sentence


# ---------------------------------------------------------------------------
# Archetype Detection Tests
# ---------------------------------------------------------------------------


class TestArchetypeDetection:
    """Tests for the archetype detection logic."""

    def test_detector_initialization(self, detector):
        """ArchetypeDetector initializes correctly."""
        assert detector is not None

    def test_detect_therapist(self, detector, therapist_signals):
        """Therapist signals are correctly detected."""
        result = detector.detect(therapist_signals)
        assert result["primary"] == "Therapist"

    def test_detect_chaos_queen(self, detector, chaos_queen_signals):
        """Chaos Queen signals are correctly detected."""
        result = detector.detect(chaos_queen_signals)
        assert result["primary"] == "Chaos Queen"

    def test_detect_ghost_queen(self, detector, ghost_queen_signals):
        """Ghost Queen signals are correctly detected."""
        result = detector.detect(ghost_queen_signals)
        assert result["primary"] == "Ghost Queen"

    def test_detection_returns_primary_and_secondary(self, detector, therapist_signals):
        """Detection result includes both primary and secondary archetypes."""
        result = detector.detect(therapist_signals)
        assert "primary" in result
        assert "secondary" in result
        assert result["primary"] in EXPECTED_ARCHETYPES
        # Secondary can be None if no clear secondary archetype
        if result["secondary"] is not None:
            assert result["secondary"] in EXPECTED_ARCHETYPES

    def test_detection_returns_scores(self, detector, therapist_signals):
        """Detection result includes scores for each archetype."""
        result = detector.detect(therapist_signals)
        assert "scores" in result
        scores = result["scores"]
        # Should have a score for each archetype
        for archetype in EXPECTED_ARCHETYPES:
            assert archetype in scores
            assert 0.0 <= scores[archetype] <= 1.0

    def test_primary_has_highest_score(self, detector, therapist_signals):
        """Primary archetype has the highest detection score."""
        result = detector.detect(therapist_signals)
        primary = result["primary"]
        primary_score = result["scores"][primary]
        for archetype, score in result["scores"].items():
            if archetype != primary:
                assert primary_score >= score, (
                    f"Primary ({primary}: {primary_score}) should have highest score, "
                    f"but {archetype} has {score}"
                )

    def test_detection_returns_reasoning(self, detector, therapist_signals):
        """Detection result includes reasoning for the classification."""
        result = detector.detect(therapist_signals)
        assert "reasoning" in result
        assert len(result["reasoning"]) > 0

    def test_empty_signals_returns_uncertain(self, detector):
        """Empty or minimal signals produce low-confidence results."""
        result = detector.detect({})
        # With no data, confidence should be low
        scores = result["scores"]
        max_score = max(scores.values())
        assert max_score < 0.5  # Low confidence with no data

    def test_primary_and_secondary_different(self, detector, therapist_signals):
        """Primary and secondary archetypes are different."""
        result = detector.detect(therapist_signals)
        if result["secondary"] is not None:
            assert result["primary"] != result["secondary"]

    def test_mixed_signals_produce_blend(self, detector):
        """Mixed signals from multiple archetypes produce a blend."""
        mixed_signals = {
            # Therapist signals
            "advice_style": "asks questions until you figure it out",
            "emotional_awareness": "high",
            # Truth Bomber signals
            "honesty_level": "always tells you the hard truth",
            "delivery": "direct, no sugarcoating",
        }
        result = detector.detect(mixed_signals)
        # Should detect both archetypes in some capacity
        therapist_score = result["scores"]["Therapist"]
        truth_bomber_score = result["scores"]["Truth Bomber"]
        assert therapist_score > 0.0
        assert truth_bomber_score > 0.0


# ---------------------------------------------------------------------------
# Archetype Combinations Tests
# ---------------------------------------------------------------------------


class TestArchetypeCombinations:
    """Tests for archetype combination/blend definitions."""

    def test_combinations_exist(self):
        """Archetype combinations are defined."""
        combos = get_archetype_combinations()
        assert len(combos) > 0

    def test_combinations_reference_valid_archetypes(self):
        """All combinations reference existing archetypes."""
        combos = get_archetype_combinations()
        for combo in combos:
            assert "archetypes" in combo
            for archetype in combo["archetypes"]:
                assert archetype in EXPECTED_ARCHETYPES, (
                    f"Combination references unknown archetype: '{archetype}'"
                )

    def test_combinations_have_names(self):
        """Each combination has a blend name."""
        combos = get_archetype_combinations()
        for combo in combos:
            assert "name" in combo
            assert len(combo["name"]) > 0

    def test_combinations_have_descriptions(self):
        """Each combination has a description."""
        combos = get_archetype_combinations()
        for combo in combos:
            assert "description" in combo
            assert len(combo["description"]) > 0

    def test_combinations_have_two_archetypes(self):
        """Each combination is a blend of exactly 2 archetypes."""
        combos = get_archetype_combinations()
        for combo in combos:
            assert len(combo["archetypes"]) == 2, (
                f"Combination '{combo.get('name', '?')}' has "
                f"{len(combo['archetypes'])} archetypes, expected 2"
            )

    def test_no_duplicate_combinations(self):
        """No two combinations have the same pair of archetypes."""
        combos = get_archetype_combinations()
        seen = set()
        for combo in combos:
            pair = tuple(sorted(combo["archetypes"]))
            assert pair not in seen, (
                f"Duplicate combination found: {pair}"
            )
            seen.add(pair)
