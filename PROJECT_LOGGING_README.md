# EmpathyBot Project Logging System

A comprehensive logging system that tracks all changes in your EmpathyBot project, maintaining detailed logs of file modifications, additions, and deletions.

## 🚀 Quick Start

### 1. Setup (One-time)
```bash
python setup_logging.py
```

### 2. Manual Logging
```bash
# Run once to scan for changes
python project_logger.py
```

### 3. Real-time Monitoring
```bash
# Monitor changes in real-time
python watch_changes.py
```

### 4. Windows Users (Convenience)
```bash
# Use batch files for easy access
start_logging.bat      # One-time scan
start_watching.bat     # Real-time monitoring
```

### 5. Unix/Mac Users (Convenience)
```bash
# Use shell scripts
./start_logging.sh     # One-time scan
./start_watching.sh    # Real-time monitoring
```

## 📂 What Gets Logged

The system tracks:
- ✅ **File additions** - New files in the project
- ✅ **File modifications** - Changes to existing files
- ✅ **File deletions** - Removed files
- ✅ **File metadata** - Size changes, timestamps
- ✅ **Project statistics** - Total files, project size

### Ignored Files/Directories
- `__pycache__`, `.git`, `node_modules`
- `.env`, `*.pyc`, `*.log`, `.DS_Store`
- `project_logs`, `.vscode`, `.idea`
- `*.tmp`, `*.temp`, `.cache`

## 📋 Log Files Structure

All logs are saved in the `project_logs/` directory:

```
project_logs/
├── changes.json      # Detailed change history (JSON)
├── snapshots.json    # Project state snapshots (JSON)
└── summary.md        # Human-readable summary (Markdown)
```

### Changes Log Format
```json
{
  "file_path": "backend/main.py",
  "change_type": "modified",
  "timestamp": "2025-01-15T10:30:00",
  "old_hash": "abc123...",
  "new_hash": "def456...",
  "old_size": 1024,
  "new_size": 1150,
  "diff_summary": "File modified: backend/main.py"
}
```

## 🌐 Web Interface

Access logs through the FastAPI backend:

### API Endpoints
- `GET /api/logs/changes` - Recent changes
- `GET /api/logs/stats` - Project statistics
- `GET /api/logs/summary` - Human-readable summary
- `GET /api/logs/files/{path}/history` - File-specific history

### Frontend Component
Use the `ProjectLogs` React component to view logs in the web interface.

## ⚙️ Advanced Features

### Git Integration
The system automatically sets up Git hooks to log changes on commits.

### Real-time Monitoring
The file watcher provides real-time logging with debouncing to avoid excessive updates.

### Backend Integration
Access logs programmatically through the FastAPI backend integration.

## 🔧 Configuration

### Ignore Patterns
Edit `project_logger.py` to modify the `ignore_patterns` set:

```python
self.ignore_patterns = {
    '__pycache__', '.git', 'node_modules',
    # Add your custom patterns here
}
```

### Debounce Settings
Adjust real-time monitoring sensitivity in `watch_changes.py`:

```python
def __init__(self, logger: ProjectLogger, debounce_seconds: float = 2.0):
    # Increase debounce_seconds to reduce sensitivity
```

## 📊 Usage Examples

### View Recent Changes
```python
from backend.utils.project_integration import BackendProjectLogger

logger = BackendProjectLogger()
changes = logger.get_recent_changes(limit=10)
```

### Get Project Statistics
```python
stats = logger.get_project_stats()
print(f"Total files: {stats['total_files']}")
print(f"Project size: {stats['total_size']} bytes")
```

### Monitor Specific File
```python
history = logger.get_file_history("backend/main.py")
for change in history:
    print(f"{change['timestamp']}: {change['change_type']}")
```

## 🚨 Troubleshooting

### Common Issues

**1. Permission Errors**
```bash
# Ensure proper permissions on Unix systems
chmod +x start_logging.sh
chmod +x start_watching.sh
```

**2. Missing Dependencies**
```bash
# Install required packages
pip install -r requirements_logger.txt
```

**3. Git Hooks Not Working**
```bash
# Manually check Git hooks
ls -la .git/hooks/
```

**4. File Watcher Not Working**
- Check if `watchdog` is installed
- Ensure you're in the project root directory
- Try reducing `debounce_seconds` for more sensitivity

### Debug Mode
Add debug logging to see detailed operation:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📈 Performance

### Optimization Tips
- The system ignores common cache/temp directories
- File watching uses debouncing to reduce overhead
- JSON logs are rotated when they become too large
- Hash calculations are optimized for performance

### Resource Usage
- **Memory**: ~10-50MB depending on project size
- **CPU**: Minimal impact, spikes only during scans
- **Storage**: ~1-10MB for logs (varies by activity)

## 🔐 Privacy & Security

- No sensitive data is logged (follows ignore patterns)
- File contents are not stored (only hashes)
- Local storage only (no external transmissions)
- Git hooks respect `.gitignore` patterns

## 🤝 Contributing

To extend the logging system:

1. **Add new change types** in `FileChange` dataclass
2. **Extend ignore patterns** for new file types
3. **Add API endpoints** in `routes/logs.py`
4. **Enhance frontend** in `ProjectLogs.jsx`

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure proper file permissions
4. Contact: paleriyapratham@gmail.com

---

**Made with ❤️ for the EmpathyBot project**