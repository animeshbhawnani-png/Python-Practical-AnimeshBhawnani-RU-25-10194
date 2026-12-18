# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 1 | Question: 1.2 - Text Forensics and Password Policy Auditor

from string import punctuation

text = input("Enter a paragraph: ")
password = input("Enter a practice password: ")

items = text.split()
words = []
palindromes = []
for item in items:
    word = item.strip(punctuation)
    if word:
        words.append(word)
        if len(word) > 1 and word.lower() == word[::-1].lower():
            palindromes.append(word)

endings = (".", "!", "?")
sentences = sum(item.endswith(endings) for item in items)
if words and not items[-1].endswith(endings):
    sentences += 1

print("Words:", len(words))
print("Sentences:", sentences)
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(c in punctuation for c in text))
print("Spaces:", text.count(" "))
print("Palindromes:", ", ".join(palindromes) or "None")
print("Reversed words:", " ".join(w[::-1] for w in words))

masked = " ".join("***@***" if "@" in item else item for item in items)
for digit in "0123456789":
    masked = masked.replace(digit, "*")
print("Masked preview:", masked)

# Each True adds one point.
long_enough = len(password) >= 10
upper = any(c.isupper() for c in password)
lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_symbol = any(c in punctuation for c in password)
no_spaces = not any(c.isspace() for c in password)
score = sum([long_enough, upper and lower, has_digit, has_symbol, no_spaces])
print(f"Strength: {score}/5")
