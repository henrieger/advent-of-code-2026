WAYPOINT_PATTERN: str = "roygbv"

pattern_index: int = 0
travel_distance: int = 0

with open("input.txt") as file:
    input: str = file.read().strip()

for char in input:
    pattern_index = (pattern_index + 1) % len(WAYPOINT_PATTERN)
    travel_distance += 1

    while WAYPOINT_PATTERN[pattern_index] != char:
        pattern_index = (pattern_index + 1) % len(WAYPOINT_PATTERN)
        travel_distance += 1

print(travel_distance)
