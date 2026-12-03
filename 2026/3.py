def part1(data):
    count = 0
    for r in range(len(data)):
        for c in range(len(data[r])):
            if tree(r,c, data):
                for sc in range(c+1, len(data[r])):
                    if tree(r, sc, data):
                        size = sc - c
                        if tree(r+size, c, data) and tree(r+size, sc, data):
                            count += 1
    return count

def tree(r, c, data):
    if r < 0 or c < 0 or r >= len(data) or c >= len(data[0]):
        return False
    return data[r][c] == "#"

def part2(data):
    count = 0
    for r in range(len(data)):
        for c in range(len(data[r])):
            if tree(r,c, data):
                for sc in range(c+1, len(data[r])):
                    for sr in range(r, len(data)):
                        if not (sc == c and sr == r):
                            if tree(sr, sc, data):
                                diffc = sc - c
                                diffr = sr - r
                                # rotato potato
                                if tree(r+diffc, c-diffr, data) and tree(sr+diffc, sc-diffr, data):
                                    count += 1
    return count


def main():
    input = open("inputs/3.sam").readlines()

    data = [[x for x in line.strip()] for line in input if line.strip() != '']

    print("I: \t", part1(data))
    print("II: \t", part2(data))

if __name__ == "__main__":
    main()