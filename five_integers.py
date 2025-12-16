number_one = int(input("Enter first number : "))
number_two = int(input("Enter second number : "))
number_three = int(input("Enter third number : "))
number_four = int(input("Enter first number : "))
number_five = int(input("Enter second number : "))

smallest = 0
largest = 0

if(number_one > smallest):
    smallest = number_one
if(number_two < smallest):
    smallest = number_two
if(number_three < smallest):
    smallest = number_three
if(number_four < smallest):
    smallest = number_four
if(number_five < smallest):
    smallest = number_five
print("Smallest numnber is ", smallest)

if(number_one > largest):
    largest = number_one
if(number_two > largest):
    largest = number_two
if(number_three > largest):
    largest = number_three
if(number_four > largest):
    largest = number_four
if(number_five > largest):
    largest = number_five
print("largest numnber is ",largest)
