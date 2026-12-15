# Q.2 (a) Print a name 'n' times using for and while loops
name = input("Enter your name: ")
n = int(input("Enter how many times to print: "))

print("\n--- Using for loop ---")
for i in range(n):
    print(i + 1, name)

print("\n--- Using while loop ---")
count = 0
while count < n:
    print(count + 1, name)
    count += 1
