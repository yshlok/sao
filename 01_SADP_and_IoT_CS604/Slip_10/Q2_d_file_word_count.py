# Q.2 (d) Read a file line by line and print the word count of each line
filename = "sample.txt"

with open(filename, "r") as file:
    for line_no, line in enumerate(file, start=1):
        words = line.strip().split()
        print(f"Line {line_no} ({len(words)} words): {line.strip()}")
