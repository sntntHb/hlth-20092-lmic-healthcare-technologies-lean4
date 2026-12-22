import random
from fractions import Fraction
rng = random.Random(20092)
for _ in range(5000):
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(10, 80), 1); p0 = p1 + Fraction(rng.randint(10, 250), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
    g = Fraction(rng.randint(50, 2000), 1); t1 = Fraction(rng.randint(1, 10), 1); t0 = t1 + Fraction(rng.randint(1, 20), 1)
    assert g * t0 - g * t1 == g * (t0 - t1) > 0
assert Fraction(6000, 30) - Fraction(6000, 150) == 160
print("HLTH-20092 VERIFY_ALL_PASS (5000 trials)")
