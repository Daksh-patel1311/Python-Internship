def is_palindrome(word):
    cleaned_word = ''.join(c.lower() for c in word if c.isalnum())
    reversed_word = cleaned_word[::-1]
    return cleaned_word == reversed_word

input_word = input("Enter a word to check if it is a palindrome: ")
if is_palindrome(input_word):
    print(f"'{input_word}' is a palindrome.")
else:
    print(f"'{input_word}' is not a palindrome.")