from ex2q2 import is_sorted, merge 

def merge_sorted_lists(lists, key):
    # בדיקה שכל הרשימות ממוינות
    for lst in lists:
        if not is_sorted(lst, key):
            return None

    result = []
    for lst in lists:
        result = merge(result, lst, key)

    return result