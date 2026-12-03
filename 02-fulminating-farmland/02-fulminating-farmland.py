WAYPOINT_PATTERN: str = "oygbvr"  # Shifted to the right by 1 so sorting works

with open("input.txt") as file:
    input: str = file.read().strip()

sorted_input: list[str] = sorted(input, key = lambda x: WAYPOINT_PATTERN.find(x), reverse=True)

pattern_index: int = len(WAYPOINT_PATTERN) - 1
traveled_distance: int = 0

for char in sorted_input:
    if char == WAYPOINT_PATTERN[pattern_index]:
        traveled_distance += len(WAYPOINT_PATTERN)
    else:
        new_index: int = WAYPOINT_PATTERN.find(char)
        traveled_distance += (new_index - pattern_index) % len(WAYPOINT_PATTERN)
        pattern_index = new_index

print(traveled_distance)
