"""Public feasibility probe only. Never reuse this seed for evaluation."""
import hashlib
import random

seen = set()
counter = 0
for count in (2, 6):
    for family in range(4):
        accepted = 0
        while accepted < count:
            if counter >= 10000:
                raise RuntimeError("Case limit")
            key = "00"*32 + "/" + str(counter)
            counter += 1
            rng = random.Random(int(hashlib.sha256(key.encode()).hexdigest(), 16))
            order = list(range(4))
            rng.shuffle(order)
            flips = [rng.randrange(2) for _ in order]
            visible = set(rng.sample(range(16), 8))
            table = []
            for row in range(16):
                bits = [int(x) for x in format(row, "04b")]
                a, b, c, d = [bits[i] ^ f for i, f in zip(order, flips)]
                table.append(int((a and b, a or (b and c), b if a else c,
                                  a+b+c+d >= 3)[family]))
            if tuple(table) in seen or any(
                len({table[i] for i in indices}) < 2
                for indices in (visible, set(range(16)) - visible)
            ):
                continue
            seen.add(tuple(table))
            accepted += 1
print(len(seen), "unique toy tasks in", counter, "attempts")
