from itertools import product

class Button:
    def __init__(self, operation: str) -> None:
        self.text = f"[{operation}]"
        if operation == "bksp":
            self.num = None
            self.target = None
            self.op = lambda x: x[:-1] if len(x) > 1 else "0"
        elif operation == "oct":
            self.num = None
            self.target = None
            self.op = lambda x: oct(int(x))[2:]
        elif operation.startswith("*"):
            self.num = int(operation[1:])
            self.target = None
            self.op = lambda x: str(int(x) * self.num)
        elif operation.startswith("/"):
            self.num = int(operation[1:])
            self.target = None
            self.op = lambda x: str(int(x) // self.num)
        elif "->" in operation: 
            self.num = int(operation[-1])
            self.target = int(operation[0])
            self.op = lambda x: x.replace(str(self.target), str(self.num))
        else:
            self.num = int(operation)
            self.target = None
            self.op = lambda x: x + str(self.num) if x != "0" else str(self.num)
            
    def __repr__(self) -> str:
        return f"{self.text}"

    def __str__(self) -> str:
        return f"{self.text}"

with open("input.txt") as file:
    inputs: list[str] = file.read().split(" ")

buttons: list[Button] = [Button(inp.replace("[", "").replace("]", "").strip()) for inp in inputs]
button_combinations = (
    list(product(buttons, repeat=1)) + 
    list (product(buttons, repeat=2)) + 
    list(product(buttons, repeat=3))
)
numbers: set[int] = set()

for combination in button_combinations:
    inp: str = "0"
    for button in combination:
        inp = button.op(inp)
    numbers.add(int(inp))

print(sorted(numbers))
print(sum(numbers))
