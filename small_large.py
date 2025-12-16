number_one = int(input("Enter first number : "))
number_two = int(input("Enter second number : "))
number_three = int(input("Enter third number : "))

sum = number_one + number_two + number_three
print(sum)
average = sum / 3
print(average)

largest = 0
smallest = 0

if(number_one > largest):
    largest = number_one
if(number_two > largest):
    largest = number_two
if(number_three > largest):
    largest = number_three
print("largest numnber is ",largest)

if(number_one > smallest):
    smallest = number_one
if(number_two < smallest):
    smallest = number_two
if(number_three < smallest):
    smallest = number_three
print("Smallest numnber is ", smallest)


