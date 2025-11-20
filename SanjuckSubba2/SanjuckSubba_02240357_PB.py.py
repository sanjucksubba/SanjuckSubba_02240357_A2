# Sanjuck_YourID_A2_PB.py

def bubble_sort(names):
    n = len(names)
    for i in range(n):
        for j in range(n - i - 1):
            if names[j] > names[j + 1]:
                names[j], names[j + 1] = names[j + 1], names[j]
    return names

def insertion_sort(scores):
    for i in range(1, len(scores)):
        key = scores[i]
        j = i - 1
        while j >= 0 and scores[j] > key:
            scores[j + 1] = scores[j]
            j -= 1
        scores[j + 1] = key
    return scores

def quick_sort(arr, count=0):
    if len(arr) <= 1:
        return arr, count
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    count += 1
    sorted_left, count = quick_sort(left, count)
    sorted_right, count = quick_sort(right, count)
    return sorted_left + [pivot] + sorted_right, count

while True:
    print("\n=== Sorting Algorithms Menu ===")
    print("1. Bubble Sort - Names")
    print("2. Insertion Sort - Scores")
    print("3. Quick Sort - Prices")
    print("4. Exit")
    choice = input("Choose (1-4): ")

    if choice == '1':
        names = ["Kado", "Bobchu", "Zamu", "Nado", "Lemo", "Sonam", "Pema", "Choki", "Dawa", "Tashi",
                 "Karma", "Jigme", "Ugyen", "Sangay", "Yeshi"]
        print("Original:", names)
        sorted_names = bubble_sort(names.copy())
        print("Sorted:", sorted_names)

    elif choice == '2':
        scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59, 76, 85, 48, 93, 71, 89, 57, 80, 69, 62]
        print("Original:", scores)
        sorted_scores = insertion_sort(scores.copy())
        print("Sorted:", sorted_scores)
        print("\nTop 5 Scores:")
        for i, score in enumerate(sorted_scores[-1:-6:-1], 1):
            print(f"{i}. {score}")

    elif choice == '3':
        prices = [450, 230, 678, 125, 890, 320, 560, 710, 390, 275, 610, 480, 300, 845, 150]
        print("Original:", prices)
        sorted_prices, calls = quick_sort(prices.copy())
        print("Sorted:", sorted_prices)
        print("Recursive calls:", calls)

    elif choice == '4':
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")