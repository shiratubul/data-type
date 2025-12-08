def find_min(a, key=lambda x: x):
    if not a:
        raise ValueError("List is empty")

    min_item = a[0]
    max_item = a[0]

    for item in a[1:]:
        if key(item) < key(min_item):
            min_item = item
        if key(item) > key(max_item):
            max_item = item

    return min_item, max_item
