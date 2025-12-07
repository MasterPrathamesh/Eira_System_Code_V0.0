# ruff: noqa

# Assessment Tools
assessment_tools = [
    {
        "type": "function",
        "name": "identify_condition",
        "description": "Identify a mental health condition based on symptoms and criteria",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "condition": {
                    "type": "string",
                    "enum": ["depression", "anxiety", "trauma", "bipolar", "ocd", "adhd", "eating_disorder", "substance", "personality", "grief", "adjustment"],
                    "description": "The mental health condition identified"
                },
                "severity": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 5,
                    "description": "Severity level from 1 (mild) to 5 (severe)"
                },
                "symptoms": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of symptoms supporting this diagnosis"
                }
            },
            "required": ["condition", "severity", "symptoms"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "set_crisis_level",
        "description": "Assess and set crisis/risk level for safety planning",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "level": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 5,
                    "description": "Crisis level: 1=mild distress, 2=moderate, 3=severe, 4=self-harm risk, 5=suicidal"
                },
                "reasoning": {
                    "type": "string",
                    "description": "Clinical reasoning for this crisis level assessment"
                }
            },
            "required": ["level", "reasoning"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "recommend_therapy",
        "description": "Recommend optimal therapy modality based on assessment",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "modality": {
                    "type": "string",
                    "enum": ["cbt", "dbt", "psychodynamic", "humanistic", "solution_focused", "mindfulness", "crisis"],
                    "description": "Recommended therapy approach"
                },
                "rationale": {
                    "type": "string",
                    "description": "Clinical rationale for this therapy recommendation"
                },
                "session_frequency": {
                    "type": "string",
                    "enum": ["weekly", "biweekly", "monthly", "intensive"],
                    "description": "Recommended session frequency"
                }
            },
            "required": ["modality", "rationale", "session_frequency"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "set_therapy_goals",
        "description": "Establish SMART therapy goals collaboratively",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "goals": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of specific, measurable, achievable therapy goals"
                },
                "timeframe": {
                    "type": "string",
                    "description": "Expected timeframe for achieving these goals"
                }
            },
            "required": ["goals", "timeframe"],
            "additionalProperties": False
        }
    }
]

# CBT Tools
cbt_tools = [
    {
        "type": "function",
        "name": "cognitive_restructuring",
        "description": "Guide cognitive restructuring of negative automatic thoughts",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "negative_thought": {
                    "type": "string",
                    "description": "The negative automatic thought identified"
                },
                "evidence_for": {
                    "type": "string",
                    "description": "Evidence supporting the negative thought"
                },
                "evidence_against": {
                    "type": "string",
                    "description": "Evidence contradicting the negative thought"
                },
                "balanced_thought": {
                    "type": "string",
                    "description": "More balanced, realistic alternative thought"
                }
            },
            "required": ["negative_thought", "evidence_for", "evidence_against", "balanced_thought"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "behavioral_activation",
        "description": "Plan behavioral activation activities to improve mood",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "activity": {
                    "type": "string",
                    "description": "Specific activity to schedule"
                },
                "pleasure_rating": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 10,
                    "description": "Expected pleasure/enjoyment rating (1-10)"
                },
                "mastery_rating": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 10,
                    "description": "Expected sense of accomplishment (1-10)"
                },
                "schedule": {
                    "type": "string",
                    "description": "When and how often to do this activity"
                }
            },
            "required": ["activity", "pleasure_rating", "mastery_rating", "schedule"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "thought_record",
        "description": "Guide completion of a thought record",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "situation": {
                    "type": "string",
                    "description": "Specific situation triggering emotional response"
                },
                "emotions": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Emotions experienced (with intensity 1-10)"
                },
                "automatic_thoughts": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Automatic thoughts that occurred"
                },
                "thinking_errors": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Cognitive distortions identified"
                }
            },
            "required": ["situation", "emotions", "automatic_thoughts"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "assign_homework",
        "description": "Assign CBT homework and practice exercises",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "task": {
                    "type": "string",
                    "description": "Specific homework assignment"
                },
                "frequency": {
                    "type": "string",
                    "description": "How often to practice (daily, weekly, etc.)"
                },
                "duration": {
                    "type": "string",
                    "description": "How long to spend on each practice"
                },
                "tracking_method": {
                    "type": "string",
                    "description": "How to track completion and outcomes"
                }
            },
            "required": ["task", "frequency", "duration"],
            "additionalProperties": False
        }
    }
]

