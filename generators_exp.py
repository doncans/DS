"""Generators.

A generator function returns an iterator. Each `yield` hands back one value
and pauses the function with its local state kept, so values are produced
lazily and memory stays small.

Compared with writing an iterator class:
1. You don't need to define __iter__() and __next__().
2. You don't need to raise StopIteration yourself.
"""


def greetings():
    yield "Hello"
    yield "Siddu"
    yield "How are you?"


def read_in_chunks(items, size):
    """Yield successive chunks of `size` items, a common pattern for batching."""
    for start in range(0, len(items), size):
        yield items[start:start + size]


if __name__ == "__main__":
    for message in greetings():
        print(message)

    # Calling next() past the last value raises StopIteration;
    # a default value avoids the exception.
    itr = greetings()
    print(next(itr), next(itr), next(itr))
    print(next(itr, "no more messages"))

    # Generator expressions are lazy too.
    squares = (n * n for n in range(5))
    print(sum(squares))

    print(list(read_in_chunks(list(range(7)), 3)))
