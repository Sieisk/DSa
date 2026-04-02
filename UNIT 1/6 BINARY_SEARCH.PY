# Experiment 6: Recursive Binary Search

def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


arr = [1, 3, 5, 7, 9, 11]
key = 7

result = binary_search(arr, key, 0, len(arr)-1)

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")