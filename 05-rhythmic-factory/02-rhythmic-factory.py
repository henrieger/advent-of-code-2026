import sys

sys.setrecursionlimit(10000)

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


search_list: list[bool] = [True] + [False for _ in range(9999)]
def search_step(inp: str, buttons: list[Button], i: int = 0) -> None:
    for button in buttons:
        res: int = int(button.op(inp))
        if res > 9999:
            res = int(inp)
        if not search_list[res]:
            search_list[res] = True
            search_step(str(res), buttons, i+1)

with open("input.txt") as file:
    inputs: list[str] = file.read().split(" ")

buttons: list[Button] = [Button(inp.replace("[", "").replace("]", "").strip()) for inp in inputs]
search_step("0", buttons)

sum: int = 0
for i in range(len(search_list)):
    if search_list[i]:
        sum += i

print(sum)
