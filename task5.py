# task5_loops.py
print("--- Numbers 1 to 20 ---")
for i in range(1, 21):
    print(i, end=" ")
print("\n")

print("--- Multiplication Table ---")
num = int(input("Enter a number for multiplication table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

print("\n--- Even Numbers 1 to 50 ---")
count = 2
while count <= 50:
    print(count, end=" ")
    count += 2
print()