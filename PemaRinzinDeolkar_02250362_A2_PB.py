# Part B - Sorting Algorithms Implementation
# This program implements Bubble Sort, Insertion Sort, and Quick Sort via a menu

def bubble_sort(names):
    # Sorts names alphabetically using Bubble Sort
    n = len(names)
    for i in range(n):
        for j in range(0, n - i - 1):
            # Swap if the current name is greater than the next
            if names[j] > names[j + 1]:
                names[j], names[j + 1] = names[j + 1], names[j]

def insertion_sort(scores):
    # Sorts scores in ascending order using Insertion Sort
    for i in range(1, len(scores)):
        key = scores[i]
        j = i - 1
        # Move elements greater than key to one position ahead
        while j >= 0 and scores[j] > key:
            scores[j + 1] = scores[j]
            j -= 1
        scores[j + 1] = key

def quick_sort(arr, low, high, count_dict):
    # Sorts values in arr using Quick Sort and counts recursive calls
    if low < high:
        count_dict['calls'] += 1
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1, count_dict)
        quick_sort(arr, pi + 1, high, count_dict)

def partition(arr, low, high):
    # Helper function for Quick Sort to partition the array
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def prompt_yes_no(prompt_text):
    # Repeatedly ask the user for y/n until valid input is received
    while True:
        reply = input(prompt_text).strip().lower()
        if reply == 'y' or reply == 'n':
            return reply
        else:
            print("Invalid input. Please enter y or n.")

def main():
    # List of 15 student names for Bubble Sort
    student_names = ["Kado", "Nado", "Zangmo", "Karma", "Lemo", "Karchung",
                     "Pema", "Tashi", "Dolkar", "Kinley", "Ritesh", "Yoezer",
                     "Lhachen", "Lhazin", "Sangay"]

    # List of 20 test scores for Insertion Sort
    test_scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59,
                   76, 85, 48, 93, 71, 89, 57, 80, 69, 62]

    # List of 15 book prices for Quick Sort
    book_prices = [450, 230, 678, 125, 890, 340, 560, 310,
                   710, 620, 470, 380, 410, 540, 290]

    while True:
        # Display the menu
        print("\nSorting Algorithms Menu")
        print("Select a sorting operation 1-4")
        print("1. Bubble Sort - Sort Student Names")
        print("2. Insertion Sort - Sort Test Scores")
        print("3. Quick Sort - Sort Book Prices")
        print("4. Exit program")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            # Bubble Sort selected
            print("\nOriginal student names:")
            print(", ".join(student_names))
            names_copy = student_names[:]
            print("Performing Bubble Sort...")
            bubble_sort(names_copy)
            print("Sorted student names:")
            print(", ".join(names_copy))

        elif choice == '2':
            # Insertion Sort selected
            print("\nOriginal test scores:")
            print(", ".join(str(s) for s in test_scores))
            scores_copy = test_scores[:]
            print("Performing Insertion Sort...")
            insertion_sort(scores_copy)
            print("Sorted test scores:")
            print(", ".join(str(s) for s in scores_copy))
            print("Top 5 Scores:")
            for i, score in enumerate(sorted(scores_copy, reverse=True)[:5], start=1):
                print(f"{i}. {score}")

        elif choice == '3':
            # Quick Sort selected
            print("\nOriginal book prices:")
            print(", ".join(str(p) for p in book_prices))
            prices_copy = book_prices[:]
            print("Performing Quick Sort...")
            count_dict = {'calls': 0}
            quick_sort(prices_copy, 0, len(prices_copy) - 1, count_dict)
            print("Sorted book prices:")
            print(", ".join(str(p) for p in prices_copy))
            print("Recursive calls:", count_dict['calls'])

        elif choice == '4':
            # Exit program
            print("Thank you for using the sorting program!")
            break
        else:
            # Handle invalid menu choice
            print("Invalid choice. Please select 1, 2, 3, or 4.")
            continue

        # Prompt for another sort using improved yes/no validation
        again = prompt_yes_no("Would you like to perform another sort? y/n: ")
        if again != 'y':
            print("Thank you for using our sorting program!")
            break

if __name__ == "__main__":
    main()
