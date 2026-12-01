with open("input.txt") as file:
    ids: list[int] = [int(line) for line in file.readlines()]

occurrences: dict[int, int] = {i: ids.count(i) for i in ids}

sorted_occurrences: list[int] = [k for k, v in sorted(occurrences.items(), key = lambda x: x[1], reverse = False)]

top_ids: list[int] = [i for i in sorted_occurrences][:3]

print(top_ids[0] * top_ids[1] * top_ids[2])
