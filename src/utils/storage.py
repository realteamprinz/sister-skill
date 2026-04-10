"""File-based storage for sister profiles and distillation logs.

Stores everything as JSON files in a structured directory layout:

    base_path/
        sisters/
            {name}/
                profile.json
                profile.md
                logs/
                    2024-01-15T10-30-00.json
                    ...
"""

from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


class SisterStorage:
    """Manage file-based storage for sister profiles and logs."""

    def __init__(self, base_path: str | Path | None = None):
        """Initialize storage.

        Args:
            base_path: Root directory for all storage. Defaults to
                ~/.sister-skill/
        """
        if base_path is None:
            base_path = Path.home() / ".sister-skill"
        self.base_path = Path(base_path)
        self.sisters_path = self.base_path / "sisters"
        self._ensure_dirs()

    def save_profile(self, name: str, profile: dict) -> Path:
        """Save a sister's profile to disk.

        Args:
            name: The sister's name (used as directory name).
            profile: Complete profile dict.

        Returns:
            Path to the saved profile.json file.
        """
        sister_dir = self._sister_dir(name)
        profile_path = sister_dir / "profile.json"

        with open(profile_path, "w", encoding="utf-8") as f:
            json.dump(profile, f, indent=2, ensure_ascii=False)

        return profile_path

    def save_profile_markdown(self, name: str, markdown: str) -> Path:
        """Save the rendered Markdown profile.

        Args:
            name: The sister's name.
            markdown: Rendered SISTER-PROFILE.md content.

        Returns:
            Path to the saved .md file.
        """
        sister_dir = self._sister_dir(name)
        md_path = sister_dir / "SISTER-PROFILE.md"

        with open(md_path, "w", encoding="utf-8") as f:
            f.write(markdown)

        return md_path

    def load_profile(self, name: str) -> dict | None:
        """Load a sister's profile from disk.

        Args:
            name: The sister's name.

        Returns:
            Profile dict, or None if not found.
        """
        profile_path = self._sister_dir(name) / "profile.json"
        if not profile_path.exists():
            return None

        with open(profile_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def append_log(self, name: str, entry: dict) -> Path:
        """Append a distillation log entry.

        Args:
            name: The sister's name.
            entry: Log entry dict (source_type, data_points, timestamp, etc.)

        Returns:
            Path to the saved log file.
        """
        logs_dir = self._sister_dir(name) / "logs"
        logs_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%S")
        log_path = logs_dir / f"{timestamp}.json"

        # Avoid overwriting if multiple logs in same second
        counter = 0
        while log_path.exists():
            counter += 1
            log_path = logs_dir / f"{timestamp}_{counter}.json"

        entry["logged_at"] = datetime.utcnow().isoformat()

        with open(log_path, "w", encoding="utf-8") as f:
            json.dump(entry, f, indent=2, ensure_ascii=False)

        return log_path

    def get_logs(self, name: str) -> list[dict]:
        """Retrieve all distillation logs for a sister.

        Args:
            name: The sister's name.

        Returns:
            List of log entry dicts, sorted by timestamp.
        """
        logs_dir = self._sister_dir(name) / "logs"
        if not logs_dir.exists():
            return []

        logs = []
        for log_file in sorted(logs_dir.glob("*.json")):
            with open(log_file, "r", encoding="utf-8") as f:
                try:
                    logs.append(json.load(f))
                except json.JSONDecodeError:
                    continue

        return logs

    def list_sisters(self) -> list[str]:
        """List all stored sister names.

        Returns:
            List of sister name strings.
        """
        if not self.sisters_path.exists():
            return []

        return sorted([
            d.name for d in self.sisters_path.iterdir()
            if d.is_dir() and (d / "profile.json").exists()
        ])

    def delete_sister(self, name: str) -> bool:
        """Delete all data for a sister.

        Args:
            name: The sister's name.

        Returns:
            True if deleted, False if not found.
        """
        import shutil

        sister_dir = self._sister_dir(name, create=False)
        if not sister_dir.exists():
            return False

        shutil.rmtree(sister_dir)
        return True

    def get_sister_summary(self, name: str) -> dict | None:
        """Get a brief summary of a sister's profile.

        Args:
            name: The sister's name.

        Returns:
            Summary dict with name, archetype, data points, last updated.
        """
        profile = self.load_profile(name)
        if profile is None:
            return None

        return {
            "name": profile.get("meta", {}).get("name", name),
            "archetype": profile.get("archetype", {}).get("name", "Undetermined"),
            "emoji": profile.get("archetype", {}).get("emoji", ""),
            "data_points": profile.get("meta", {}).get("data_point_count", 0),
            "last_updated": profile.get("meta", {}).get("last_updated", "never"),
            "sources": profile.get("meta", {}).get("sources_used", []),
        }

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _sister_dir(self, name: str, create: bool = True) -> Path:
        """Get or create the directory for a sister."""
        safe_name = self._sanitize_name(name)
        d = self.sisters_path / safe_name
        if create:
            d.mkdir(parents=True, exist_ok=True)
        return d

    def _ensure_dirs(self) -> None:
        """Ensure base directory structure exists."""
        self.sisters_path.mkdir(parents=True, exist_ok=True)

    def _sanitize_name(self, name: str) -> str:
        """Sanitize a name for use as a directory name."""
        safe = "".join(c if c.isalnum() or c in "-_ " else "" for c in name)
        return safe.strip().replace(" ", "_").lower()
