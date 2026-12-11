def pattern(num):
    mid = num // 2

    for i in range(num):
        for j in range(num):
            if i == 0 or i == num - 1 or i == mid:
                print("*", end=" ")
            elif j == 0 or j == num - 1 or j == mid:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

num = int(input("Enter a Number: "))
pattern(num)