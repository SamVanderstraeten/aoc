import math

def part1(data):
    total = 0
    for barcode in data:
        mx = len(barcode)+1
        for n in range(1, mx): # window
            window = barcode[0:n]
            for i in range(1, math.ceil(mx/n)):
                part = ""
                if ((i+1)*n < mx):
                    part = barcode[i*n:(i+1)*n]
                else:
                    part = barcode[i*n:]
                window = is_match(window, part)
                if window == "xxx":
                    break
            if window != "xxx":
                total += n
                break
                
    return total

def is_match(w, p):
    if w == "xxx":
        return window
    
    window = list(w)
    part = list(p)
    
    for i in range(len(part)):
        if window[i] != part[i] and part[i] != "?" and window[i] != "?":
            return "xxx"
        elif window[i] == "?":
            window[i] = part[i]
    return "".join(window)

def main():
    input = open("inputs/4.sam").readlines()

    data = [x.strip() for x in input]
    print("I: \t", part1(data))

    long = ["".join(data)]
    print("II: \t", part1(long))

if __name__ == "__main__":
    main()