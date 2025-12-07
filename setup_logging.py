#!/usr/bin/env python3
"""
Setup script for EmpathyBot Project Logging System
"""

import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Install required packages for the logging system."""
    print("📦 Installing requirements for project logging...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements_logger.txt"
        ])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def create_scripts():
    """Create convenient scripts for different platforms."""

    # Windows batch files
    with open("start_logging.bat", "w") as f:
        f.write("""@echo off
echo Starting EmpathyBot Project Logger...
python project_logger.py
pause
""")

    with open("start_watching.bat", "w") as f:
        f.write("""@echo off
echo Starting EmpathyBot Project Watcher...
python watch_changes.py
""")

    # Unix shell scripts
    with open("start_logging.sh", "w") as f:
        f.write("""#!/bin/bash
echo "Starting EmpathyBot Project Logger..."
python3 project_logger.py
""")

    with open("start_watching.sh", "w") as f:
        f.write("""#!/bin/bash
echo "Starting EmpathyBot Project Watcher..."
python3 watch_changes.py
""")

    # Make shell scripts executable on Unix systems
    if os.name != 'nt':
        os.chmod("start_logging.sh", 0o755)
        os.chmod("start_watching.sh", 0o755)

    print("✅ Convenience scripts created!")

def setup_git_hooks():
    """Set up Git hooks for automatic logging (if Git is available)."""
    git_dir = Path(".git")
    if not git_dir.exists():
        print("⚠️  Git repository not found. Skipping Git hooks setup.")
        return

    hooks_dir = git_dir / "hooks"
    hooks_dir.mkdir(exist_ok=True)

    # Pre-commit hook
    pre_commit = hooks_dir / "pre-commit"
    with open(pre_commit, "w") as f:
        f.write("""#!/usr/bin/env python3
# Auto-generated Git pre-commit hook for EmpathyBot project logging

import subprocess
import sys
import os

# Change to the project root directory
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    # Run the project logger
    result = subprocess.run([sys.executable, "project_logger.py"],
                          capture_output=True, text=True)

    if result.returncode == 0:
        print("📝 Project changes logged successfully")
    else:
        print(f"⚠️  Project logger warning: {result.stderr}")

except Exception as e:
    print(f"❌ Error running project logger: {e}")

# Continue with the commit regardless of logging status
sys.exit(0)
""")

    # Make hook executable on Unix systems
    if os.name != 'nt':
        os.chmod(pre_commit, 0o755)

    print("✅ Git hooks configured!")

def main():
    """Main setup function."""
    print("🚀 Setting up EmpathyBot Project Logging System...")
    print("=" * 50)

    # Install requirements
    if not install_requirements():
        print("❌ Setup failed at requirements installation.")
        return

    # Create convenience scripts
    create_scripts()

    # Setup Git hooks
    setup_git_hooks()

    print("\n" + "=" * 50)
    print("✅ Setup completed successfully!")
    print("\n📖 How to use:")
    print("  • Run 'python project_logger.py' for one-time scan")
    print("  • Run 'python watch_changes.py' for real-time monitoring")
    print("  • On Windows: Use .bat files for convenience")
    print("  • On Unix/Mac: Use .sh files for convenience")
    print("\n📂 Logs will be saved in 'project_logs/' directory")
    print("  • changes.json - Detailed change history")
    print("  • snapshots.json - Project state snapshots")
    print("  • summary.md - Human-readable summary")

if __name__ == "__main__":
    main()