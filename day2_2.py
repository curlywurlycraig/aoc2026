# program is actually just a bag of entries, order no longer matters.
# always pick the one with the longest.
# So I need to know distances for each remaining entry, and remaining counts

from count_ring import CountRing

ring = CountRing("roygbv")

def get_distance(a, b):
    ring.count_until(a)
    return ring.count_until(b)


def make_counts(input):
    result = {}
    for i in input:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    return result


def largest(counts, curr_char):
    remaining = (c[0] for c in counts.items() if c[1] > 0)
    return max(
        ((c, get_distance(curr_char, c)) for c in remaining), key=lambda x: x[1]
    )


if __name__ == "__main__":
    f = open("inputs/day2.txt")
    i = f.read()

    rearranged = ""
    counts = make_counts(i)
    curr_char = "r"
    while len(rearranged) < len(i):
        (char, dist) = largest(counts, curr_char)
        counts[char] -= 1
        rearranged += char
        curr_char = char

    inner_ring = CountRing("roygbv")
    total_dist = sum((inner_ring.count_until(x) for x in rearranged))
    print(rearranged)
    print(total_dist)
    