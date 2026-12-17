# Question 2: Using Tuples

borrower = ("John Doe", "B1023", "2025-10-15")

print("Original borrower details:", borrower)

# Attempt to modify a tuple element
try:
    borrower[0] = "Jane Doe"
except TypeError as error:
    print("Modification error:", error)

# Display the number of elements
print("Number of data fields:", len(borrower))

# Display each element
print("Borrower Details:")
for detail in borrower:
    print(detail)
