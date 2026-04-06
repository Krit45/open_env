import sys
sys.path.append('.')
from env.environment import InboxEnv, Action
from pydantic import parse_obj_as

def run():
    import sys
    sys.path.append('.')
    env = InboxEnv()
    obs = env.reset()

    done = False
    total = 0

    while not done:
        # Mock action
        action_dict = {"action_type": "classify", "email_id": obs.emails[0]["id"] if obs.emails else "1"}
        action = parse_obj_as(Action, action_dict)
        obs, reward, done, _ = env.step(action)
        total += reward.score

    print("Score:", total)

if __name__ == "__main__":
    run()
