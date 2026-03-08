def binary_search(arr, target):
    """
    Iterative binary search implementation.
    
    Args:
        arr: A sorted list of comparable elements
        target: The element to search for
        
    Returns:
        The index of the target if found, otherwise -1
    """
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        mid_value = arr[mid]
        
        if mid_value == target:
            return mid
        elif mid_value < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


def binary_search_recursive(arr, target, left=None, right=None):
    """
    Recursive binary search implementation.
    
    Args:
        arr: A sorted list of comparable elements
        target: The element to search for
        left: Left boundary (default: 0)
        right: Right boundary (default: len(arr) - 1)
        
    Returns:
        The index of the target if found, otherwise -1
    """
    if left is None:
        left = 0
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    mid_value = arr[mid]
    
    if mid_value == target:
        return mid
    elif mid_value < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


def binary_search_leftmost(arr, target):
    """
    Find the leftmost (first) occurrence of target in a sorted array.
    
    Args:
        arr: A sorted list of comparable elements
        target: The element to search for
        
    Returns:
        The index of the first occurrence of target, or -1 if not found
    """
    left = 0
    right = len(arr) - 1
    result = -1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            result = mid
            right = mid - 1  # Continue searching on the left
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result


def binary_search_rightmost(arr, target):
    """
    Find the rightmost (last) occurrence of target in a sorted array.
    
    Args:
        arr: A sorted list of comparable elements
        target: The element to search for
        
    Returns:
        The index of the last occurrence of target, or -1 if not found
    """
    left = 0
    right = len(arr) - 1
    result = -1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            result = mid
            left = mid + 1  # Continue searching on the right
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result


if __name__ == "__main__":
    # Example usage
    sorted_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    
    print("Array:", sorted_array)
    print("\n--- Basic Binary Search ---")
    print(f"Search for 7: {binary_search(sorted_array, 7)}")  # Output: 3
    print(f"Search for 1: {binary_search(sorted_array, 1)}")  # Output: 0
    print(f"Search for 19: {binary_search(sorted_array, 19)}")  # Output: 9
    print(f"Search for 10: {binary_search(sorted_array, 10)}")  # Output: -1
    
    print("\n--- Recursive Binary Search ---")
    print(f"Search for 7: {binary_search_recursive(sorted_array, 7)}")  # Output: 3
    print(f"Search for 10: {binary_search_recursive(sorted_array, 10)}")  # Output: -1
    
    print("\n--- Search with Duplicates ---")
    array_with_duplicates = [1, 2, 2, 2, 3, 4, 5, 5, 5, 6]
    print(f"Array: {array_with_duplicates}")
    print(f"Leftmost occurrence of 2: {binary_search_leftmost(array_with_duplicates, 2)}")  # Output: 1
    print(f"Rightmost occurrence of 2: {binary_search_rightmost(array_with_duplicates, 2)}")  # Output: 3
    print(f"Leftmost occurrence of 5: {binary_search_leftmost(array_with_duplicates, 5)}")  # Output: 6
    print(f"Rightmost occurrence of 5: {binary_search_rightmost(array_with_duplicates, 5)}")  # Output: 8
