def partition_lomuto(array: list, first: int, last: int, key=lambda x:x) -> int:
    # Lomuto partition scheme (places pivot at its final position)
    pivot = key(array[last])
    i = first
    for j in range(first, last):
        if key(array[j]) <= pivot:
            array[i], array[j] = array[j], array[i]
            i += 1
    array[i], array[last] = array[last], array[i]
    return i

def quick_kth(arr, left, right, k, key = lambda x: x):
    if left == right:      # If the list contains only one element,
        return key(arr[left])   
    pivotIndex  = partition_lomuto(arr, left, right,key)
    if k == pivotIndex:
        return key(arr[k])
    if k < pivotIndex:
        return quick_kth(arr, left, pivotIndex-1, k,key)
    return quick_kth(arr, pivotIndex + 1, right, k, key) 

