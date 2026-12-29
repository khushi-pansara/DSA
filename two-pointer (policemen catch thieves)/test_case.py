from logic import catch_thieves
import random
assert catch_thieves(list("PTPT"), 1) == 2
assert catch_thieves(list("TTPT"), 1) == 1
for _ in range(1000):
    a = [random.choice("PT") for _ in range(8)]
    catch_thieves(a, random.randint(1,4))
print("All Test Cases Passed!")