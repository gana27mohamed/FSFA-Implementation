
from counters import OverlappingCounter, ForbiddenCounter

oc = OverlappingCounter()
fc = ForbiddenCounter()

# Test 1: Prefix and suffix do not overlap
print("OC Test 1:", oc.is_valid(2, 4))

# Test 2: Prefix and suffix overlap
print("OC Test 2:", oc.is_valid(4, 2))

# Test 3: Forbidden character does not exist
text = "abxyzcd"
print("FC Test 1:", fc.is_valid(text, 2, 5, "b"))

# Test 4: Forbidden character exists
text = "abxb ycd"
print("FC Test 2:", fc.is_valid(text, 2, 6, "b"))

