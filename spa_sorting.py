import random
import time

# ------------------ INSERTION SORT ------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# ------------------ MERGE SORT ------------------
def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# ------------------ QUICK SORT ------------------
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


# ------------------ TIME MEASURE ------------------
def measure_time(sort_func, arr):
    arr_copy = arr.copy()

    start = time.time()

    if sort_func == quick_sort:
        sort_func(arr_copy, 0, len(arr_copy) - 1)
    else:
        sort_func(arr_copy)

    end = time.time()

    return round((end - start) * 1000, 3)  # in ms


# ------------------ DATASET ------------------
def generate_data(size):
    random_data = [random.randint(1, 100000) for _ in range(size)]
    sorted_data = sorted(random_data)
    reverse_data = sorted_data[::-1]

    return random_data, sorted_data, reverse_data


# ------------------ MAIN ------------------
sizes = [1000, 5000, 10000]

print("\nSorting Performance Results (ms)\n")
print("Size\tType\tInsertion\tMerge\tQuick")

for size in sizes:
    random_data, sorted_data, reverse_data = generate_data(size)

    for data, name in [
        (random_data, "Random"),
        (sorted_data, "Sorted"),
        (reverse_data, "Reverse"),
    ]:

        t1 = measure_time(insertion_sort, data)
        t2 = measure_time(merge_sort, data)
        t3 = measure_time(quick_sort, data)

        print(f"{size}\t{name}\t{t1}\t\t{t2}\t{t3}")