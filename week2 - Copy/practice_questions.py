# 1. List CRUD Operations

numbers = [10, 20, 30]

# Create
numbers.append(40)
print("After Create:", numbers)

# Read
print("Read:", numbers)

# Update
numbers[1] = 25
print("After Update:", numbers)

# Delete
numbers.remove(30)
print("After Delete:", numbers)


# 2. Dictionary Word Frequency Counter

text = input("\nEnter a sentence: ")

words = text.lower().split()

frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word Frequency:", frequency)


# 3. Nested Loop Pattern

rows = 5

print("\nPattern:")

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()


# 4. Largest and Smallest Number

numbers = [45, 12, 78, 23, 9, 56]

print("\nNumbers:", numbers)
print("Largest:", max(numbers))
print("Smallest:", min(numbers))


# 5. Sort Using sort() and lambda

students = [
    ("Vani", 85),
    ("Anu", 92),
    ("Ravi", 78),
    ("Kiran", 88)
]

students.sort(key=lambda student: student[1])

print("\nStudents sorted by marks:")
print(students)