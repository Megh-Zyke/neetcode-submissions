class MinStack:

    def __init__(self):
        self.stack = [] 
        self.minimum = [float("inf")]

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.minimum.append(min(self.minimum[-1] ,val))

    def pop(self) -> None:
        self.stack = self.stack[:-1]
        self.minimum = self.minimum[:-1]
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minimum[-1]

        
