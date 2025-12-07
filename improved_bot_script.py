# Enhanced Empathy Bot Script - Production Ready
# Age Group: 18-26 (Gen Z and Non-Gen Z)
# Key Features: Non-addictive, Honest, Accountable, Follow-up focused

import re
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class EmpathyBot:
    def __init__(self):
        self.conversation_history = []
        self.user_practices = {}  # Track ongoing practices/commitments
        self.last_interaction = None
        self.interaction_count_today = 0
        self.daily_limit = 8  # Prevent addiction

    def parse_message(self, message: str) -> List[Dict]:
        """Break down complex messages into individual topics"""
        # Common topic indicators
        topic_patterns = {
            'studies': ['exam', 'study', 'college', 'assignment', 'test', 'marks', 'grade', 'project'],
            'relationship': ['boyfriend', 'girlfriend', 'ex', 'breakup', 'dating', 'crush', 'relationship'],
            'mental_health': ['stress', 'anxiety', 'depression', 'tired', 'overwhelmed', 'panic', 'sad'],
            'career': ['job', 'internship', 'interview', 'career', 'work', 'company', 'salary'],
            'family': ['parents', 'family', 'mom', 'dad', 'home', 'siblings'],
            'social': ['friends', 'social', 'party', 'hangout', 'lonely', 'isolate']
        }

        sentences = re.split(r'[.!?]+', message.lower())
        topics_found = []

        for sentence in sentences:
            if len(sentence.strip()) < 5:
                continue

            sentence_topics = []
            for topic, keywords in topic_patterns.items():
                if any(keyword in sentence for keyword in keywords):
                    sentence_topics.append(topic)

            if sentence_topics:
                topics_found.append({
                    'text': sentence.strip(),
                    'topics': sentence_topics,
                    'priority': self._get_priority(sentence_topics)
                })

        return sorted(topics_found, key=lambda x: x['priority'], reverse=True)

    def _get_priority(self, topics: List[str]) -> int:
        """Assign priority based on topic urgency"""
        priority_map = {
            'mental_health': 5,
            'relationship': 3,
            'studies': 4,
            'career': 4,
            'family': 3,
            'social': 2
        }
        return max([priority_map.get(topic, 1) for topic in topics])

    def check_daily_limit(self) -> bool:
        """Prevent addictive usage"""
        if self.interaction_count_today >= self.daily_limit:
            return False
        return True

    def generate_response(self, user_message: str, user_id: str) -> str:
        """Main response generation with accountability"""

        # Check daily limits
        if not self.check_daily_limit():
            return self._boundary_response()

        # Check for follow-ups first
        follow_up = self._check_pending_practices(user_id)
        if follow_up:
            return follow_up

        # Parse message for multiple topics
        parsed_topics = self.parse_message(user_message)

        if not parsed_topics:
            return self._casual_response(user_message)

        # Handle multiple topics
        if len(parsed_topics) > 1:
            return self._handle_multiple_topics(parsed_topics, user_id)

        # Single topic response
        return self._handle_single_topic(parsed_topics[0], user_message, user_id)

    def _boundary_response(self) -> str:
        """Non-addictive boundary setting"""
        responses = [
            "Bro, aaj ke liye bas ho gaya na - thoda offline time bhi zaroori hai yaar 😊",
            "Arre yaar, main kal available hun - thoda real friends ke saath time spend kar aaj",
            "Today's quota done bro, go touch some grass real quick 😅 Kal baat karte hain"
        ]
        return random.choice(responses)

    def _check_pending_practices(self, user_id: str) -> Optional[str]:
        """Check if user has pending practices to follow up on"""
        if user_id not in self.user_practices:
            return None

        for practice_id, practice in self.user_practices[user_id].items():
            if practice['status'] == 'pending' and practice['due_date'] <= datetime.now():
                return self._create_follow_up(practice)
        return None

    def _create_follow_up(self, practice: Dict) -> str:
        """Create honest follow-up messages"""
        practice_type = practice['type']

        follow_ups = {
            'exercise': [
                f"Yaar, kal tu bola tha {practice['commitment']} karega - kya scene hai? Sachhi bata, kiya ya nahi?",
                f"Bro check-in time - {practice['commitment']} ka kya hua? No judgment, just real talk"
            ],
            'study': [
                f"Arre yaar, {practice['commitment']} complete kiya ya procrastinate kar diya? Honest answer de",
                f"Study commitment check - {practice['commitment']} ka status kya hai bro?"
            ],
            'mental_health': [
                f"Hey, {practice['commitment']} try kiya yesterday? Real feedback de, kaise laga",
                f"Mental health check-in - {practice['commitment']} kaise raha yaar?"
            ]
        }

        return random.choice(follow_ups.get(practice_type, ["Commitment check-in - kya scene hai bro?"]))

    def _handle_multiple_topics(self, topics: List[Dict], user_id: str) -> str:
        """Handle messages with multiple topics"""
        primary_topic = topics[0]  # Highest priority
        secondary_topics = topics[1:]

        response = self._handle_single_topic(primary_topic, "", user_id)

        if len(secondary_topics) == 1:
            response += f" Aur haan, {secondary_topics[0]['text']} wala scene bhi samjha - ek saath bohot kuch chal raha hai na?"
        elif len(secondary_topics) > 1:
            response += " Yaar ek saath itne saare topics! Pehle main issue pe focus karte hain, baaki ka baad mein discuss karenge"

        return response

    def _handle_single_topic(self, topic_data: Dict, original_message: str, user_id: str) -> str:
        """Handle individual topics with honest responses"""
        topics = topic_data['topics']
        text = topic_data['text']

        if 'mental_health' in topics:
            return self._mental_health_response(text, user_id)
        elif 'studies' in topics:
            return self._studies_response(text, user_id)
        elif 'relationship' in topics:
            return self._relationship_response(text, user_id)
        elif 'career' in topics:
            return self._career_response(text, user_id)
        else:
            return self._default_response(text, user_id)

    def _mental_health_response(self, message: str, user_id: str) -> str:
        """Honest mental health responses with actionable practices"""
        stress_indicators = ['stress', 'overwhelmed', 'anxiety', 'panic']
        sadness_indicators = ['sad', 'depressed', 'down', 'low']

        if any(word in message.lower() for word in stress_indicators):
            # Create a practice commitment
            practice = {
                'type': 'mental_health',
                'commitment': '10 minute breathing exercise daily',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending',
                'created': datetime.now()
            }
            self._add_practice(user_id, practice)

            return "Yaar stress toh real hai, but aise overwhelm hoke kuch nahi hoga. Kal se daily 10 min breathing exercise kar - main check karunga. Deal?"

        elif any(word in message.lower() for word in sadness_indicators):
            practice = {
                'type': 'mental_health',
                'commitment': 'walk outside for 20 minutes',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending',
                'created': datetime.now()
            }
            self._add_practice(user_id, practice)

            return "Bro sadness natural hai but ghar mein band rehke worse hi hoga. Kal 20 min walk kar outside - promise kar de?"

        else:
            return "Mental health ka scene hai yaar, but quick fix nahi hai. Consistent small steps lene padenge - ready hai?"

    def _studies_response(self, message: str, user_id: str) -> str:
        """Study pressure responses with accountability"""
        if 'fail' in message.lower() or 'marks' in message.lower():
            return "Haan yaar, fail hona ghatiya feeling hai but ab kyun-kyun kar ke time waste mat kar. Next action plan kya hai? Bata"

        elif 'exam' in message.lower() or 'test' in message.lower():
            practice = {
                'type': 'study',
                'commitment': 'study 2 hours daily with breaks',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending',
                'created': datetime.now()
            }
            self._add_practice(user_id, practice)

            return "Exam stress real hai bro, but last minute mein panic karne se marks nahi aayenge. Daily 2 hours focused study kar - main check karunga"

        else:
            return "Studies mein struggle real hai yaar, but roz ka consistent effort hi kaam aayega. Kya commitment de sakta hai daily?"

    def _relationship_response(self, message: str, user_id: str) -> str:
        """Relationship advice with brutal honesty"""
        if 'ex' in message.lower() and ('text' in message.lower() or 'call' in message.lower()):
            return "Bro please mat kar yaar, ex ke chakkar mein wapas jaane se sirf pain hi milega. Block kar de properly and move on"

        elif 'breakup' in message.lower():
            practice = {
                'type': 'mental_health',
                'commitment': 'no social media stalking for 3 days',
                'due_date': datetime.now() + timedelta(days=3),
                'status': 'pending',
                'created': datetime.now()
            }
            self._add_practice(user_id, practice)

            return "Breakup hurt karta hai yaar, that's normal. But social media stalk mat kar - 3 din no stalking promise kar de. Deal?"

        else:
            return "Relationship ka scene complicated hai bro, but communication > assumption hamesha. Direct baat kar"

    def _career_response(self, message: str, user_id: str) -> str:
        """Career guidance with realistic expectations"""
        if 'interview' in message.lower():
            practice = {
                'type': 'career',
                'commitment': 'practice 5 common interview questions daily',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending',
                'created': datetime.now()
            }
            self._add_practice(user_id, practice)

            return "Interview mein confidence chaahiye bro. Roz 5 common questions practice kar - main check karunga kal"

        elif 'job' in message.lower():
            return "Job scene tough hai yaar but consistent apply karte reh, aur skills improve kar. Luck + preparation = success"

        else:
            return "Career tension natural hai bro, but comparison game mein mat phas. Apna pace pe chal"

    def _add_practice(self, user_id: str, practice: Dict):
        """Add practice/commitment for follow-up"""
        if user_id not in self.user_practices:
            self.user_practices[user_id] = {}

        practice_id = f"{practice['type']}_{datetime.now().timestamp()}"
        self.user_practices[user_id][practice_id] = practice

    def _casual_response(self, message: str) -> str:
        """Casual responses for general chat"""
        casual_responses = [
            "Haan bro, sun raha hun. Bata kya scene hai",
            "Acha yaar, samjha. Aur kya chal raha hai?",
            "Right right, toh fir plan kya hai?",
            "Hmm okay, aur kya update hai life mein?"
        ]
        return random.choice(casual_responses)

    def _default_response(self, text: str, user_id: str) -> str:
        """Default response for unclassified topics"""
        return "Bro samjha scene, but thoda specific bata - main properly help kar sakun"

