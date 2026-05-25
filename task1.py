def find_min_max(array):
    if len(array) == 0:
        raise ValueError("Масив не може бути порожнім")

    def divide_and_conquer(left, right):
        if left == right:
            return array[left], array[left]
        
        if right == left + 1:
            if array[left] < array[right]:
                return array[left], array[right]
            else:
                return array[right], array[left]

        middle = (left + right) // 2

        left_min, left_max = divide_and_conquer(left, middle)

        right_min, right_max = divide_and_conquer(middle + 1, right)

        total_min = min(left_min, right_min)
        total_max = max(left_max, right_max)

        return total_min, total_max

    return divide_and_conquer(0, len(array) - 1)


exampleArray = [4, 3, 1, -9, 2, 7, 0] 

print(find_min_max(exampleArray))