# Sanjuck_YourID_A2_PA.py

def linear_search(ids, target):
    for i in range(len(ids)):
        if ids[i] == target:
            return i + 1
    return -1

def binary_search(scores, target):
    low = 0
    high = len(scores) - 1
    while low <= high:
        mid = (low + high) // 2
        if scores[mid] == target:
            return mid + 1
        elif scores[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009, 1007, 1012,
               1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020, 1021, 1022]
scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85, 88, 90, 92, 95, 98, 99, 100, 102, 105, 110]

while True:
    print("\n1. Linear Search - Student ID")
    print("2. Binary Search - Score")
    print("3. Exit")
    choice = input("Choose (1-3): ")

    if choice == '1':
        print("Student IDs:", student_ids)
        target = int(input("Enter ID to search: "))
        pos = linear_search(student_ids, target)
        if pos != -1:
            print(f"Student ID {target} found at position {pos}")
        else:
            print("Student ID not found")

    elif choice == '2':
        print("Scores:", scores)
        target = int(input("Enter score to search: "))
        pos = binary_search(scores, target)
        if pos != -1:
            print(f"Score {target} found at position {pos}")
        else:
            print("Score not found")

    elif choice == '3':
        print("bye bye!")
        break

    else:
        print("Invalid choice. Try again la.")