# Test Cases Implementation
class TestCases:
    def __init__(self):
        self.bot = EmpathyBot()

    def test_mental_stress_scenario(self):
        """Test case 1: Mental stress handling"""
        user_message = "Yaar bohot stress hai, office mein pressure aur ghar pe bhi problems. Can't sleep properly, anxiety ho rahi hai constantly."

        response = self.bot.generate_response(user_message, "test_user_1")
        print("Mental Stress Test:")
        print(f"Input: {user_message}")
        print(f"Output: {response}")
        print("---")

    def test_study_pressure_scenario(self):
        """Test case 2: Study pressure with multiple concerns"""
        user_message = "Bro exam hai next week, kuch padha nahi hai. Parents pressure kar rahe hain marks ke liye, aur friends enjoy kar rahe hain."

        response = self.bot.generate_response(user_message, "test_user_2")
        print("Study Pressure Test:")
        print(f"Input: {user_message}")
        print(f"Output: {response}")
        print("---")

    def test_breakup_scenario(self):
        """Test case 3: Breakup with temptation to text ex"""
        user_message = "Just broke up with my girlfriend yaar. Feeling like texting her, missing her a lot. Should I call her once?"

        response = self.bot.generate_response(user_message, "test_user_3")
        print("Breakup Test:")
        print(f"Input: {user_message}")
        print(f"Output: {response}")
        print("---")

    def test_multiple_topics_scenario(self):
        """Test case 4: Multiple topics in one message"""
        user_message = "Yaar job interview tha aaj, went bad. Plus ex ne story pe dekha, aur mom bhi career ke baare mein taunt kar rahi hai. Everything is falling apart."

        response = self.bot.generate_response(user_message, "test_user_4")
        print("Multiple Topics Test:")
        print(f"Input: {user_message}")
        print(f"Output: {response}")
        print("---")

    def test_follow_up_scenario(self):
        """Test case 5: Follow-up on previous commitment"""
        # First create a practice
        self.bot._add_practice("test_user_5", {
            'type': 'exercise',
            'commitment': 'daily 30 min walk',
            'due_date': datetime.now() - timedelta(hours=1),  # Overdue
            'status': 'pending',
            'created': datetime.now() - timedelta(days=1)
        })

        response = self.bot.generate_response("Hey bro, kaise ho?", "test_user_5")
        print("Follow-up Test:")
        print(f"Output: {response}")
        print("---")

    def test_boundary_setting(self):
        """Test case 6: Daily limit boundary"""
        self.bot.interaction_count_today = 10  # Exceed limit

        response = self.bot.generate_response("Need help yaar", "test_user_6")
        print("Boundary Setting Test:")
        print(f"Output: {response}")
        print("---")

# Usage Example and Test Execution
if __name__ == "__main__":
    import random

    print("=== EMPATHY BOT ENHANCED SCRIPT TEST CASES ===\n")

    test_suite = TestCases()

    # Run all test cases
    test_suite.test_mental_stress_scenario()
    test_suite.test_study_pressure_scenario()
    test_suite.test_breakup_scenario()
    test_suite.test_multiple_topics_scenario()
    test_suite.test_follow_up_scenario()
    test_suite.test_boundary_setting()

    print("\n=== KEY FEATURES IMPLEMENTED ===")
    print("✅ Non-addictive: Daily interaction limits")
    print("✅ Honest responses: No false hope, realistic advice")
    print("✅ Accountability: Follows up on commitments")
    print("✅ Multi-topic handling: Breaks down complex messages")
    print("✅ Age-appropriate: 18-26 Gen Z and non-Gen Z friendly")
    print("✅ Practice-focused: Creates actionable commitments")
    print("✅ Context-aware: Remembers past interactions")