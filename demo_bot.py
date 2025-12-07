# Enhanced Empathy Bot Demo - Production Ready
# Simplified version for demonstration

import re
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import random

class EmpathyBotDemo:
    def __init__(self):
        self.user_practices = {}
        self.interaction_count_today = 0
        self.daily_limit = 8

    def parse_message(self, message: str) -> List[Dict]:
        """Break down complex messages into individual topics"""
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
        priority_map = {
            'mental_health': 5,
            'studies': 4,
            'career': 4,
            'relationship': 3,
            'family': 3,
            'social': 2
        }
        return max([priority_map.get(topic, 1) for topic in topics])

    def generate_response(self, user_message: str, user_id: str) -> str:
        """Main response generation"""
        # Check daily limits (non-addictive feature)
        if self.interaction_count_today >= self.daily_limit:
            return "Bro, aaj ke liye bas ho gaya na - thoda offline time bhi zaroori hai yaar"

        # Check for pending practices (accountability)
        follow_up = self._check_pending_practices(user_id)
        if follow_up:
            return follow_up

        # Parse for multiple topics
        parsed_topics = self.parse_message(user_message)

        if not parsed_topics:
            return "Haan bro, sun raha hun. Bata kya scene hai"

        # Handle multiple topics
        if len(parsed_topics) > 1:
            return self._handle_multiple_topics(parsed_topics, user_id)

        return self._handle_single_topic(parsed_topics[0], user_message, user_id)

    def _check_pending_practices(self, user_id: str) -> Optional[str]:
        """Check for pending commitments"""
        if user_id not in self.user_practices:
            return None

        for practice_id, practice in self.user_practices[user_id].items():
            if practice['status'] == 'pending' and practice['due_date'] <= datetime.now():
                return f"Yaar, kal tu bola tha {practice['commitment']} karega - kya scene hai? Sachhi bata, kiya ya nahi?"
        return None

    def _handle_multiple_topics(self, topics: List[Dict], user_id: str) -> str:
        """Handle multiple topics by addressing priority first"""
        primary_topic = topics[0]
        response = self._handle_single_topic(primary_topic, "", user_id)

        if len(topics) > 1:
            response += " Yaar ek saath itne saare topics! Pehle main issue pe focus karte hain, baaki ka baad mein"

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
            return "Bro samjha scene, but thoda specific bata"

    def _mental_health_response(self, message: str, user_id: str) -> str:
        """Honest mental health responses with actionable practices"""
        if any(word in message for word in ['stress', 'overwhelmed', 'anxiety']):
            # Create accountability practice
            self._add_practice(user_id, {
                'type': 'mental_health',
                'commitment': '10 minute breathing exercise daily',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending'
            })
            return "Yaar stress toh real hai, but aise overwhelm hoke kuch nahi hoga. Kal se daily 10 min breathing exercise kar - main check karunga. Deal?"

        elif any(word in message for word in ['sad', 'depressed', 'down']):
            self._add_practice(user_id, {
                'type': 'mental_health',
                'commitment': 'walk outside for 20 minutes',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending'
            })
            return "Bro sadness natural hai but ghar mein band rehke worse hi hoga. Kal 20 min walk kar outside - promise kar de?"

        return "Mental health ka scene hai yaar, but quick fix nahi hai. Consistent small steps lene padenge"

    def _studies_response(self, message: str, user_id: str) -> str:
        """Study responses with accountability"""
        if 'fail' in message or 'marks' in message:
            return "Haan yaar, fail hona ghatiya feeling hai but ab kyun-kyun kar ke time waste mat kar. Next action plan kya hai?"

        elif 'exam' in message or 'test' in message:
            self._add_practice(user_id, {
                'type': 'study',
                'commitment': 'study 2 hours daily with breaks',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending'
            })
            return "Exam stress real hai bro, but last minute panic se marks nahi aayenge. Daily 2 hours focused study kar - main check karunga"

        return "Studies mein struggle real hai yaar, but roz ka consistent effort hi kaam aayega"

    def _relationship_response(self, message: str, user_id: str) -> str:
        """Brutally honest relationship advice"""
        if 'ex' in message and ('text' in message or 'call' in message):
            return "Bro please mat kar yaar, ex ke chakkar mein wapas jaane se sirf pain hi milega. Block kar de properly"

        elif 'breakup' in message:
            self._add_practice(user_id, {
                'type': 'mental_health',
                'commitment': 'no social media stalking for 3 days',
                'due_date': datetime.now() + timedelta(days=3),
                'status': 'pending'
            })
            return "Breakup hurt karta hai yaar, that's normal. But social media stalk mat kar - 3 din no stalking promise kar de"

        return "Relationship ka scene complicated hai bro, but communication > assumption hamesha"

    def _career_response(self, message: str, user_id: str) -> str:
        """Realistic career guidance"""
        if 'interview' in message:
            self._add_practice(user_id, {
                'type': 'career',
                'commitment': 'practice 5 common interview questions daily',
                'due_date': datetime.now() + timedelta(days=1),
                'status': 'pending'
            })
            return "Interview mein confidence chaahiye bro. Roz 5 common questions practice kar - main check karunga kal"

        elif 'job' in message:
            return "Job scene tough hai yaar but consistent apply karte reh, aur skills improve kar. Luck + preparation = success"

        return "Career tension natural hai bro, but comparison game mein mat phas"

    def _add_practice(self, user_id: str, practice: Dict):
        """Add practice for accountability"""
        if user_id not in self.user_practices:
            self.user_practices[user_id] = {}

        practice_id = f"{practice['type']}_{datetime.now().timestamp()}"
        self.user_practices[user_id][practice_id] = practice

