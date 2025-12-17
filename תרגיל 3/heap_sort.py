def parent(i):
    if i <= 0:
        return None
    return (i - 1) // 2


def left(i):
    return 2 * i + 1


def right(i):
    return 2 * i + 2


def is_max_heap(arr, i=0, key=lambda x: x):
    n = len(arr)

    for j in range(i + 1, n):
        p = parent(j)

        if p >= i:
            if key(arr[p]) < key(arr[j]):
                return False

    return True


def max_heapify(arr, i, heap_size, key=lambda x: x):
    largest = i
    left = left(i)
    right = right(i)

    if left < heap_size and key(arr[left]) > key(arr[largest]):
        largest = left

    if right < heap_size and key(arr[right]) > key(arr[largest]):
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, largest, heap_size, key)


def build_max_heap(arr, key=lambda x: x):
    heap_size = len(arr)

    for i in range(parent(heap_size-1), -1, -1):
        max_heapify(arr, i, heap_size, key)


def heap_sort(arr, key=lambda x: x):
    n = len(arr)
    
    build_max_heap(arr, key)
    
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  
        max_heapify(arr, 0, i, key)