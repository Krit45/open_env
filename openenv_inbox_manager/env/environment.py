import random
from typing import Dict, Any, List, Optional, Tuple
from pydantic import BaseModel
import yaml

# No config load at import to avoid issues
config = {'tasks': ['workflow']}  # Mock

class Obs(BaseModel):
    emails: List[Dict[str, str]]  # list of email dicts {subject, body, sender, id}
    inbox_state: Dict[str, Any]

class Action(BaseModel):
    action_type: str  # 'classify', 'delete', 'archive', etc.
    email_id: str
    label: Optional[str] = None  # e.g., 'spam', 'important'

class Reward(BaseModel):
    score: float  # 0.0-1.0
    info: Dict[str, Any]

class InboxEnv:
    def __init__(self):
        self.emails = self._generate_mock_emails()
        self.current_obs = self._initial_obs()
        self.done = False
        self.total_score = 0.0
        self.task = config['tasks'][0] if config['tasks'] else 'workflow'  # Default

    def _generate_mock_emails(self) -> List[Dict[str, str]]:
        return [
            {'id': '1', 'sender': 'spam@ads.com', 'subject': 'Free money!', 'body': 'Click here...'},
            {'id': '2', 'sender': 'boss@work.com', 'subject': 'Urgent meeting', 'body': 'Today at 3pm'},
            {'id': '3', 'sender': 'friend@example.com', 'subject': 'Weekend plans?', 'body': "Let's hang out"},
        ]

    def _initial_obs(self) -> Obs:
        return Obs(emails=self.emails[:], inbox_state={'unread': 3, 'flagged': []})

    def reset(self) -> Obs:
        self.emails = self._generate_mock_emails()
        self.current_obs = self._initial_obs()
        self.done = False
        self.total_score = 0.0
        return self.current_obs

    def step(self, action: Action) -> Tuple[Obs, Reward, bool, Dict[str, Any]]:
        if action.action_type == 'classify' and action.email_id in [e['id'] for e in self.emails]:
            # Mock grading
            email = next(e for e in self.emails if e['id'] == action.email_id)
            correct = random.random() > 0.5  # Mock
            score = 1.0 if correct else 0.0
            self.total_score += score

            # Update state
            self.emails = [e for e in self.emails if e['id'] != action.email_id]
            self.current_obs.inbox_state['unread'] -= 1

            reward = Reward(score=score, info={'classified': email['subject']})

            self.done = len(self.emails) == 0
            self.current_obs.emails = self.emails[:]
            return self.current_obs, reward, self.done, {'task': self.task}

        # Invalid action
        reward = Reward(score=0.0, info={'error': 'Invalid action'})
        return self.current_obs, reward, self.done, {}

    def state(self) -> Dict[str, Any]:
        return {
            'obs': self.current_obs.dict(),
            'total_score': self.total_score,
            'done': self.done
        }

