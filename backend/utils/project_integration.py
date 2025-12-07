"""
Backend integration for project logging system.
Integrates with the FastAPI backend to provide web-based log access.
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

class BackendProjectLogger:
    """Integration class for accessing project logs from the backend."""

    def __init__(self, project_root: str = None):
        if project_root:
            self.project_root = Path(project_root)
        else:
            # Navigate from backend to project root
            self.project_root = Path(__file__).parent.parent.parent

        self.logs_dir = self.project_root / "project_logs"

    def get_recent_changes(self, limit: int = 50) -> List[Dict]:
        """Get recent changes from the log."""
        changes_file = self.logs_dir / "changes.json"

        if not changes_file.exists():
            return []

        try:
            with open(changes_file, 'r') as f:
                changes = json.load(f)
                return changes[-limit:] if changes else []
        except Exception:
            return []

    def get_project_stats(self) -> Dict[str, Any]:
        """Get project statistics."""
        snapshots_file = self.logs_dir / "snapshots.json"

        if not snapshots_file.exists():
            return {}

        try:
            with open(snapshots_file, 'r') as f:
                snapshots = json.load(f)

                if not snapshots:
                    return {}

                latest = snapshots[-1]
                return {
                    'total_files': latest.get('total_files', 0),
                    'total_size': latest.get('total_size', 0),
                    'last_updated': latest.get('timestamp', ''),
                    'total_snapshots': len(snapshots)
                }
        except Exception:
            return {}

    def get_change_summary(self) -> str:
        """Get the human-readable change summary."""
        summary_file = self.logs_dir / "summary.md"

        if not summary_file.exists():
            return "No changes logged yet."

        try:
            with open(summary_file, 'r') as f:
                return f.read()
        except Exception:
            return "Error reading summary."

    def get_file_history(self, file_path: str) -> List[Dict]:
        """Get change history for a specific file."""
        changes = self.get_recent_changes(limit=1000)  # Get more for file-specific search

        file_changes = []
        for change in changes:
            if change.get('file_path') == file_path:
                file_changes.append(change)

        return file_changes

    def get_change_statistics(self) -> Dict[str, int]:
        """Get statistics about changes."""
        changes = self.get_recent_changes(limit=1000)

        stats = {
            'total_changes': len(changes),
            'added': 0,
            'modified': 0,
            'deleted': 0
        }

        for change in changes:
            change_type = change.get('change_type', '')
            if change_type in stats:
                stats[change_type] += 1

        return stats