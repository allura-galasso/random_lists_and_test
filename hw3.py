import random
import time

def generate_lists(size): 

    """Generates two lists of random numbers of the same size."""

    list1 = random.sample(range(size*2), size) 
    list2 = random.sample(range(size*2), size) 

    return list1, list2 

def find_common(list1, list2): #costs:

    """Returns the number of common elements between two lists."""

    count = 0 #O(1)

    for i in list1: #O(n) where n is the length of list1
        if i in list2: #O(m) where m is the length of list2
            count += 1 #O(1)

    return count #O(1)

""" For previous function- Big O costs: O(nm) """

def find_common_efficient(list1, list2): #costs:

    """Returns the number of common elements between two lists."""

    set1 = set(list1) # O(2)
    set2 = set(list2) # O(2)

    return len(set1.intersection(set2)) # O(1 + min(n,m)), where n is the length of list1 and m is the length of list2

""" Fore previous function- Big O costs: O(min(n,m)) """

def measure_time():

    """Measures the time it takes to run find_common and find_common_efficient for different list sizes."""

    print('List Size \t find_common Time(s) \t find_common_efficient Time(s)')
    print('----------\t---------------------\t------------------------------')

    sizes = [10, 100, 1000, 10000]

    for size in sizes:

        list1, list2 = generate_lists(size)

        start = time.time()
        find_common(list1, list2)
        time1 = time.time()

        start = time.time()
        find_common_efficient(list1, list2)
        time2 = time.time()
        
        print(size, '\t\t', time1, '\t\t', time2)
