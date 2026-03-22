def decide_action(state, intensity, stress, energy):
    if state in ["stressed", "anxious"]:
        if intensity >= 4:
            return "box_breathing"
        else:
            return "journaling"

    if state == "tired":
        if energy <= 2:
            return "rest"
        else:
            return "light_planning"

    if state == "calm":
        if energy >= 4:
            return "deep_work"
        else:
            return "movement"

    return "pause"


def decide_time(state, intensity, time_of_day):
    if intensity >= 4:
        return "now"

    if time_of_day == "morning":
        return "within_15_min"

    if time_of_day == "afternoon":
        return "later_today"

    if time_of_day == "evening":
        return "tonight"

    return "tomorrow_morning"