import random

KEYS = ["a", "b", "c", "d"]
VALS = ["1", "2", "3"]

def _seq(rng):
    L = rng.randint(1, 30)
    cmds = []
    for _ in range(L):
        r = rng.random()
        if r < 0.30:
            cmds.append(f"SET {rng.choice(KEYS)} {rng.choice(VALS)}")
        elif r < 0.50:
            cmds.append(f"GET {rng.choice(KEYS)}")
        elif r < 0.62:
            cmds.append(f"DELETE {rng.choice(KEYS)}")
        elif r < 0.74:
            cmds.append(f"COUNT {rng.choice(VALS)}")
        elif r < 0.86:
            cmds.append("BEGIN")
        elif r < 0.93:
            cmds.append("ROLLBACK")
        else:
            cmds.append("COMMIT")
    return cmds

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = [(_seq(rng),) for _ in range(n)]
    pinned = [
        ["SET a 10", "GET a"],
        ["GET x"],
        ["SET a 1", "SET b 1", "COUNT 1", "DELETE a", "COUNT 1"],
        ["BEGIN", "SET a 1", "ROLLBACK", "GET a"],
        ["SET a 10", "BEGIN", "SET a 20", "GET a", "ROLLBACK", "GET a"],
        ["BEGIN", "SET a 1", "BEGIN", "SET a 2", "COMMIT", "GET a"],
        ["ROLLBACK"],
        ["BEGIN", "SET a 1", "BEGIN", "ROLLBACK", "GET a"],
        ["SET a 1", "BEGIN", "DELETE a", "COUNT 1", "ROLLBACK", "COUNT 1"],
        ["COMMIT"],
        ["BEGIN", "BEGIN", "BEGIN", "SET a 9", "COMMIT", "GET a"],
    ]
    for c in pinned:
        cases.append((c,))
    return cases
