def part1(data):
    current = 'r'

    steps = 0
    for d in data:
        dst = dist(current, d)
        print(f'Distance {current} - {d} = {dst}')
        steps += dst
        current = d

    return steps

def dist(current, next):
    all = "roygbv"
    c = all.find(current)
    n = all.find(next)

    return n-c if n>c else n+len(all)-c

def part2(data):
    all = "rvbgyo"
    current = 'r'

    steps = 0
    for l in all:
        c = count(l, data)
        if c > 0:
            steps += dist(current, l)
            current = l
        if c > 1:
            steps += (c-1) * 6

    return steps

def count(item, data):
    c = 0
    for d in data:
        if d == item:
            c += 1
    return c

def main():
    input = open("inputs/2.sam").readline()

    data = [l for l in input]

    print("I: \t", part1(data))
    print("II: \t", part2(data))

if __name__ == "__main__":
    main()