from random_tuples import create_random_tuples

def insertion_sort(a,key=lambda x:x):
 # array[0] is already "sorted" so we start with array[1]
   next_item_index=1
   while next_item_index < len(a):
      item_to_insert = a[next_item_index]
      i = next_item_index-1
      while i >= 0 and key(a[i]) > key(item_to_insert):
         a[i+1] = a[i]
         i -= 1
 # assign to array[i+1] because we decrement i
 # inside the loop
      a[i+1] = item_to_insert 
      next_item_index += 1

def print_list(lst):
    for item in lst:
        print(item)

def main():
    lst1 = create_random_tuples(4, 3, [int, float, str])
    lst2 = create_random_tuples(4, 3, [int, float, str])
    lst3 = create_random_tuples(4, 3, [int, float, str])

    print("Sorting by item 0:")
    print_list(lst1)
    print("----------------------")
    insertion_sort(lst1, key=lambda x: x[0])
    print_list(lst1)

    print("Sorting by item 1:")
    print_list(lst2)
    print("----------------------")
    insertion_sort(lst2, key=lambda x: x[1])
    print_list(lst2)

    print("Sorting by item 2:")
    print_list(lst3)
    print("----------------------")
    insertion_sort(lst3, key=lambda x: x[2])
    print_list(lst3)


if __name__ == "__main__":
    main()