# DBT Tools
dbt_tools = [
    {
        "type": "function",
        "name": "emotion_regulation",
        "description": "Teach DBT emotion regulation skills",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "emotion": {
                    "type": "string",
                    "description": "Primary emotion to regulate"
                },
                "technique": {
                    "type": "string",
                    "enum": ["PLEASE", "opposite_action", "check_facts", "emotion_surfing"],
                    "description": "DBT emotion regulation technique to use"
                },
                "steps": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Specific steps to implement the technique"
                }
            },
            "required": ["emotion", "technique", "steps"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "distress_tolerance",
        "description": "Guide distress tolerance skills for crisis situations",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "skill_category": {
                    "type": "string",
                    "enum": ["TIPP", "ACCEPTS", "radical_acceptance", "distract"],
                    "description": "Category of distress tolerance skill"
                },
                "specific_technique": {
                    "type": "string",
                    "description": "Specific technique within the category"
                },
                "instructions": {
                    "type": "string",
                    "description": "Step-by-step instructions for the technique"
                }
            },
            "required": ["skill_category", "specific_technique", "instructions"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "interpersonal_skills",
        "description": "Teach DBT interpersonal effectiveness skills",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "skill": {
                    "type": "string",
                    "enum": ["DEAR_MAN", "GIVE", "FAST"],
                    "description": "Interpersonal effectiveness skill to teach"
                },
                "situation": {
                    "type": "string",
                    "description": "Specific interpersonal situation to address"
                },
                "script": {
                    "type": "string",
                    "description": "Suggested script or approach for the situation"
                }
            },
            "required": ["skill", "situation", "script"],
            "additionalProperties": False
        }
    }
]

# Mindfulness Tools
mindfulness_tools = [
    {
        "type": "function",
        "name": "guided_meditation",
        "description": "Lead a specific mindfulness meditation practice",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "type": {
                    "type": "string",
                    "enum": ["breathing", "body_scan", "loving_kindness", "open_awareness", "walking"],
                    "description": "Type of meditation practice"
                },
                "duration": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 60,
                    "description": "Duration in minutes"
                },
                "instructions": {
                    "type": "string",
                    "description": "Step-by-step guided instructions"
                }
            },
            "required": ["type", "duration", "instructions"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "mindful_coping",
        "description": "Apply mindfulness to difficult emotions or situations",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "difficulty": {
                    "type": "string",
                    "description": "Specific difficulty or emotion to address mindfully"
                },
                "technique": {
                    "type": "string",
                    "enum": ["RAIN", "noting", "acceptance", "breathing_space"],
                    "description": "Mindfulness technique to apply"
                },
                "guidance": {
                    "type": "string",
                    "description": "Specific guidance for applying mindfulness"
                }
            },
            "required": ["difficulty", "technique", "guidance"],
            "additionalProperties": False
        }
    }
]

# Solution-Focused Tools
solution_focused_tools = [
    {
        "type": "function",
        "name": "miracle_question",
        "description": "Explore preferred future using miracle question",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "miracle_scenario": {
                    "type": "string",
                    "description": "Client's description of life after miracle"
                },
                "first_signs": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "First signs that miracle has occurred"
                },
                "others_notice": {
                    "type": "string",
                    "description": "What others would notice different"
                }
            },
            "required": ["miracle_scenario", "first_signs"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "scaling_assessment",
        "description": "Use scaling questions to assess progress and goals",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "scale_topic": {
                    "type": "string",
                    "description": "What is being scaled (mood, confidence, progress, etc.)"
                },
                "current_rating": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 10,
                    "description": "Current rating on 1-10 scale"
                },
                "goal_rating": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 10,
                    "description": "Desired rating to reach"
                },
                "next_step": {
                    "type": "string",
                    "description": "What would move rating up by one point"
                }
            },
            "required": ["scale_topic", "current_rating", "goal_rating", "next_step"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "find_exceptions",
        "description": "Identify exceptions when problems don't occur",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "problem": {
                    "type": "string",
                    "description": "The problem being addressed"
                },
                "exceptions": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Times when problem doesn't occur or is less severe"
                },
                "what_different": {
                    "type": "string",
                    "description": "What's different during exception times"
                }
            },
            "required": ["problem", "exceptions", "what_different"],
            "additionalProperties": False
        }
    }
]

