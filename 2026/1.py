def part1(data):
    counter = {}
    for n in data:
        if not n in counter.keys(): 
            counter[n] = 0
        counter[n] += 1

    p = 1
    for i in range(3):
        k = max(counter, key=counter.get)
        p *= int(k)
        counter[k] = -1

    return p


def part2(data):
    counter = {}
    for n in data:
        if not n in counter.keys(): 
            counter[n] = 0
        counter[n] += 1

    p = 1
    for i in range(3):
        k = min(counter, key=counter.get)
        p *= int(k)
        counter[k] = 9999

    return p


def main():
    input = open("inputs/1.sam").readlines()

    data = [line.strip() for line in input if line.strip() != '']

    print("I: \t", part1(data))
    print("II: \t", part2(data))

if __name__ == "__main__":
    main()