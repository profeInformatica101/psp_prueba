def lower_num(num1, num2):
    if num1 <= num2:
        lowest = num1
    else:
        lowest = num2
    return lowest

first_num = int(input("Enter the first number:"))
second_num = int(input("Enter the sencond number: "))
print(lower_num(first_num, second_num))