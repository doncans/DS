"""The iterator protocol: __iter__ and __next__."""


class RemoteController:
    """Iterate over TV channels one at a time."""

    def __init__(self, channels=None):
        self.channels = channels or ["HBO", "CNN", "TV5", "MaaTV", "Gemini"]
        self.index = -1

    def __iter__(self):
        return self

    def __next__(self):
        self.index += 1
        if self.index >= len(self.channels):
            raise StopIteration
        return self.channels[self.index]


if __name__ == "__main__":
    # A for loop calls next() until StopIteration and stops cleanly.
    for channel in RemoteController():
        print(channel)

    # Calling next() by hand needs to handle the end of the sequence.
    itr = iter(RemoteController())
    while True:
        try:
            print(next(itr))
        except StopIteration:
            print("No more channels")
            break
