def palindrome(text):
    text = text.lower().replace(" ", "")

    if text == text[::-1]:
        return True
    return False

word = input("Enter a word: ")

if palindrome(word):
    print("Palindrome")
else:
    print("Not Palindrome")