#Program 1: Reverse a string

word = input("Enter a word:")
print("Reverse:", word[::-1])


#Program 2: Count characters

text = input("Enter a text:")
print("Number of characters:", len(text))



#Program 3: Convert to uppercase and lowercase


text = input("Enter a text:")

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())



#Program 4: Count vowels


text = input("Enter a text:")
count = 0
for ch in text:
    if ch.lower() in "aeiou":
        count +=1
        
print("Vowels:", count)




#Program 5: Check palindrome

# palindrome reads the same forward and backward.


word = input("Enter a word:")
print("Palindrome:", word.lower() == word[::-1].lower())