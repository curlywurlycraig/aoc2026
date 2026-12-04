"""Day 4 part 2 solution.

I have an idea. I can just break the full barcode into length N segments, and
see if the result is compatible, and if not, move on to next N

e.g., their example:

rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r

N=1:

r
r
o <- violation here, not possible, increment N
?
?
...

rr
o? <- violation here, not possible, increment N
??
...


until eventually at N = 16:

rro???g?g?????r?
??????g???yy?v?o
???vb?g???y??v?o
r????r?o????????
r??v?r

no violations, so basically "OR" the columns:

rrovbrgog?yy?v?o

But in fact we'll probably end up with no wildcards left.
If we do though, we can literally fill it with anything because that means every
cycle finds a wildcard in that position.
"""


def collapse(barcode, cycle_len):
    """Returns a string of length cycle_len where each character is the matching character (or wildcard) in that column when breaking the barcode into chunks.

    Effectively applies "OR" to a list of strings with wildcards.

    Returns None if no such match exists.
    
    pseudo:

    result = ""
    break the barcode into chunks of len cycle_len
    for each character position in the chunks:
        push "?" to result
        for each chunk
            if rightmost result char is wildcard, update it to be this char and continue

            if this char doesn't match rightmost char in result, return None
            
    return result
    """

    chunks = [
        barcode[i:i+cycle_len]
        for i in range(0, len(barcode), cycle_len)
    ]
    result = ""
    for i in range(len(chunks[0])):
        result += "?"
        for chunk in chunks:
            if len(chunk) < i+1:
                continue

            curr_char = chunk[i]
            rightmost = result[-1:]

            if rightmost == "?":
                result = result[:-1] + curr_char
                continue

            if curr_char == "?":
                continue

            if curr_char != rightmost:
                return None

    return result


if __name__ == "__main__":
    f = open("inputs/day4.txt")

    barcode = "".join(f.read().splitlines())

    for i in range(1, len(barcode)+1):
        if i == 0:
            continue

        result = collapse(barcode, i)
        if result is not None:
            print(len(result), result)
            break

