import random
import string

def generate_assignment_code():
    return "PY-" + "".join(random.choice(string.ascii_uppercase + string.digits) for _ in range(4))