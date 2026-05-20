def f(array, index=0, current_min=None, current_max=None):
    if index == 0:
        current_min = array[0]
        current_max = array[0]

    if index == len(array):
        return current_min, current_max

    if array[index] < current_min:
        current_min = array[index]

    if array[index] > current_max:
        current_max = array[index]

    return f(array, index + 1, current_min, current_max)

exampleArray = [8, 4, 3, 13, 1, 9, 2, -9, 0, 7, -6]

print(f(exampleArray))