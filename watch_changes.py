#!/usr/bin/env python3
"""
File System Watcher for EmpathyBot Project
Monitors the project directory for real-time changes and automatically logs them.
"""

import time
import threading
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from project_logger import ProjectLogger

class ProjectChangeHandler(FileSystemEventHandler):
    """Handles file system events and triggers logging."""

    def __init__(self, logger: ProjectLogger, debounce_seconds: float = 2.0):
        super().__init__()
        self.logger = logger
        self.debounce_seconds = debounce_seconds
        self.pending_update = False
        self.update_timer = None

    def _schedule_update(self):
        """Schedule a log update with debouncing to avoid excessive updates."""
        if self.update_timer:
            self.update_timer.cancel()

        self.update_timer = threading.Timer(self.debounce_seconds, self._perform_update)
        self.update_timer.start()

    def _perform_update(self):
        """Perform the actual log update."""
        try:
            print(f"\n🔄 Change detected at {time.strftime('%H:%M:%S')}")
            self.logger.update_project_log()
        except Exception as e:
            print(f"❌ Error updating log: {e}")
        finally:
            self.update_timer = None

    def on_modified(self, event):
        if not event.is_directory:
            # Check if it's a file we care about
            file_path = Path(event.src_path)
            if not self.logger._should_ignore(file_path):
                self._schedule_update()

    def on_created(self, event):
        if not event.is_directory:
            file_path = Path(event.src_path)
            if not self.logger._should_ignore(file_path):
                self._schedule_update()

    def on_deleted(self, event):
        if not event.is_directory:
            file_path = Path(event.src_path)
            if not self.logger._should_ignore(file_path):
                self._schedule_update()

    def on_moved(self, event):
        if not event.is_directory:
            file_path = Path(event.dest_path if hasattr(event, 'dest_path') else event.src_path)
            if not self.logger._should_ignore(file_path):
                self._schedule_update()

class ProjectWatcher:
    """Main file system watcher for the project."""

    def __init__(self, project_root: str = None):
        self.logger = ProjectLogger(project_root)
        self.observer = Observer()
        self.handler = ProjectChangeHandler(self.logger)

    def start_watching(self):
        """Start watching the project directory for changes."""
        print("🚀 Starting EmpathyBot Project Watcher...")
        print(f"📁 Monitoring: {self.logger.project_root}")
        print("📋 Logs will be saved to: project_logs/")
        print("⚡ Press Ctrl+C to stop watching\n")

        # Create initial snapshot
        self.logger.update_project_log()

        # Set up file system monitoring
        self.observer.schedule(
            self.handler,
            str(self.logger.project_root),
            recursive=True
        )

        try:
            self.observer.start()
            print("👀 Watching for changes... (real-time logging enabled)")

            while True:
                time.sleep(1)

        except KeyboardInterrupt:
            print("\n🛑 Stopping watcher...")
            self.observer.stop()

        self.observer.join()
        print("✅ Project watcher stopped.")

def main():
    """Main entry point for the watcher."""
    try:
        watcher = ProjectWatcher()
        watcher.start_watching()
    except Exception as e:
        print(f"❌ Error starting watcher: {e}")

if __name__ == "__main__":
    main()