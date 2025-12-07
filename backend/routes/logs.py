"""
API routes for project logging system.
Provides endpoints to access project change logs via REST API.
"""

from fastapi import APIRouter, HTTPException
from typing import Dict, List, Any, Optional
from utils.project_integration import BackendProjectLogger
from utils.logger_config import logger

logs_router = APIRouter()
project_logger = BackendProjectLogger()

@logs_router.get("/changes")
async def get_recent_changes(limit: int = 50) -> Dict[str, Any]:
    """Get recent project changes."""
    try:
        changes = project_logger.get_recent_changes(limit=limit)
        return {
            "success": True,
            "changes": changes,
            "count": len(changes)
        }
    except Exception as e:
        logger.error(f"Error fetching changes: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch changes")

@logs_router.get("/stats")
async def get_project_stats() -> Dict[str, Any]:
    """Get project statistics."""
    try:
        stats = project_logger.get_project_stats()
        change_stats = project_logger.get_change_statistics()

        return {
            "success": True,
            "project_stats": stats,
            "change_stats": change_stats
        }
    except Exception as e:
        logger.error(f"Error fetching stats: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch statistics")

@logs_router.get("/summary")
async def get_project_summary() -> Dict[str, str]:
    """Get human-readable project summary."""
    try:
        summary = project_logger.get_change_summary()
        return {
            "success": True,
            "summary": summary
        }
    except Exception as e:
        logger.error(f"Error fetching summary: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch summary")

@logs_router.get("/files/{file_path:path}/history")
async def get_file_history(file_path: str) -> Dict[str, Any]:
    """Get change history for a specific file."""
    try:
        history = project_logger.get_file_history(file_path)
        return {
            "success": True,
            "file_path": file_path,
            "history": history,
            "change_count": len(history)
        }
    except Exception as e:
        logger.error(f"Error fetching file history: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch file history")

@logs_router.get("/health")
async def logs_health_check() -> Dict[str, str]:
    """Health check for the logging system."""
    return {
        "status": "healthy",
        "service": "project_logging",
        "message": "Project logging system is operational"
    }