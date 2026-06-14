def calculate_average(scores):
    valid = [s for s in scores if isinstance(s, (int, float))]
    if not valid:
        return 0
    return sum(valid) / len(valid)