class MinStack:

    def __init__(self):
        self.arr: list[int] = []
        self.min_stack: list[int] = []
        
    def push(self, val: int) -> None:
        self.arr.append(val)

        if not self.min_stack or val < (stack_min := self.min_stack[-1]):
            self.min_stack.append(val)
        else: 
            self.min_stack.append(stack_min)



         
    def pop(self) -> None:
        self.arr.pop()
        self.min_stack.pop()


    def top(self) -> int:
        return self.arr[-1]
        

    def getMin(self) -> int:
        return self.min_stack[-1]
        
