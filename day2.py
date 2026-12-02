# basically we need a ring that lets me count until a value, and advances.
# itertools.cycle consumes with takewhile, unfortunately.
# so I need my own class. the interface is that it takes an iterator,
# and then lets me count_until.
# This involves taking a predicate and peeking rather than popping.

from count_ring import CountRing

ring = CountRing("roygbv")

if __name__ == "__main__":
    f = open("inputs/day2.txt")
    i = f.read()

    print(sum((ring.count_until(x) for x in i)))
