from collections import Counter
import math

if __name__ == "__main__":
    file = open("inputs/day1.txt")
    as_lines = file.read().splitlines()

    counts = Counter(as_lines)
    top_three = counts.most_common()[:3]
    top_three_as_ints = map(lambda x: int(x[0]), top_three)

    bottom_three = counts.most_common()[-3:]
    bottom_three_as_ints = map(lambda x: int(x[0]), bottom_three)

    top_product = math.prod(top_three_as_ints)
    bottom_product = math.prod(bottom_three_as_ints)
    print("top 3: ", top_product)
    print("bottom 3: ", bottom_product)