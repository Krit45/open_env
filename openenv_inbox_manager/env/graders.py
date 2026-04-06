def grade_reply(reply, expected_keywords):
    score = 0
    for kw in expected_keywords:
        if kw in reply.lower():
            score += 1
    return score / len(expected_keywords)


def grade_workflow(actions_log):
    score = 0
    if "classify" in actions_log:
        score += 0.3
    if "reply" in actions_log:
        score += 0.4
    if "schedule" in actions_log:
        score += 0.3
    return score
