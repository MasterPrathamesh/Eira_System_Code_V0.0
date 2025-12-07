
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from agents.genrator_agent import GeneratorAgent
from agents.memory_agent import MemoryAgent
from components.auth_utils import get_user_id
from components.crisis_utils import CrisisInterventionSystem
from components.mongo_utils import fetch_core, get_therapy_statistics
from components.redis_utils import get_core, set_core, get_therapy_state
from utils.logger_config import logger

bot_router = APIRouter()

class ChatInput(BaseModel):
    """Pydantic class for chat input."""
    message: str
    chat_history: list[dict]
    therapy_mode: bool = False  # Optional: explicit therapy mode request

@bot_router.post("/chat")
async def chat(data: ChatInput, user_id: str = Depends(get_user_id)):
    """Enhanced chat endpoint with therapy capabilities."""
    logger.info(
        "Message received:",
        extra={
            "user_message": data.message,
            "user_id": user_id,
            "therapy_mode": data.therapy_mode
        }
    )

    try:
        # Get core memory
        core_memory = get_core(user_id=user_id)
        if not core_memory:
            core_memory = fetch_core(user_id=user_id)
            if not core_memory:
                raise HTTPException(status_code=404, detail="Core memory not found")
            set_core(core=core_memory, user_id=user_id)

        chat_history = data.chat_history

        # Crisis detection - run first for safety
        crisis_system = CrisisInterventionSystem(user_id)
        crisis_level, crisis_indicators = crisis_system.assess_crisis_level(
            data.message, chat_history
        )
        
        # Handle high-risk crisis situations immediately
        if crisis_level >= 4:
            crisis_response = crisis_system.generate_crisis_response(crisis_level, crisis_indicators)
            safety_plan = crisis_system.create_safety_plan({"core_memory": core_memory})
            
            await crisis_system.log_crisis_event(crisis_response, data.message)
            
            return {
                "success": True,
                "type": "crisis_intervention",
                "crisis_level": crisis_level,
                "crisis_response": crisis_response,
                "safety_plan": safety_plan,
                "grounding_techniques": crisis_system.get_grounding_techniques(),
                "immediate_coping": crisis_system.get_immediate_coping_strategies(),
                "response": f"I'm very concerned about your safety right now. {crisis_response['immediate_actions'][0] if crisis_response['immediate_actions'] else 'Please reach out for immediate help.'}"
            }


        # Run memory agent for all interactions
        memory_agent = MemoryAgent(
            core_memory=core_memory,
            chat_history=chat_history,
            message=data.message,
            user_id=user_id
        )
        memory_response = await memory_agent.run()
        
        if not memory_response["success"]:
            raise HTTPException(status_code=500, detail="MemoryAgent failed to process")
        
        updated_core_memory = memory_response["updated_core_memory"]

        # Use regular generator agent for all interactions
        response = await _run_generator_agent(
            updated_core_memory, chat_history, data.message, user_id
        )

        # Handle crisis alerts from any agent
        if response.get("crisis") or response.get("crisis_level", 0) >= 4:
            crisis_data = response.get("crisis", {})
            response_text = response.get("response") or response.get("output", "")
            return {
                "success": True,
                "type": "crisis_alert",
                "severity": crisis_data.get("severity", crisis_level),
                "crisis_level": crisis_level,
                "response": response_text,
                "emergency_resources": crisis_system.EMERGENCY_RESOURCES
            }
        
        logger.info(
            "Message response:",
            extra={
                "user_message": data.message,
                "response_type": response.get("type", "chat"),
                "user_id": user_id
            }
        )
        
        # Normalize response format - both therapy and generator agents should have consistent format
        response_text = response.get("response") or response.get("output", "")
        
        return {
            "success": True,
            "type": response.get("type", "chat"),
            "response": response_text,
            "crisis_level": crisis_level if crisis_level > 1 else None,
            **{k: v for k, v in response.items() if k not in ["success", "response", "output"]}
        }

    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except ValueError as e:
        logger.warning(
            "Invalid input data",
            extra={
                "error": str(e),
                "user_id": user_id,
                "message_length": len(data.message) if data.message else 0
            }
        )
        raise HTTPException(status_code=400, detail="Invalid input data")
    except Exception as e:
        logger.exception(
            "Unexpected error while processing message",
            extra={
                "exception": str(e),
                "exception_type": type(e).__name__,
                "user_id": user_id,
                "message_preview": data.message[:100] if data.message else ""
            }
        )
        # Return a safe fallback response instead of 500 error
        return {
            "success": True,
            "type": "error_fallback", 
            "response": "I'm experiencing some technical difficulties right now, but I'm still here for you. Could you please try again?",
            "crisis_level": 1
        }


async def _run_generator_agent(core_memory, chat_history, message, user_id):
    """Helper function to run the regular generator agent."""
    generator_agent = GeneratorAgent(
        core_memory=core_memory,
        chat_history=chat_history,
        message=message,
        user_id=user_id
    )
    
    response = await generator_agent.run()
    
    if not response["success"]:
        raise HTTPException(status_code=500, detail="GeneratorAgent failed to process")
    
    return response


@bot_router.get("/therapy-stats")
async def get_therapy_statistics_endpoint(user_id: str = Depends(get_user_id)):
    """Get user's therapy session statistics and progress."""
    try:
        stats = get_therapy_statistics(user_id)
        therapy_state = get_therapy_state(user_id)
        
        return {
            "success": True,
            "statistics": stats,
            "current_state": therapy_state,
            "therapy_available": True
        }
    except Exception as e:
        logger.exception(
            "Error retrieving therapy statistics.",
            extra={
                "exception": e,
                "user_id": user_id
            }
        )
        raise HTTPException(status_code=500, detail="Failed to retrieve therapy statistics")