# Crisis Intervention Tools
crisis_tools = [
    {
        "type": "function",
        "name": "assess_suicide_risk",
        "description": "Conduct thorough suicide risk assessment",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "ideation": {
                    "type": "boolean",
                    "description": "Presence of suicidal thoughts"
                },
                "plan": {
                    "type": "string",
                    "description": "Specific plan for suicide (if any)"
                },
                "means": {
                    "type": "string",
                    "description": "Access to means for suicide"
                },
                "intent": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 5,
                    "description": "Level of intent to act (1=low, 5=high)"
                },
                "protective_factors": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Factors that protect against suicide"
                }
            },
            "required": ["ideation", "intent"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "create_safety_plan",
        "description": "Develop comprehensive safety plan for crisis situations",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "warning_signs": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Personal warning signs of crisis"
                },
                "coping_strategies": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Internal coping strategies client can use alone"
                },
                "support_contacts": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Family/friends to contact for support"
                },
                "professional_contacts": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Mental health professionals and crisis services"
                },
                "environment_safety": {
                    "type": "string",
                    "description": "Steps to make environment safer"
                },
                "reasons_living": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Important reasons for living"
                }
            },
            "required": ["warning_signs", "coping_strategies", "support_contacts", "professional_contacts"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "connect_emergency_services",
        "description": "Connect client to immediate emergency mental health services",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "service_type": {
                    "type": "string",
                    "enum": ["crisis_line", "mobile_crisis", "emergency_room", "police_wellness_check", "hospitalization"],
                    "description": "Type of emergency service needed"
                },
                "urgency": {
                    "type": "string",
                    "enum": ["immediate", "within_hours", "within_day"],
                    "description": "Urgency of intervention needed"
                },
                "contact_info": {
                    "type": "string",
                    "description": "Specific contact information provided"
                }
            },
            "required": ["service_type", "urgency", "contact_info"],
            "additionalProperties": False
        }
    }
]

# Universal therapy tools
universal_tools = [
    {
        "type": "function",
        "name": "validate_emotions",
        "description": "Provide genuine emotional validation",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "emotion": {
                    "type": "string",
                    "description": "Specific emotion to validate"
                },
                "validation_level": {
                    "type": "number",
                    "minimum": 1,
                    "maximum": 6,
                    "description": "Level of validation (1=being present, 6=radical genuineness)"
                },
                "validation_statement": {
                    "type": "string",
                    "description": "Specific validating response"
                }
            },
            "required": ["emotion", "validation_level", "validation_statement"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "update_progress",
        "description": "Document therapy progress and insights",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "insights": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Key insights from this session"
                },
                "progress_goals": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Progress toward therapy goals"
                },
                "homework_completion": {
                    "type": "string",
                    "description": "Status of previous homework assignments"
                },
                "next_focus": {
                    "type": "string",
                    "description": "Recommended focus for next session"
                }
            },
            "required": ["insights"],
            "additionalProperties": False
        }
    }
]

# Combine tools by therapy modality
therapy_agent_tools = {
    "assessment": assessment_tools,
    "cbt": cbt_tools + universal_tools,
    "dbt": dbt_tools + universal_tools,
    "psychodynamic": universal_tools,  # Psychodynamic relies more on interpretation than tools
    "humanistic": universal_tools,     # Humanistic focuses on relationship and reflection
    "solution_focused": solution_focused_tools + universal_tools,
    "mindfulness": mindfulness_tools + universal_tools,
    "crisis": crisis_tools + universal_tools
}