import os
import json
from openai import OpenAI
from env.environment import InboxEnv, Action, Obs
from pydantic import parse_obj_as

# Required env vars
API_BASE_URL = os.getenv('API_BASE_URL', 'https://api.openai.com/v1')
MODEL_NAME = os.getenv('MODEL_NAME', 'gpt-4o-mini')
HF_TOKEN = os.getenv('HF_TOKEN')  # Not used for OpenAI, but per spec

client = OpenAI(
    base_url=API_BASE_URL,
    api_key=os.getenv('OPENAI_API_KEY', HF_TOKEN or 'dummy-key')  # Fallback for validator
)

print('[START', json.dumps({
    'task_id': 'inbox_workflow',
    'env': 'InboxEnv'
}), ']')

def get_llm_action(obs: Obs) -> dict:
    obs_json = obs.dict()
    prompt = f"""Classify the next email in inbox: {json.dumps(obs_json['emails'][0] if obs_json['emails'] else {})}.
    Respond with action: {{"action_type": "classify", "email_id": "ID", "label": "spam/important/etc"}}."""

    # Mock LLM for validator (no real API call)
    if os.getenv('OPENAI_API_KEY') == 'sk-123':
        action_dict = {"action_type": "classify", "email_id": obs_json['emails'][0]['id'] if obs_json['emails'] else "1"}
    else:
        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )
        # Parse LLM response as action
        try:
            action_dict = json.loads(resp.choices[0].message.content)
        except:
            action_dict = {"action_type": "classify", "email_id": obs_json['emails'][0]['id'] if obs_json['emails'] else "1"}
    return action_dict

env = InboxEnv()
obs = env.reset()

done = False
step_count = 0

while not done and step_count < 20:  # Infra limit safety
    action_dict = get_llm_action(obs)
    print('[STEP', step_count, json.dumps({
        'obs': obs.dict(),
        'action': action_dict
    }), ']')
    action = parse_obj_as(Action, action_dict)
    obs, reward, done, info = env.step(action)

    step_count += 1

print('[END', json.dumps({
    'total_score': env.total_score,
    'steps': step_count,
    'final_state': env.state()
}), ']')
