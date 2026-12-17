#1. Take two numbers and perform all seven arithmetic operations.
a = 20
b = 10

print("Addition :", a + b)
print("Subtract :", a - b)
print("Multiplication :", a * b)
print("Division :", a / b)
print("Floor Division :", a // b)
print("modulus :", a % b)
print("Exponent :", a ** 2)

#2. Check whether a number is even or odd using modulus.

num = int(input("Enter the number:"))
print("Even:", num % 2==0)


#3. Check whether a person is eligible to vote (age >= 18).

age = int(input("Enter your age:"))
print("eligible:", age >= 18)

#4. Take three numbers and check whether all are greater than 10.

num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))
num3 = int(input("enter third number:"))
if num1 > 10 and num2 >10 and num3 > 10:
    print("All three number is greater then 10")
else:
    print("All three number is smaller then 10")
    
    
#5. Calculate the final price after a user-entered discount.

price = float(input("Enter the price:"))
Discount = float(input("Enter the discount price:"))

final_price = price * (price * Discount / 100)
print("final_price :", final_price)



# 6. Check whether a character exists in a user-entered word.
word = input("Enter a word: ")
character = input("Enter a character :")
print(character in word)

#7. Predict the output of 10 + 5 * 2 ** 2.
"""Step-by-step:
1. ** (Exponentiation) first:
   2 ** 2 = 4
2. * (Multiplication) next:
   5 * 4 = 20
3. + (Addition) last:
   10 + 20 = 30"""
   
   
#8. Use assignment operators to update a variable step by step.
number = 10

number += 5
print(number)

number -= 3
print(number)

number *= 2
print(number)

number /= 4
print(number)

number //= 2
print(number)

number **= 2
print(number)