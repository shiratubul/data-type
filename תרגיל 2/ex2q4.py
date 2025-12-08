from random_tuples import create_random_tuples

def partition_lomuto(a, key):
    pivot_value = key(a[-1])  
    i = -1 
    
    for j in range(len(a) - 1):
        if key(a[j]) <= pivot_value:
            i += 1
            a[i], a[j] = a[j], a[i] 

    a[i + 1], a[-1] = a[-1], a[i + 1]
    return i + 1



def partition_hoare(a, key):
    pivot_value = key(a[0])
    i = -1
    j = len(a) 
    
    while True:
        i += 1
        while key(a[i]) < pivot_value:
            i += 1
        j -= 1
        while key(a[j]) > pivot_value:
            j -= 1
        if i >= j:
            return j  
        a[i], a[j] = a[j], a[i]


#מימוש
lists = [create_random_tuples(3,1,[int]),create_random_tuples(4,1,[int]), create_random_tuples(5,1,[int])]
lists_copy=lists.copy()

for i in range(3):
    print("list",i,": ",lists[i])
    indexPivotL=partition_lomuto(lists[i],key=lambda x: x[0])
    indexPivotH=partition_hoare(lists_copy[i],key=lambda x: x[0])
    print("list",i," after partition lomuto:",lists[i], "index pivot:",indexPivotL)
    print("list",i," after partition hoare:",lists_copy[i], "index pivot:",indexPivotH)