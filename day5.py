"""Day 5 part 1 solution.

I need a list of actions.
I need to parse all of the actions.

I need to generate all combos.
"""

from enum import Enum

class ActionOp(Enum):
    NUM = 1
    MULT = 2
    DIV = 3
    REPLACE = 4
    OCT = 5
    BKSP = 6


class Action:
    def __init__(self, op, *args):
        self.op = op
        self.args = args

    def act(self, num):
        if self.op == ActionOp.NUM:
            if num == 0:
                return self.args[0]
            else:
                return int(str(num) + str(self.args[0]))

        if self.op == ActionOp.MULT:
            return num * self.args[0]

        if self.op == ActionOp.DIV:
            return num // self.args[0]

        if self.op == ActionOp.REPLACE:
            return replace_digit(num, self.args[0], self.args[1])

        if self.op == ActionOp.OCT:
            return to_oct(num)

        if self.op == ActionOp.BKSP:
            if len(str(num)) == 1:
                return 0

            return int(str(num)[:-1])

    def __str__(self):
        return f"{self.op}: {self.args}"

    def __repr__(self):
        return self.__str__()

def replace_digit(num, a, b):
    """replaces all a with b in the input num."""
    return int(str(num).replace(a, b))

def to_oct(num):
    return int(oct(num)[2:])

def parse_actions(input_str):
    results = []

    in_action = False
    for i, char in enumerate(input_str):
        if char == " ":
            continue

        if char == "[":
            in_action = True
            continue

        if not in_action:
            continue

        if char == "]":
            in_action = False
            continue

        next_char = input_str[i+1]
        prev_char = input_str[i-1]
        if char.isdigit() and next_char == "]" and prev_char == "[":
            results.append(Action(ActionOp.NUM, int(char)))
            continue

        if char == "o":
            results.append(Action(ActionOp.OCT))
            continue

        if char == "b":
            results.append(Action(ActionOp.BKSP))
            continue

        if char == "*":
            results.append(Action(ActionOp.MULT, int(next_char)))
            continue

        if char == "/":
            results.append(Action(ActionOp.DIV, int(next_char)))
            continue

        if char.isdigit() and next_char == "-":
            other_digit = input_str[i+3]
            results.append(Action(ActionOp.REPLACE, int(char), int(other_digit)))
            continue


    return results


if __name__ == "__main__":
    f = open("inputs/day5_test.txt")
    i = f.read()

    print(parse_actions(i))
