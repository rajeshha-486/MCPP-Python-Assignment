
# Multiplication Table Using Nested Loops

print("===== MULTIPLICATION TABLE (1-10) =====\n")

# Print column headings
print("    ", end="")

for number in range(1, 11):
    print(f"{number:4}", end="")

print()
print("-" * 44)

# Outer loop controls the rows
for i in range(1, 11):

    print(f"{i:2} |", end="")

    # Inner loop controls the columns
    for j in range(1, 11):
        print(f"{i * j:4}", end="")

    print()
