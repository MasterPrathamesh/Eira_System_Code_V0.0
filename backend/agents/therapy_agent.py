import json
from datetime import datetime
from typing import Dict, List, Optional, Tuple

from agents.utils.prompt_template import PromptTemplate
from agents.utils.therapy_prompts import (
    assessment_agent_prompt,
    cbt_therapy_prompt,
    dbt_therapy_prompt,
    psychodynamic_therapy_prompt,
    humanistic_therapy_prompt,
    solution_focused_therapy_prompt,
    mindfulness_therapy_prompt,
    crisis_intervention_prompt
)
from agents.utils.therapy_tools import therapy_agent_tools
from components.embedding import get_embedding
from components.mongo_utils import update_therapy_session, get_therapy_history
from components.openai_utils import openai_client
from components.pine_utils import upsert_data, fetch_data
from components.redis_utils import set_therapy_state, get_therapy_state
from utils.constants import OPENAI_MODEL
from utils.logger_config import logger


class TherapyAgent:
    """Advanced therapy agent providing professional counseling across multiple modalities."""
    
    THERAPY_MODALITIES = {
        "cbt": "Cognitive Behavioral Therapy",
        "dbt": "Dialectical Behavior Therapy", 
        "psychodynamic": "Psychodynamic Therapy",
        "humanistic": "Humanistic/Person-Centered Therapy",
        "solution_focused": "Solution-Focused Brief Therapy",
        "mindfulness": "Mindfulness-Based Therapy",
        "crisis": "Crisis Intervention"
    }
    
    MENTAL_HEALTH_CONDITIONS = {
        "depression": ["hopeless", "worthless", "tired", "sleep", "appetite", "interest"],
        "anxiety": ["worry", "panic", "nervous", "afraid", "tense", "restless"],
        "trauma": ["flashback", "nightmare", "avoid", "numb", "hypervigilant"],
        "bipolar": ["manic", "mood swing", "energy", "euphoric", "irritable"],
        "ocd": ["obsess", "compuls", "ritual", "check", "repeat", "intrusive"],
        "adhd": ["focus", "attention", "hyperactive", "impulsive", "distract"],
        "eating_disorder": ["food", "weight", "body", "restrict", "binge", "purge"],
        "substance": ["alcohol", "drug", "addiction", "withdraw", "craving"],
        "personality": ["identity", "relationship", "abandon", "unstable", "intense"],
        "grief": ["loss", "death", "mourning", "bereave", "miss", "gone"]
    }

    def __init__(self, core_memory: Dict, chat_history: List, message: str, user_id: str):
        # Validate inputs
        if not user_id or not isinstance(user_id, str):
            raise ValueError("user_id must be a non-empty string")
        if not message or not isinstance(message, str):
            raise ValueError("message must be a non-empty string")
        if not isinstance(core_memory, dict):
            raise ValueError("core_memory must be a dictionary")
        if not isinstance(chat_history, list):
            raise ValueError("chat_history must be a list")
            
        self.core_memory = core_memory
        self.chat_history = chat_history
        self.message = message[:2000]  # Limit message length
        self.user_id = user_id
        self.therapy_state = get_therapy_state(user_id) or self._initialize_therapy_state()
        self.session_data = {}
        
    def _initialize_therapy_state(self) -> Dict:
        """Initialize therapy state for new users."""
        state = {
            "current_modality": None,
            "session_count": 0,
            "assessment_complete": False,
            "identified_conditions": [],
            "treatment_goals": [],
            "session_notes": [],
            "crisis_level": 0,
            "therapy_readiness": "unknown"
        }
        set_therapy_state(self.user_id, state)
        return state

    def _detect_mental_health_indicators(self, text: str) -> Dict[str, float]:
        """Analyze text for mental health condition indicators."""
        text_lower = text.lower()
        condition_scores = {}
        
        for condition, keywords in self.MENTAL_HEALTH_CONDITIONS.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                condition_scores[condition] = score / len(keywords)
                
        return condition_scores

    def _select_therapy_modality(self, conditions: List[str], user_preferences: Dict) -> str:
        """Select appropriate therapy modality based on conditions and preferences."""
        # Default modality selection logic
        modality_map = {
            "depression": "cbt",
            "anxiety": "cbt", 
            "trauma": "dbt",
            "bipolar": "dbt",
            "ocd": "cbt",
            "eating_disorder": "dbt",
            "substance": "solution_focused",
            "personality": "dbt",
            "grief": "humanistic"
        }
        
        if not conditions:
            return "humanistic"  # Person-centered for general support
            
        # Select based on primary condition
        primary_condition = conditions[0]
        return modality_map.get(primary_condition, "cbt")

    async def _assess_therapy_needs(self) -> Dict:
        """Conduct initial therapy assessment."""
        assessment_template = PromptTemplate(assessment_agent_prompt)
        
        message = [{
            "role": "system",
            "content": assessment_template.format(
                core_memory=self.core_memory,
                chat_history=self.chat_history[-10:],
                current_message=self.message
            )
        }, {
            "role": "user", 
            "content": self.message
        }]
        
        try:
            response = openai_client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=message,
                tools=therapy_agent_tools["assessment"] if "therapy_agent_tools" in globals() else None,
                tool_choice="auto" if "therapy_agent_tools" in globals() else None,
                temperature=0.3
            )
            
            return await self._process_assessment_response(response)
            
        except Exception as e:
            logger.error(f"Assessment failed: {e}", extra={"user_id": self.user_id})
            return {"success": False, "error": str(e)}

    async def _process_assessment_response(self, response) -> Dict:
        """Process assessment agent response and update therapy state."""
        assessment_data = {
            "identified_conditions": [],
            "severity_scores": {},
            "recommended_modality": "humanistic",
            "crisis_level": 0,
            "therapy_goals": []
        }
        
        # Process tool calls from assessment
        for action in response.output:
            if action.type == "function_call":
                function_name = action.name
                args = json.loads(action.arguments)
                
                if function_name == "identify_condition":
                    assessment_data["identified_conditions"].append(args["condition"])
                    assessment_data["severity_scores"][args["condition"]] = args.get("severity", 1)
                    
                elif function_name == "set_crisis_level":
                    assessment_data["crisis_level"] = args["level"]
                    
                elif function_name == "recommend_therapy":
                    assessment_data["recommended_modality"] = args["modality"]
                    
                elif function_name == "set_therapy_goals":
                    assessment_data["therapy_goals"] = args["goals"]
        
        # Update therapy state
        self.therapy_state.update({
            "assessment_complete": True,
            "identified_conditions": assessment_data["identified_conditions"],
            "current_modality": assessment_data["recommended_modality"],
            "crisis_level": assessment_data["crisis_level"],
            "treatment_goals": assessment_data["therapy_goals"]
        })
        
        set_therapy_state(self.user_id, self.therapy_state)
        return {"success": True, "assessment": assessment_data}

    async def _conduct_therapy_session(self, modality: str) -> Dict:
        """Conduct therapy session using specified modality."""
        prompt_map = {
            "cbt": cbt_therapy_prompt,
            "dbt": dbt_therapy_prompt,
            "psychodynamic": psychodynamic_therapy_prompt,
            "humanistic": humanistic_therapy_prompt,
            "solution_focused": solution_focused_therapy_prompt,
            "mindfulness": mindfulness_therapy_prompt,
            "crisis": crisis_intervention_prompt
        }
        
        if modality not in prompt_map:
            modality = "humanistic"  # Fallback
            
        therapy_template = PromptTemplate(prompt_map[modality])
        
        # Get relevant therapy history
        therapy_history = await self._get_therapy_context()
        
        message = [{
            "role": "system",
            "content": therapy_template.format(
                core_memory=self.core_memory,
                therapy_state=self.therapy_state,
                chat_history=self.chat_history[-5:],
                therapy_history=therapy_history,
                session_count=self.therapy_state["session_count"] + 1
            )
        }, {
            "role": "user",
            "content": self.message
        }]
        
        try:
            response = openai_client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=message,
                tools=therapy_agent_tools[modality] if "therapy_agent_tools" in globals() else None,
                tool_choice="auto" if "therapy_agent_tools" in globals() else None,
                temperature=0.4
            )
            
            return await self._process_therapy_response(response, modality)
            
        except Exception as e:
            logger.error(f"Therapy session failed: {e}", extra={"user_id": self.user_id})
            return {"success": False, "error": str(e)}

    async def _process_therapy_response(self, response, modality: str) -> Dict:
        """Process therapy session response and update records."""
        session_data = {
            "modality": modality,
            "timestamp": datetime.now().isoformat(),
            "interventions": [],
            "homework": [],
            "progress_notes": "",
            "response_text": ""
        }
        
        # Process therapy tools and interventions
        therapy_response_text = ""
        
        # Handle the case where response has output_text directly
        if hasattr(response, 'output_text') and response.output_text:
            therapy_response_text = response.output_text
            session_data["response_text"] = therapy_response_text
        
        # Ensure we have some response text
        if not session_data.get("response_text"):
            session_data["response_text"] = "I'm here to support you. How are you feeling right now?"
        
        # Handle function calls if present
        if hasattr(response, 'output'):
            for action in response.output:
                if hasattr(action, 'type') and action.type == "function_call":
                    try:
                        function_name = action.name
                        args = json.loads(action.arguments)
                        await self._execute_therapy_intervention(function_name, args, session_data)
                        
                        logger.info(
                            "Therapy intervention executed",
                            extra={
                                "user_id": self.user_id,
                                "intervention": function_name,
                                "modality": modality
                            }
                        )
                    except Exception as e:
                        logger.error(
                            "Error executing therapy intervention",
                            extra={
                                "user_id": self.user_id,
                                "function_name": function_name,
                                "error": str(e)
                            }
                        )
                else:
                    # Handle text content
                    content = getattr(action, 'content', str(action))
                    therapy_response_text += content
                    session_data["response_text"] = therapy_response_text
        
        # Update session count and save session data
        self.therapy_state["session_count"] += 1
        self.therapy_state["session_notes"].append(session_data)
        
        # Save to database
        await self._save_therapy_session(session_data)
        set_therapy_state(self.user_id, self.therapy_state)
        
        return {
            "success": True,
            "modality": modality,
            "session_data": session_data,
            "response": session_data["response_text"]
        }

    async def _execute_therapy_intervention(self, function_name: str, args: Dict, session_data: Dict):
        """Execute specific therapy interventions based on function calls."""
        if function_name == "cognitive_restructuring":
            session_data["interventions"].append({
                "type": "cognitive_restructuring",
                "thought": args.get("negative_thought"),
                "challenge": args.get("challenge"),
                "reframe": args.get("balanced_thought")
            })
            
        elif function_name == "assign_homework":
            session_data["homework"].append({
                "task": args.get("task"),
                "duration": args.get("duration"),
                "frequency": args.get("frequency")
            })
            
        elif function_name == "mindfulness_exercise":
            session_data["interventions"].append({
                "type": "mindfulness",
                "exercise": args.get("exercise"),
                "duration": args.get("duration")
            })
            
        elif function_name == "emotion_regulation":
            session_data["interventions"].append({
                "type": "emotion_regulation",
                "emotion": args.get("emotion"),
                "technique": args.get("technique"),
                "steps": args.get("steps")
            })
            
        elif function_name == "update_progress":
            session_data["progress_notes"] = args.get("notes", "")
            
        # Store intervention in long-term memory
        if session_data["interventions"]:
            intervention_text = f"Therapy intervention: {function_name} - {json.dumps(args)}"
            vector = get_embedding(intervention_text)
            await upsert_data(
                user_id=self.user_id,
                vector=vector,
                memory_type="therapy_intervention",
                text=intervention_text
            )

    async def _get_therapy_context(self) -> str:
        """Retrieve relevant therapy context from long-term memory."""
        try:
            # Create a safe query for therapy context
            query_text = f"therapy session intervention {self.message[:100]}"  # Limit query length
            query_vector = get_embedding(query_text)
            
            matches = await fetch_data(
                vector=query_vector,
                user_id=self.user_id,
                top_k=3
            )
            
            context = []
            for match in matches:
                if (isinstance(match, dict) and 
                    'metadata' in match and 
                    isinstance(match['metadata'], dict) and
                    'text' in match['metadata']):
                    text = match['metadata']['text']
                    if 'therapy' in text.lower():
                        context.append(text[:200])  # Limit context length
                    
            return "\n".join(context[:3]) if context else ""
            
        except Exception as e:
            logger.error(
                "Error retrieving therapy context",
                extra={
                    "user_id": self.user_id,
                    "error": str(e),
                    "message_length": len(self.message)
                }
            )
            return ""

    async def _save_therapy_session(self, session_data: Dict):
        """Save therapy session to database."""
        try:
            update_therapy_session(
                user_id=self.user_id,
                session_data=session_data
            )
            logger.info(
                "Therapy session saved successfully",
                extra={
                    "user_id": self.user_id,
                    "session_type": session_data.get("modality"),
                    "timestamp": session_data.get("timestamp")
                }
            )
        except Exception as e:
            logger.error(
                "Error saving therapy session",
                extra={
                    "user_id": self.user_id,
                    "error": str(e),
                    "session_data": session_data
                }
            )
            # Don't raise the exception to avoid breaking the therapy flow
            # Session data will be lost but therapy can continue

    async def run(self) -> Dict:
        """Main therapy agent execution."""
        try:
            # Check if crisis intervention needed
            if self.therapy_state["crisis_level"] >= 4:
                result = await self._conduct_therapy_session("crisis")
                result["type"] = "crisis_intervention"
                return result
            
            # Initial assessment if not complete
            if not self.therapy_state["assessment_complete"]:
                assessment_result = await self._assess_therapy_needs()
                if not assessment_result["success"]:
                    return assessment_result
                    
                # After assessment, conduct first therapy session
                modality = self.therapy_state["current_modality"]
                therapy_result = await self._conduct_therapy_session(modality)
                therapy_result["type"] = "assessment_and_therapy"
                therapy_result["assessment"] = assessment_result["assessment"]
                return therapy_result
            
            # Regular therapy session
            modality = self.therapy_state["current_modality"]
            result = await self._conduct_therapy_session(modality)
            result["type"] = "therapy_session"
            return result
            
        except Exception as e:
            logger.error(f"Therapy agent error: {e}", extra={"user_id": self.user_id})
            return {
                "success": False,
                "error": str(e),
                "type": "error"
            }