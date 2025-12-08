def is_sorted(a, key=lambda x: x):
    for i in range(len(a) - 1):
        if key(a[i]) > key(a[i+1]):
            return False
    return True

def merge(a, b, key):
    if not is_sorted(a, key) or not is_sorted(b, key):
        return None
    
    i, j = 0, 0
    result = []

    # כל עוד יש איברים בשתי הרשימות
    while i < len(a) and j < len(b):
        if key(a[i]) <= key(b[j]):
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

     # העתקת השארית של a (ללא extend)
    while i < len(a):
        result.append(a[i])
        i += 1

    # העתקת השארית של b (ללא extend)
    while j < len(b):
        result.append(b[j])
        j += 1

    return result