class CountRing:
    def __init__(self, items):
        self.items = list(items)
        self.idx = 0

    def _curr(self):
        return self.items[self.idx]

    def _advance(self):
        self.idx += 1
        if self.idx >= len(self.items):
            self.idx = 0

    def count_until(self, value):
        count = 0
        while self._curr() != value or count == 0:
            count += 1
            self._advance()

        return count
