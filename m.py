def test_range(lower, upper, number):
    if number in range(lower, upper + 1):
        print("The number is in the range.")
    else:
        print("The number is not in the range.")

upper=int(input("Enter the upper limit: "))
lower=int(input("Enter the lower limit: "))
number=int(input("Enter the number: "))
test_range(lower, upper, number)
test_range(1, 10, 5)
test_range(1, 10, -3)