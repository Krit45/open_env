class WorkflowTask:
    def init_state(self):
        return {
            "inbox": [
                {
                    "id": "1",
                    "sender": "boss@company.com",
                    "subject": "Client meeting",
                    "body": "Schedule with client and confirm"
                }
            ],
            "steps": {
                "classified": False,
                "replied": False,
                "scheduled": False
            }
        }

    def apply_action(self, state, action):
        if action["action_type"] == "classify":
            state["steps"]["classified"] = True
        elif action["action_type"] == "reply":
            state["steps"]["replied"] = True
        elif action["action_type"] == "schedule":
            state["steps"]["scheduled"] = True

        done = all(state["steps"].values())
        return {"done": done}

    def compute_reward(self, state, action):
        score = sum(state["steps"].values()) / 3
        return {"score": score, "feedback": "progressive reward"}


def get_task(name):
    return WorkflowTask()
