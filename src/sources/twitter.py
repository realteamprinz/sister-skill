"""Twitter/X source extractor.

Captures the unfiltered opinion layer: hot takes, ratio energy,
quote-tweet commentary style, thread-building voice, and the
specific brand of wit that only shows up in tweet-length constraints.
"""

from __future__ import annotations

from typing import Any

from .base import DataPoint, Source


class TwitterSource(Source):
    """Extract personality data from Twitter/X content."""

    source_type = "twitter"

    def extract(self, profile_or_tweets: Any, **kwargs) -> list[DataPoint]:
        """Extract personality data from Twitter content.

        Args:
            profile_or_tweets: A Twitter handle (str starting with @),
                a profile URL, or a list of tweet dicts/strings.
            **kwargs:
                include_replies (bool): Analyze reply style. Default True.
                include_quotes (bool): Analyze quote-tweet voice. Default True.
                max_tweets (int): Maximum tweets to process. Default 200.

        Returns:
            DataPoints covering voice, humor, emotional intelligence,
            and content personality dimensions.
        """
        include_replies = kwargs.get("include_replies", True)
        include_quotes = kwargs.get("include_quotes", True)
        max_tweets = kwargs.get("max_tweets", 200)

        tweets = self._resolve_tweets(profile_or_tweets, max_tweets)
        points: list[DataPoint] = []

        # Separate tweet types
        originals = [t for t in tweets if t.get("type") == "original"]
        replies = [t for t in tweets if t.get("type") == "reply"]
        quotes = [t for t in tweets if t.get("type") == "quote"]
        threads = self._detect_threads(originals)

        points.extend(self._extract_take_style(originals))
        points.extend(self._extract_thread_voice(threads))

        if include_replies:
            points.extend(self._extract_reply_energy(replies))
        if include_quotes:
            points.extend(self._extract_quote_commentary(quotes))

        points.extend(self._extract_ratio_behavior(tweets))

        return self._tag_points(points)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _resolve_tweets(self, profile_or_tweets: Any, max_tweets: int) -> list[dict]:
        """Fetch or normalize tweets into list of dicts."""
        if isinstance(profile_or_tweets, str):
            # TODO: Twitter API v2 integration
            return [{"text": f"[PLACEHOLDER for {profile_or_tweets}]", "type": "original"}]
        if isinstance(profile_or_tweets, list):
            normalized = []
            for t in profile_or_tweets[:max_tweets]:
                if isinstance(t, str):
                    normalized.append({"text": t, "type": "original"})
                elif isinstance(t, dict):
                    normalized.append(t)
            return normalized
        return []

    def _detect_threads(self, originals: list[dict]) -> list[list[dict]]:
        """Group sequential tweets into threads."""
        # TODO: Thread detection via reply-chain or timestamp proximity
        return []

    def _extract_take_style(self, originals: list[dict]) -> list[DataPoint]:
        """Classify hot-take energy: measured, spicy, nuclear, ironic."""
        # TODO: Opinion strength classifier
        return [
            DataPoint(
                dimension="content_personality",
                field_name="take_temperature",
                value="unknown",
                confidence=0.0,
                source_ref="twitter_originals",
            ),
            DataPoint(
                dimension="humor_style",
                field_name="tweet_wit_type",
                value="unknown",
                confidence=0.0,
                source_ref="twitter_originals",
            ),
        ]

    def _extract_thread_voice(self, threads: list) -> list[DataPoint]:
        """Detect thread-building style: essayist, list-maker, storyteller."""
        # TODO: Thread structure classifier
        return [
            DataPoint(
                dimension="voice_language",
                field_name="thread_style",
                value="unknown",
                confidence=0.0,
                source_ref="twitter_threads",
            ),
        ]

    def _extract_reply_energy(self, replies: list[dict]) -> list[DataPoint]:
        """Detect reply tone: supportive, snarky, debater, cheerleader."""
        # TODO: Reply tone classifier
        return [
            DataPoint(
                dimension="group_chat_energy",
                field_name="reply_energy",
                value="unknown",
                confidence=0.0,
                source_ref="twitter_replies",
            ),
        ]

    def _extract_quote_commentary(self, quotes: list[dict]) -> list[DataPoint]:
        """Detect quote-tweet style: amplifier, commentator, roaster."""
        # TODO: QT style classifier
        return [
            DataPoint(
                dimension="humor_style",
                field_name="quote_tweet_style",
                value="unknown",
                confidence=0.0,
                source_ref="twitter_quotes",
            ),
        ]

    def _extract_ratio_behavior(self, tweets: list[dict]) -> list[DataPoint]:
        """Detect behavior under ratio: doubles-down, deletes, jokes."""
        # TODO: Controversy response pattern detection
        return [
            DataPoint(
                dimension="emotional_intelligence",
                field_name="conflict_response",
                value="unknown",
                confidence=0.0,
                source_ref="twitter_ratios",
            ),
        ]
