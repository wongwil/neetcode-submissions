class FreqStack:

    def __init__(self):
        self.maxfreq = 0
        self.stacks = defaultdict(list)
        self.counter = defaultdict(int)

    def push(self, val: int) -> None:
        self.counter[val] += 1
        count = self.counter[val]

        self.stacks[count].append(val)

        if count > self.maxfreq:
            self.maxfreq = count

    def pop(self) -> int:
        if self.maxfreq:
            val = self.stacks[self.maxfreq].pop()
            self.counter[val] -= 1
            if not self.stacks[self.maxfreq]:
                self.maxfreq -= 1

            return val
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()