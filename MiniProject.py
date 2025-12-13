    # Mini Project - print(), indentation rules, comments, variables, data types overview, input/output

# Input Section
name = input("Enter student name: ")
rollno = input("Enter roll number: ")

maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

# Processing Section
total = maths + science + english
average = total / 3

if average >= 35:
    result = "PASS"
else:
    result = "FAIL"

# Output Section
print("\n----- Student Report Card -----")
print("Name : ", name)
print("Roll No : ", rollno)
print("Total : ", total)
print("Average : ", round(average, 2)) # rounding to 2 decimal places
# format function: print(f"Average: {average:.2f}")" can also be used to round to 2 decimal places, and if we are using format function then print ke baad f likhna is compulsory
print("Result : ", result)


# Mini Project 2 - Using int, float, bool, str, type conversion
# type() function, dynamic typing

# Input Section
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
is_member = bool(int(input("Are you a member? (1 for Yes, 0 for No): ")))

# Processing Section
total_cost = price * quantity

if is_member:
    final_amount = total_cost * 0.9     # 10% discount for members
else:
    final_amount = total_cost

# Output Section
print("\n------ Shopping Bill ------")
print("Product Name : ", product_name)
print("Price : ", price)
print("Quantity : ", quantity)
print("Member : ", is_member)
print("Total Cost : ", total_cost)
print("Final Amount : ", final_amount)

# Display data types
print("\n------ Data Types ------")
print("Type of product_name :", type(product_name))
print("Type of price :", type(price))
print("Type of quantity :", type(quantity))
print("Type of is_member :", type(is_member))
print("Type of final_amount :", type(final_amount))
