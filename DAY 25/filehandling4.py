'''
Task:
Word Frequency Analyzer

1. Read contents from data.txt
2. Count the frequency of each word
3. Display the most repeated word
4. Handle exceptions
'''

try:
    with open("data.txt", "r") as file:
        content = file.read().lower()

    words = content.split()

    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    print("Word Frequencies:")
    for word, count in freq.items():
        print(word, ":", count)

    max_word = max(freq, key=freq.get)
    print("\nMost Repeated Word:", max_word)
    print("Frequency:", freq[max_word])

except FileNotFoundError:
    print("data.txt file not found")

except Exception as e:
    print("Error:", e)