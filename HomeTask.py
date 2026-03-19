
import random  # Imports the 'random' module to work with random number generation

def bubble_sort(nums):  # Defines a function that sorts a list 'nums' in ascending order using bubble sort
    n = len(nums)  # Stores the length of the list to avoid recomputing it inside loops
    for j in range(n - 1):  # Outer loop: number of passes; after each pass, the largest element is placed at the end
        swapped = False  # Flag to track if any swap occurred in this pass (for early exit if already sorted)
        for i in range((n - 1) - j):  # Inner loop: compares adjacent pairs up to the unsorted boundary
            if nums[i] > nums[i + 1]:  # If current element is greater than the next, they are out of order
                nums[i], nums[i + 1] = nums[i + 1], nums[i]  # Swap the adjacent elements
                swapped = True  # Mark that a swap happened to avoid early exit
        if swapped == False:  # If no swaps occurred during the entire pass, the list is already sorted
            break  # Exit early to save time

def calculate_even_avg(nums):  # Defines a function to compute the average of even numbers in 'nums'
    count = 0  # Initializes the counter for how many even numbers were found
    total_sum = 0  # Initializes the running sum of even numbers
    for num in nums:  # Iterates through each number in the list
        if num % 2 == 0:  # Checks if the number is even (remainder 0 when divided by 2)
            total_sum += num  # Adds the even number to the running sum
            count += 1  # Increments the count of even numbers
    if count == 0:  # Checks for division-by-zero scenario (no even numbers found)
        raise ValueError("No even numbers to average.")  # Raises an explicit error with a clear message
    return total_sum / count  # Returns the average of even numbers (sum divided by count)

def calculate_odd_avg(nums):  # Defines a function to compute the average of odd numbers in 'nums'
    count = 0  # Initializes the counter for how many odd numbers were found
    total_sum = 0  # Initializes the running sum of odd numbers
    for num in nums:  # Iterates through each number in the list
        if num % 2 != 0:  # Checks if the number is odd (remainder 1 when divided by 2)
            total_sum += num  # Adds the odd number to the running sum
            count += 1  # Increments the count of odd numbers
    if count == 0:  # Checks for division-by-zero scenario (no odd numbers found)
        raise ValueError("No odd numbers to average.")  # Raises an explicit error with a clear message
    return total_sum / count  # Returns the average of odd numbers (sum divided by count)

nums = random.sample(range(0, 1001), 100)  # Generates 100 unique random integers from 0 to 1000 inclusive

n = len(nums)  # Stores the length of the generated list (not strictly needed later, but harmless)

bubble_sort(nums)  # Sorts the list in ascending order using bubble sort

# Tries to compute and print the average of evens; handles the case when there are none
try:
    print(calculate_even_avg(nums))  # Attempts to print the average of even numbers
except ValueError as e:  # Catches the explicit ValueError raised when no evens are present
    print(f"Even average error: {e}")  # Prints a friendly error message without crashing

# Tries to compute and print the average of odds; handles the case when there are none
try:
    print(calculate_odd_avg(nums))  # Attempts to print the average of odd numbers
except ValueError as e:  # Catches the explicit ValueError raised when no odds are present
    print(f"Odd average error: {e}")  # Prints a friendly error message without crashing
