class WordFrequencyAnalyzer:
    def __init__(self, filename):
        self.filename = filename

    def analyze(self):
        try:
            with open(self.filename, "r") as file:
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
            print("Error: File not found")

        except Exception as e:
            print("Error:", e)


# Function Call
analyzer = WordFrequencyAnalyzer("data.txt")
analyzer.analyze()