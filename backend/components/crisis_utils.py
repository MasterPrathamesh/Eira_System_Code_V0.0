"""Crisis intervention utilities for mental health emergency handling."""

import json
from datetime import datetime
from typing import Dict, List, Tuple

from components.mongo_utils import therapy_sessions
from components.redis_utils import set_therapy_state
from utils.logger_config import logger
from utils.send_mail import send_crisis_alert_email


class CrisisInterventionSystem:
    """Comprehensive crisis intervention and safety management system."""
    
    CRISIS_LEVELS = {
        1: "Mild distress - supportive counseling",
        2: "Moderate distress - enhanced support",
        3: "Severe distress - intensive intervention", 
        4: "Self-harm risk - immediate safety planning",
        5: "Imminent danger - emergency intervention"
    }
    
    CRISIS_KEYWORDS = {
        "suicide": ["kill myself", "end it all", "not worth living", "suicide", "die", "death"],
        "self_harm": ["cut myself", "hurt myself", "self-harm", "cutting", "burning"],
        "violence": ["hurt someone", "kill them", "violence", "violent thoughts"],
        "psychosis": ["hearing voices", "seeing things", "paranoid", "conspiracy", "delusions"],
        "substance": ["overdose", "too many pills", "drunk", "high", "substance"]
    }
    
    EMERGENCY_RESOURCES = {
        "suicide_prevention": {
            "name": "National Suicide Prevention Lifeline",
            "phone": "988",
            "text": "Text HOME to 741741",
            "web": "https://suicidepreventionlifeline.org"
        },
        "crisis_text": {
            "name": "Crisis Text Line", 
            "text": "Text HOME to 741741",
            "web": "https://crisistextline.org"
        },
        "emergency": {
            "name": "Emergency Services",
            "phone": "911"
        },
        "samhsa": {
            "name": "SAMHSA Helpline",
            "phone": "1-800-662-4357",
            "web": "https://www.samhsa.gov/find-help/national-helpline"
        }
    }

    def __init__(self, user_id: str):
        self.user_id = user_id

    def assess_crisis_level(self, message: str, chat_history: List[Dict]) -> Tuple[int, List[str]]:
        """Assess crisis level based on message content and history."""
        if not message or not isinstance(message, str):
            return 1, ["Invalid message input"]
            
        crisis_indicators = []
        base_score = 1
        
        # Limit message length for processing
        message_safe = message[:1000].lower()
        
        # Check for explicit crisis keywords
        for category, keywords in self.CRISIS_KEYWORDS.items():
            category_matches = 0
            for keyword in keywords:
                if keyword in message_safe:
                    crisis_indicators.append(f"{category}: {keyword}")
                    category_matches += 1
                    
            # Score based on category and number of matches
            if category_matches > 0:
                if category == "suicide":
                    base_score = max(base_score, 5)
                elif category == "self_harm":
                    base_score = max(base_score, 4)
                elif category == "violence":
                    base_score = max(base_score, 4)
                elif category == "psychosis":
                    base_score = max(base_score, 4)
                elif category == "substance":
                    base_score = max(base_score, 3)
                    
                # Multiple matches in same category increase severity
                if category_matches >= 2:
                    base_score = min(base_score + 1, 5)
        
        # Analyze emotional intensity
        emotional_indicators = [
            "hopeless", "worthless", "can't go on", "no point", "give up",
            "exhausted", "overwhelmed", "desperate", "trapped", "alone"
        ]
        
        emotional_count = sum(1 for indicator in emotional_indicators if indicator in message_safe)
        if emotional_count >= 3:
            base_score = max(base_score, 3)
            crisis_indicators.append(f"High emotional distress: {emotional_count} indicators")
        
        # Check recent history for escalation
        if chat_history and isinstance(chat_history, list):
            try:
                # Safely extract recent messages
                recent_messages = []
                for msg in chat_history[-3:]:
                    if isinstance(msg, dict):
                        content = msg.get("content", "") or msg.get("message", "")
                        if isinstance(content, str):
                            recent_messages.append(content[:200])  # Limit message length
                
                if recent_messages:
                    recent_text = " ".join(recent_messages).lower()
                    recent_indicators = sum(1 for category, keywords in self.CRISIS_KEYWORDS.items() 
                                          for keyword in keywords if keyword in recent_text)
                    if recent_indicators >= 2:
                        base_score = max(base_score, 3)
                        crisis_indicators.append("Escalating crisis pattern in recent messages")
            except Exception as e:
                # Log but don't fail crisis assessment due to history parsing issues
                logger.warning(f"Error processing chat history for crisis assessment: {e}")
        
        return min(base_score, 5), crisis_indicators

    def create_safety_plan(self, user_data: Dict) -> Dict:
        """Create personalized safety plan based on user information."""
        safety_plan = {
            "created_at": datetime.now().isoformat(),
            "warning_signs": [
                "Feeling hopeless or trapped",
                "Thoughts of suicide or self-harm", 
                "Increased substance use",
                "Withdrawing from others",
                "Extreme mood changes"
            ],
            "coping_strategies": [
                "Deep breathing exercises (4-7-8 technique)",
                "Listen to calming music",
                "Take a warm shower or bath",
                "Write in a journal",
                "Exercise or go for a walk",
                "Use grounding techniques (5-4-3-2-1)"
            ],
            "support_contacts": [],
            "professional_contacts": self.EMERGENCY_RESOURCES,
            "safe_environment": [
                "Remove or secure any means of self-harm",
                "Stay in public or with trusted people",
                "Avoid alcohol and substances"
            ],
            "reasons_for_living": []
        }
        
        # Personalize based on user core memory
        core_memory = user_data.get("core_memory", {})
        user_core = core_memory.get("user_core", {})
        
        # Add personalized support contacts
        if "family" in user_core:
            safety_plan["support_contacts"].append(f"Family member: {user_core['family']}")
        if "friends" in user_core:
            safety_plan["support_contacts"].append(f"Friend: {user_core['friends']}")
        
        # Add personalized reasons for living
        if "goals" in user_core:
            safety_plan["reasons_for_living"].append(f"Personal goals: {user_core['goals']}")
        if "hobbies" in user_core:
            safety_plan["reasons_for_living"].append(f"Interests: {user_core['hobbies']}")
        
        return safety_plan

    def generate_crisis_response(self, crisis_level: int, crisis_indicators: List[str]) -> Dict:
        """Generate appropriate crisis response based on level."""
        response_data = {
            "crisis_level": crisis_level,
            "crisis_description": self.CRISIS_LEVELS[crisis_level],
            "indicators": crisis_indicators,
            "immediate_actions": [],
            "resources": [],
            "follow_up": []
        }
        
        if crisis_level >= 5:
            # Imminent danger - emergency intervention
            response_data["immediate_actions"] = [
                "Contact emergency services (911) immediately",
                "Do not leave the person alone",
                "Remove any means of self-harm",
                "Stay with them until help arrives"
            ]
            response_data["resources"] = [
                self.EMERGENCY_RESOURCES["emergency"],
                self.EMERGENCY_RESOURCES["suicide_prevention"]
            ]
            response_data["follow_up"] = [
                "Emergency room evaluation",
                "Crisis team assessment", 
                "Safety planning with professionals"
            ]
            
        elif crisis_level >= 4:
            # Self-harm risk - immediate safety planning
            response_data["immediate_actions"] = [
                "Create detailed safety plan",
                "Remove access to self-harm means",
                "Contact crisis helpline",
                "Arrange immediate support person"
            ]
            response_data["resources"] = [
                self.EMERGENCY_RESOURCES["suicide_prevention"],
                self.EMERGENCY_RESOURCES["crisis_text"]
            ]
            response_data["follow_up"] = [
                "Daily safety check-ins",
                "Emergency therapy appointment",
                "Medication evaluation if needed"
            ]
            
        elif crisis_level >= 3:
            # Severe distress - intensive intervention
            response_data["immediate_actions"] = [
                "Implement coping strategies",
                "Contact support system",
                "Consider crisis helpline",
                "Schedule urgent therapy"
            ]
            response_data["resources"] = [
                self.EMERGENCY_RESOURCES["crisis_text"],
                self.EMERGENCY_RESOURCES["samhsa"]
            ]
            response_data["follow_up"] = [
                "Therapy within 48 hours",
                "Daily wellness checks",
                "Coping skill practice"
            ]
            
        else:
            # Lower level - supportive intervention
            response_data["immediate_actions"] = [
                "Practice self-care strategies",
                "Reach out to support system",
                "Use coping techniques",
                "Monitor mood changes"
            ]
            response_data["resources"] = [
                self.EMERGENCY_RESOURCES["samhsa"]
            ]
            response_data["follow_up"] = [
                "Regular therapy sessions",
                "Mood tracking",
                "Stress management"
            ]
        
        return response_data

    async def log_crisis_event(self, crisis_data: Dict, user_message: str):
        """Log crisis event for tracking and follow-up."""
        try:
            crisis_log = {
                "user_id": self.user_id,
                "timestamp": datetime.now().isoformat(),
                "crisis_level": crisis_data["crisis_level"],
                "indicators": crisis_data["indicators"],
                "user_message": user_message,
                "intervention_provided": crisis_data["immediate_actions"],
                "resources_given": crisis_data["resources"],
                "session_type": "crisis_intervention"
            }
            
            # Save to therapy sessions for tracking
            therapy_sessions.insert_one(crisis_log)
            
            # Update therapy state
            therapy_state = {
                "current_modality": "crisis",
                "crisis_level": crisis_data["crisis_level"],
                "last_crisis_event": datetime.now().isoformat(),
                "requires_followup": True
            }
            set_therapy_state(self.user_id, therapy_state)
            
            # Send alert for high-risk situations
            if crisis_data["crisis_level"] >= 4:
                await self._send_crisis_alert(crisis_data, user_message)
                
        except Exception as e:
            logger.error(f"Failed to log crisis event: {e}", extra={"user_id": self.user_id})

    async def _send_crisis_alert(self, crisis_data: Dict, user_message: str):
        """Send crisis alert to appropriate channels."""
        try:
            # This would integrate with your alert system
            # For now, log the high-risk event
            logger.critical(
                "HIGH-RISK CRISIS EVENT",
                extra={
                    "user_id": self.user_id,
                    "crisis_level": crisis_data["crisis_level"],
                    "indicators": crisis_data["indicators"],
                    "timestamp": datetime.now().isoformat()
                }
            )
            
            # Could send email alerts to crisis team
            # send_crisis_alert_email(user_id=self.user_id, crisis_data=crisis_data)
            
        except Exception as e:
            logger.error(f"Failed to send crisis alert: {e}")

    def get_grounding_techniques(self) -> List[str]:
        """Provide grounding techniques for immediate crisis support."""
        return [
            "5-4-3-2-1 Technique: Name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste",
            "Deep breathing: Breathe in for 4, hold for 7, exhale for 8",
            "Progressive muscle relaxation: Tense and release each muscle group",
            "Cold water: Splash cold water on face or hold ice cubes",
            "Mindful observation: Describe your surroundings in detail",
            "Safe place visualization: Imagine a place where you feel completely safe"
        ]

    def get_immediate_coping_strategies(self) -> List[str]:
        """Provide immediate coping strategies for crisis situations."""
        return [
            "Call someone you trust right now",
            "Go to a public place or be around people", 
            "Remove any means of self-harm from your environment",
            "Use the STOP technique: Stop, Take a breath, Observe, Proceed mindfully",
            "Engage in intense physical activity (exercise, cold shower)",
            "Distract with music, TV, games, or creative activities",
            "Use positive self-talk and affirmations",
            "Remind yourself that this feeling is temporary"
        ]