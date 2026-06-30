number = int(input("Enter your number: "))

for row in range(1, 13):
    print("Multiplication Table")
    for col in range(1, 11):
        print(f"{row} X {col} = {row * col}")
        # print(row * col, end="\t")