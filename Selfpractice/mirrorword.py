# Input string from user
s = input("Enter a word: ")
# Step 1: Reverse the string
reversed_s = s[::-1]
# Step 2: Create empty string to store result
mirror_word = ""
# Step 3: Toggle the case of each character
for ch in reversed_s:
    # If character is lowercase, convert to uppercase
    if ch.islower():
        mirror_word += ch.upper()
    # Otherwise convert uppercase to lowercase
    else:
        mirror_word += ch.lower()
# Step 4: Print the final mirror word
print("Mirror word:", mirror_word)

