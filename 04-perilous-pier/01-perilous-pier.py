def check_pattern(pattern: str, code: str, start: int) -> bool:
    for i, char in enumerate(code[start:start+len(pattern)]):
        if pattern[i] != "?" and char != "?" and pattern[i] != char:
            return False
    return True

def update_pattern(pattern: str, code: str, start: int) -> None:
    for i, char in enumerate(code[start:start+len(pattern)]):
        if pattern[i] == "?" and char != "?":
            pattern[i] = char

with open("input.txt") as file:
    barcodes: list[str] = [line.strip() for line in file.readlines()]

instructions: int = 0
for code in barcodes:
    for size in range(1, len(code)+1):
        pattern: str = list(code[:size])
        for i in range(0, len(code), size):
            if not check_pattern(pattern, code, i):
                break
            update_pattern(pattern, code, i)
        else:
            instructions += size
            break

print(instructions)
