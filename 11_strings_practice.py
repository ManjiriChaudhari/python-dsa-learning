# ==========================================
# STRINGS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Reverse a string.
text = "Python"

reversed_text = text[::-1]

print(reversed_text)


# Q2. Check whether a string is a palindrome.
text = "madam"

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")


# Q3. Count vowels and consonants.
text = "programming"
vowels = 0
consonants = 0

for char in text.lower():
    if char.isalpha():
        if char in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)


# Q4. Count words in a sentence.
sentence = "Python is a powerful programming language"

words = sentence.split()

print("Word count:", len(words))


# Q5. Count the frequency of each character.
text = "programming"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print(frequency)


# Q6. Remove all spaces from a string.
text = "Python Programming Language"

result = text.replace(" ", "")

print(result)


# Q7. Find the first non-repeating character.
text = "swiss"

for char in text:
    if text.count(char) == 1:
        print("First non-repeating character:", char)
        break


# Q8. Find the most frequent character.
text = "programming"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

most_frequent = max(frequency, key=frequency.get)

print("Most frequent:", most_frequent)


# Q9. Check whether two strings are anagrams.
str1 = "listen"
str2 = "silent"

if sorted(str1) == sorted(str2):
    print("Anagrams")
else:
    print("Not anagrams")


# Q10. Convert the first letter of each word to uppercase.
text = "python programming language"

result = text.title()

print(result)


# Q11. Find the longest word in a sentence.
sentence = "Python is a powerful programming language"

words = sentence.split()

longest = max(words, key=len)

print("Longest word:", longest)


# Q12. Replace vowels with *.
text = "programming"

result = ""

for char in text:
    if char.lower() in "aeiou":
        result += "*"
    else:
        result += char

print(result)


# Q13. Check whether a string contains only digits.
text = "123456"

print(text.isdigit())


# Q14. Reverse each word in a sentence.
sentence = "Python is amazing"

result = " ".join(word[::-1] for word in sentence.split())

print(result)


# Q15. Remove duplicate characters while preserving order.
text = "programming"

result = "".join(dict.fromkeys(text))

print(result)
