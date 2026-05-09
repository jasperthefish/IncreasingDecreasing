def increasing_decreasing(num, temp):
    if (num < 1) or (num > temp):
        return
    print(num)
    increasing_decreasing(num-1, temp)
    print(num)

n = int(input("Enter an integer: "))
increasing_decreasing(n, n)