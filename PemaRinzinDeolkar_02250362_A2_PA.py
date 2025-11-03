# Part A - Searching Algorithms Implementation
# Linear Search and Binary Search (to find student IDs and scores

def linear_search(arr, target):
    # Linear search scans list sequentially to find target
    comparisons = 0
    for i, val in enumerate(arr):
        comparisons += 1
        if val == target:
            return i + 1, comparisons  # Return 1-based index and comparisons
    return -1, comparisons  # Not found

def binary_search(arr, target):
    # Binary search divides sorted list to find target
    comparisons = 0
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid + 1, comparisons
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, comparisons

def prompt_yes_no(prompt_text):
    # Prompt user repeatedly until 'y' or 'n' entered
    while True:
        reply = input(prompt_text).strip().lower()
        if reply in ('y', 'n'):
            return reply
        else:
            print("Invalid input. Please enter 'y' or 'n'.")

def main():
    student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009, 1007, 1012,
                   1011, 1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020, 1021]
    sorted_scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85,
                     88, 90, 92, 95, 98, 99, 100, 102, 105, 110]

    while True:
        # Display search menu
        print("\nSearching Algorithms Menu")
        print("Select a search operation 1-3")
        print("1. Linear Search - Find Student ID")
        print("2. Binary Search - Find Score")
        print("3. Exit program")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            # Linear search for student ID
            print("\nSearching in the list:", student_ids)
            try:
                target_id = int(input("Enter Student ID to search: ").strip())
            except ValueError:
                print("Invalid input. Please enter an integer Student ID.")
                continue
            pos, comps = linear_search(student_ids, target_id)
            if pos != -1:
                print(f"Result: Student ID {target_id} found at position {pos} Comparisons made: {comps}")
            else:
                print(f"Result: Student ID {target_id} not found Comparisons made: {comps}")

        elif choice == '2':
            # Binary search for score
            print("\nSorted scores:", sorted_scores)
            try:
                target_score = int(input("Enter score to search: ").strip())
            except ValueError:
                print("Invalid input. Please enter an integer score.")
                continue
            pos, comps = binary_search(sorted_scores, target_score)
            if pos != -1:
                print(f"Result: Score {target_score} found at position {pos} Comparisons made: {comps}")
            else:
                print(f"Result: Score {target_score} not found Comparisons made: {comps}")

        elif choice == '3':
            # Exit program
            print("Thank you for using the search program!")
            break
        else:
            # Invalid choice handling
            print("Invalid choice. Please select 1, 2, or 3.")
            continue

        # Ask if user wants to conduct another search safely
        again = prompt_yes_no("Would you like to perform another search? y/n: ")
        if again != 'y':
            print("Thank you for using our search program!")
            break

if __name__ == "__main__":
    main()
