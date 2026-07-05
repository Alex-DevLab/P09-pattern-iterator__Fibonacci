class FibonacciSeq:
    def __init__(self, amount):
        if amount < 0:
            raise ValueError("Amount should be positive number")
        self._f0 = 0
        self._f1 = 1
        self._amount = amount
        self._step = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._amount <= 0:
            raise StopIteration
        elif self._step == 0:
            self._step += 1
            self._amount -= 1
            return 0
        else:
            temp = self._f0 + self._f1
            self._f0 = self._f1
            self._f1 = temp
            self._amount -= 1
            return self._f0