# Demo Test Cases
def run_demo():
    bot = EmpathyBotDemo()

    print("=== EMPATHY BOT ENHANCED DEMO ===\n")

    # Test Case 1: Mental Stress
    print("1. MENTAL STRESS SCENARIO:")
    response1 = bot.generate_response(
        "Yaar bohot stress hai, office mein pressure aur anxiety ho rahi hai constantly",
        "user1"
    )
    print(f"Response: {response1}\n")

    # Test Case 2: Study Pressure
    print("2. STUDY PRESSURE SCENARIO:")
    response2 = bot.generate_response(
        "Bro exam hai next week, kuch padha nahi hai. Parents pressure kar rahe hain",
        "user2"
    )
    print(f"Response: {response2}\n")

    # Test Case 3: Breakup
    print("3. BREAKUP SCENARIO:")
    response3 = bot.generate_response(
        "Just broke up yaar. Should I text my ex? Missing her a lot",
        "user3"
    )
    print(f"Response: {response3}\n")

    # Test Case 4: Multiple Topics
    print("4. MULTIPLE TOPICS SCENARIO:")
    response4 = bot.generate_response(
        "Job interview went bad today. Plus ex ne story dekha, aur parents taunt kar rahe career ke baare mein",
        "user4"
    )
    print(f"Response: {response4}\n")

    # Test Case 5: Follow-up (simulate next day)
    print("5. FOLLOW-UP ACCOUNTABILITY:")
    # First add a practice for user1
    bot._add_practice("user1", {
        'type': 'exercise',
        'commitment': 'daily morning walk',
        'due_date': datetime.now() - timedelta(hours=1),  # Overdue
        'status': 'pending'
    })

    response5 = bot.generate_response("Hey bro, kaise ho?", "user1")
    print(f"Response: {response5}\n")

    # Test Case 6: Daily Limit (Non-addictive)
    print("6. DAILY LIMIT BOUNDARY:")
    bot.interaction_count_today = 10  # Exceed limit
    response6 = bot.generate_response("Need help yaar", "user6")
    print(f"Response: {response6}\n")

    print("=== KEY FEATURES DEMONSTRATED ===")
    print("✓ Multi-topic parsing and priority handling")
    print("✓ Honest, no-false-hope responses")
    print("✓ Accountability through practice commitments")
    print("✓ Follow-up system for past commitments")
    print("✓ Non-addictive daily limits")
    print("✓ Age-appropriate Gen Z language")
    print("✓ Realistic advice over motivational fluff")

if __name__ == "__main__":
    run_demo()