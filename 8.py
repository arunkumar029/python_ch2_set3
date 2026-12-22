for i in range(2, 6):
    print("Table of", i)

    for j in range(1, 11):
        result = i * j

        if result % 3 == 0:
            print(i, "x", j, "=", result)

    print()