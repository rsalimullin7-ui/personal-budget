def heapify(arr, n, i, key_func):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and key_func(arr[left]) > key_func(arr[largest]):
        largest = left
    if right < n and key_func(arr[right]) > key_func(arr[largest]):
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest, key_func)
def heap_sort(arr, key_func):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i, key_func)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0, key_func)

