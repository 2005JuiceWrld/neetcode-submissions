class MinStack:

    def __init__(self):
        self.minstack = []

    def push(self, val: int) -> None:
        self.val = val
        self.minstack.append(self.val)

    def pop(self) -> None:
        del self.minstack[-1]

    def top(self) -> int:
        topele = self.minstack[-1]
        return topele

    def getMin(self) -> int:
        minele = min(self.minstack)
        return minele