'''a company stores server blocks in a file 
write a python code :
1. read log.txt
count:
total lines
error messages
warning messages
info messages
display analysis report'''

class LogAnalyzer:
    def __init__(self):
        self.filename = "log.txt"

    def analyze(self):
        try:
            with open(self.filename, "r") as file:
                lines = file.readlines()

            total_lines = len(lines)
            error_count = 0
            warning_count = 0
            info_count = 0

            for line in lines:
                if "ERROR" in line.upper():
                    error_count += 1
                elif "WARNING" in line.upper():
                    warning_count += 1
                elif "INFO" in line.upper():
                    info_count += 1

            print("\nAnalysis Report")
            print("Total Lines:", total_lines)
            print("Error Messages:", error_count)
            print("Warning Messages:", warning_count)
            print("Info Messages:", info_count)

        except FileNotFoundError:
            print("log.txt file not found")

        except Exception as e:
            print("Error:", e)


analyzer = LogAnalyzer()
analyzer.analyze()



