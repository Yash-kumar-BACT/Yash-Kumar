# Part 1: List Practice
numbers = [12, 25, 30, 42, 57]
print("List of numbers:")
print(numbers)
print("First element:", numbers[0])
print("Last element:", numbers[-1])

numbers.append(68)
print("After append:", numbers)

numbers.insert(2, 99)
print("After insert at position 2:", numbers)

numbers.remove(30)
print("After removing 30:", numbers)

# Part 2: Tuple Practice
colors = ("Red", "Green", "Blue", "Yellow")
print("\nTuple of colors:")
print(colors)
print("Second element:", colors[1])
print("Count of 'Blue':", colors.count("Blue"))

# Part 3: Dictionary Practice
student = {"name": "Ali", "age": 20, "city": "Karachi"}
print("\nDictionary:")
print("Name:", student["name"])
print("Age:", student["age"])
print("City:", student["city"])

student["course"] = "Python"
print("After adding course:", student)

student["age"] = 21
print("After updating age:", student)

student.pop("city")
print("After removing city:", student)

# Part 4: For Loop Practice
print("\nNumbers from 1 to 10:")
for i in range(1, 11):
    print(i, end=" ")
print()

print("Items in list using loop:")
for num in numbers:
    print(num, end=" ")
print()

print("Even numbers in the list:")
for num in numbers:
    if num % 2 == 0:
        print(num, end=" ")
print()

# Part 5: Logic Building
sum_numbers = sum(numbers)
print("\nSum of numbers:", sum_numbers)
print("Largest number:", max(numbers))

# Part 6: Mini Project - Shopping Cart
print("\nShopping Cart")
cart = []
for i in range(3):
    item = input(f"Enter item {i + 1}: ")
    cart.append(item)

print("Your shopping cart items:")
for item in cart:
    print(item)
