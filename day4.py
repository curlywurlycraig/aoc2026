"""Day 4 solution.

??bg?v??

options: roygbv

it's constraint solving. I wonder if there's a good constraint solver in python.
hmm, actually the way I would have to model different length periods for this is painful with constraint solving.
Basically we want to choose entries for the wildcards such that we can pick the shortest looping period.

There's therefore probably a better way to think about this.
Actually, I think brute force might be best.

There are only 6 options for each loop attempt.
A simple upper bound is 6^6 per row, but I don't even think such a case actually exists.
"""

from itertools import cycle, islice
from collections import deque

CHARS = "roygbv"
MAX_LEN = 10

def instruction_iterator():
    """An iterator which returns the next candidate instruction.
    
    This is a brute force generation of instructions that starts from candidates of length 1.

    Breadth first, to find shortest first.
    """
    search_strs = deque(["r", "o", "y", "g", "b", "v"])
    while len(search_strs) > 0:
        curr = search_strs.popleft()
        yield curr

        if len(curr) == MAX_LEN:
            continue

        for char in CHARS:
            search_strs.append(curr + char)
        


def verify(barcode, instructions):
    """returns true if the barcode is read by the instructions.
    
    produce a string that is the instructions looped until it is the length of the barcode.
    compare each character, allowing any match on wildcards (? chars)
    """

    extended_instructions = ''.join(islice(cycle(instructions), len(barcode)))
    for i in range(len(barcode)):
        barcode_c = barcode[i]
        instr_c = extended_instructions[i]
        if barcode_c not in [instr_c, "?"]:
            return False

    return True


def solution_len(barcode):
    for instr in instruction_iterator():
        if verify(barcode, instr):
            print(barcode, len(instr), instr)
            return len(instr)


if __name__ == "__main__":
    f = open("inputs/day4.txt")

    i = f.read().splitlines()

    print(sum(solution_len(barcode) for barcode in i))
