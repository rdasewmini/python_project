#Q1

total = 0

for i in range(5):
    mark = float(input("Enter mark: "))
    total += mark

average = total / 5

print("Total:", total)
print("Average:", average)

if average >= 50:
    print("Pass")
else:
    print("Fail")

#Q2

while True:
    pin = input("Enter PIN: ")

    if pin == "1234":
        print("Access Granted")
        break
    else:
        print("Incorrect PIN. Try again.")
#Q 3

total = 0

for i in range(5):
    price = float(input("Enter item price: "))
    total += price

if total > 5000:
    discount = total * 0.20
else:
    discount = 0
final_amount = total - discount

print("Total Amount:", total)
print("Discount:", discount)
print("Final Payable Amount:", final_amount)



#Q4

even_count = 0
odd_count = 0

for i in range(5):
    num = int(input("Enter number: "))

    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)

