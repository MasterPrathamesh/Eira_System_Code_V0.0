#!/usr/bin/env python3
"""
Project Change Logger for EmpathyBot
Tracks all changes in the project and maintains comprehensive logs.
"""

import os
import json
import hashlib
import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import difflib

@dataclass
class FileChange:
    """Represents a single file change."""
    file_path: str
    change_type: str  # 'added', 'modified', 'deleted'
    timestamp: str
    old_hash: Optional[str]
    new_hash: Optional[str]
    old_size: Optional[int]
    new_size: Optional[int]
    diff_summary: Optional[str]

@dataclass
class ProjectSnapshot:
    """Represents a complete project state snapshot."""
    timestamp: str
    files: Dict[str, str]  # file_path -> hash
    file_sizes: Dict[str, int]  # file_path -> size
    total_files: int
    total_size: int

class ProjectLogger:
    """Main project logging system."""

    def __init__(self, project_root: str = None):
        self.project_root = Path(project_root) if project_root else Path.cwd()
        self.logs_dir = self.project_root / "project_logs"
        self.logs_dir.mkdir(exist_ok=True)

        # Log files
        self.changes_log = self.logs_dir / "changes.json"
        self.snapshots_log = self.logs_dir / "snapshots.json"
        self.summary_log = self.logs_dir / "summary.md"

        # Ignore patterns
        self.ignore_patterns = {
            '__pycache__', '.git', 'node_modules', '.env', '*.pyc',
            '*.log', '.DS_Store', 'project_logs', '.vscode', '.idea',
            '*.tmp', '*.temp', '.cache'
        }

        # Initialize logs if they don't exist
        self._initialize_logs()

    def _initialize_logs(self):
        """Initialize log files if they don't exist."""
        if not self.changes_log.exists():
            with open(self.changes_log, 'w') as f:
                json.dump([], f, indent=2)

        if not self.snapshots_log.exists():
            with open(self.snapshots_log, 'w') as f:
                json.dump([], f, indent=2)

    def _should_ignore(self, file_path: Path) -> bool:
        """Check if file should be ignored."""
        path_str = str(file_path)
        for pattern in self.ignore_patterns:
            if pattern in path_str or file_path.name.startswith('.'):
                return True
        return False

    def _get_file_hash(self, file_path: Path) -> str:
        """Get MD5 hash of file content."""
        try:
            with open(file_path, 'rb') as f:
                return hashlib.md5(f.read()).hexdigest()
        except Exception:
            return ""

    def _get_file_content(self, file_path: Path) -> str:
        """Get file content as string."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception:
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read()
            except Exception:
                return ""

    def _generate_diff(self, old_content: str, new_content: str) -> str:
        """Generate a diff summary between old and new content."""
        diff = list(difflib.unified_diff(
            old_content.splitlines(keepends=True),
            new_content.splitlines(keepends=True),
            n=3
        ))
        return ''.join(diff[:50])  # Limit diff size

    def scan_project(self) -> Dict[str, Any]:
        """Scan the entire project and return current state."""
        files = {}
        file_sizes = {}
        total_size = 0

        for root, dirs, filenames in os.walk(self.project_root):
            # Skip ignored directories
            dirs[:] = [d for d in dirs if not self._should_ignore(Path(root) / d)]

            for filename in filenames:
                file_path = Path(root) / filename

                if self._should_ignore(file_path):
                    continue

                relative_path = str(file_path.relative_to(self.project_root))
                file_hash = self._get_file_hash(file_path)
                file_size = file_path.stat().st_size

                files[relative_path] = file_hash
                file_sizes[relative_path] = file_size
                total_size += file_size

        return {
            'files': files,
            'file_sizes': file_sizes,
            'total_files': len(files),
            'total_size': total_size
        }

    def create_snapshot(self) -> ProjectSnapshot:
        """Create a snapshot of the current project state."""
        current_state = self.scan_project()

        snapshot = ProjectSnapshot(
            timestamp=datetime.datetime.now().isoformat(),
            files=current_state['files'],
            file_sizes=current_state['file_sizes'],
            total_files=current_state['total_files'],
            total_size=current_state['total_size']
        )

        # Save snapshot
        snapshots = self._load_snapshots()
        snapshots.append(asdict(snapshot))

        with open(self.snapshots_log, 'w') as f:
            json.dump(snapshots, f, indent=2)

        return snapshot

    def _load_snapshots(self) -> List[Dict]:
        """Load existing snapshots."""
        try:
            with open(self.snapshots_log, 'r') as f:
                return json.load(f)
        except Exception:
            return []

    def _load_changes(self) -> List[Dict]:
        """Load existing changes."""
        try:
            with open(self.changes_log, 'r') as f:
                return json.load(f)
        except Exception:
            return []

    def detect_changes(self) -> List[FileChange]:
        """Detect changes since last snapshot."""
        snapshots = self._load_snapshots()

        if not snapshots:
            # First run - create initial snapshot
            self.create_snapshot()
            return []

        last_snapshot = snapshots[-1]
        current_state = self.scan_project()
        changes = []

        # Check for modified and deleted files
        for file_path, old_hash in last_snapshot['files'].items():
            current_hash = current_state['files'].get(file_path)

            if current_hash is None:
                # File deleted
                changes.append(FileChange(
                    file_path=file_path,
                    change_type='deleted',
                    timestamp=datetime.datetime.now().isoformat(),
                    old_hash=old_hash,
                    new_hash=None,
                    old_size=last_snapshot['file_sizes'].get(file_path),
                    new_size=None,
                    diff_summary=None
                ))
            elif current_hash != old_hash:
                # File modified
                try:
                    old_content = ""  # We don't store old content, so diff will be limited
                    new_content = self._get_file_content(self.project_root / file_path)
                    diff_summary = f"File modified: {file_path}"
                except Exception:
                    diff_summary = f"File modified: {file_path} (content not readable)"

                changes.append(FileChange(
                    file_path=file_path,
                    change_type='modified',
                    timestamp=datetime.datetime.now().isoformat(),
                    old_hash=old_hash,
                    new_hash=current_hash,
                    old_size=last_snapshot['file_sizes'].get(file_path),
                    new_size=current_state['file_sizes'].get(file_path),
                    diff_summary=diff_summary
                ))

        # Check for new files
        for file_path, current_hash in current_state['files'].items():
            if file_path not in last_snapshot['files']:
                changes.append(FileChange(
                    file_path=file_path,
                    change_type='added',
                    timestamp=datetime.datetime.now().isoformat(),
                    old_hash=None,
                    new_hash=current_hash,
                    old_size=None,
                    new_size=current_state['file_sizes'].get(file_path),
                    diff_summary=f"New file: {file_path}"
                ))

        return changes

    def log_changes(self, changes: List[FileChange]):
        """Log changes to the changes file."""
        if not changes:
            return

        existing_changes = self._load_changes()

        for change in changes:
            existing_changes.append(asdict(change))

        with open(self.changes_log, 'w') as f:
            json.dump(existing_changes, f, indent=2)

    def update_project_log(self):
        """Main method to update the project log."""
        print("🔍 Scanning project for changes...")

        # Detect changes
        changes = self.detect_changes()

        if changes:
            print(f"📝 Found {len(changes)} changes:")
            for change in changes:
                print(f"  {change.change_type.upper()}: {change.file_path}")

            # Log changes
            self.log_changes(changes)

            # Create new snapshot
            self.create_snapshot()

            # Update summary
            self.generate_summary()

            print("✅ Project log updated successfully!")
        else:
            print("✅ No changes detected.")

    def generate_summary(self):
        """Generate a human-readable summary of all changes."""
        changes = self._load_changes()
        snapshots = self._load_snapshots()

        if not changes and not snapshots:
            return

        summary_content = []
        summary_content.append("# EmpathyBot Project Change Log\n")
        summary_content.append(f"Last updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        # Project overview
        if snapshots:
            latest_snapshot = snapshots[-1]
            summary_content.append("## 📊 Project Overview\n")
            summary_content.append(f"- **Total Files**: {latest_snapshot['total_files']}\n")
            summary_content.append(f"- **Project Size**: {latest_snapshot['total_size']:,} bytes\n")
            summary_content.append(f"- **Last Snapshot**: {latest_snapshot['timestamp']}\n\n")

        # Recent changes
        if changes:
            summary_content.append("## 📝 Recent Changes\n")

            # Group changes by date
            changes_by_date = {}
            for change in changes[-50:]:  # Show last 50 changes
                date = change['timestamp'][:10]
                if date not in changes_by_date:
                    changes_by_date[date] = []
                changes_by_date[date].append(change)

            for date, day_changes in sorted(changes_by_date.items(), reverse=True):
                summary_content.append(f"### {date}\n")

                for change in day_changes:
                    icon = {'added': '➕', 'modified': '✏️', 'deleted': '❌'}[change['change_type']]
                    summary_content.append(f"- {icon} **{change['change_type'].title()}**: `{change['file_path']}`\n")

                    if change['diff_summary']:
                        summary_content.append(f"  - {change['diff_summary'][:100]}...\n")

                summary_content.append("\n")

        # Statistics
        if changes:
            summary_content.append("## 📈 Change Statistics\n")

            change_types = {}
            for change in changes:
                change_type = change['change_type']
                change_types[change_type] = change_types.get(change_type, 0) + 1

            for change_type, count in change_types.items():
                summary_content.append(f"- **{change_type.title()}**: {count}\n")

            summary_content.append(f"\n**Total Changes**: {len(changes)}\n\n")

        # Write summary
        with open(self.summary_log, 'w') as f:
            f.write(''.join(summary_content))

def main():
    """Main entry point for the logger."""
    logger = ProjectLogger()
    logger.update_project_log()

if __name__ == "__main__":
    main()