# List Operations and Sorting
def bubble_sort(arr):
    """Implement bubble sort algorithm"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def find_duplicates(arr):
    """Find duplicate elements in list"""
    seen = set()
    duplicates = set()
    for num in arr:
        if num in seen:
            duplicates.add(num)
        seen.add(num)
    return list(duplicates)

if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original list: {numbers}")
    sorted_list = bubble_sort(numbers.copy())
    print(f"Sorted list: {sorted_list}")
    
    test_list = [1, 2, 2, 3, 4, 4, 5, 5, 5]
    print(f"List with duplicates: {test_list}")
    print(f"Duplicates found: {find_duplicates(test_list)}")
