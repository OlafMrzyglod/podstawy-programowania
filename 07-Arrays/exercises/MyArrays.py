def second_largest(array):
    largest = None
    second = None
    for value in array:
        if largest is None or value > largest:
            second = largest
            largest = value
        elif value != largest and (second is None or value > second):
            second = value
    if second is None:
        raise ValueError("At least two distinct values are required")
    return second


def min_max(array):
    if not array:
        raise ValueError("Array must not be empty")
    smallest = array[0]
    largest = array[0]
    for value in array:
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value
    return [smallest, largest]


def value_range(array):
    extremes = min_max(array)
    return extremes[1] - extremes[0]


def median(array):
    if not array:
        raise ValueError("Array must not be empty")
    ordered = []
    count = 0
    for value in array:
        ordered.append(value)
        count += 1
    i = 0
    while i < count:
        j = 0
        while j < count - i - 1:
            if ordered[j] > ordered[j + 1]:
                ordered[j], ordered[j + 1] = ordered[j + 1], ordered[j]
            j += 1
        i += 1
    middle = count // 2
    if count % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def array_to_string(array):
    result = ""
    separator = ""
    for value in array:
        result += f"{separator}{value}"
        separator = "-"
    return result
