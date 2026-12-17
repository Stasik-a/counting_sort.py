def counting_sort(arr):
    if not arr:
        return []

    max_value = max(arr)
    count = [0] * (max_value + 1)

    for number in arr:
        count[number] += 1

    result = []

    for number in range(len(count)):
        result.extend([number] * count[number])

    return result


numbers = [4, 2, 2, 8, 3, 3, 1]

print("Початковий масив:", numbers)
print("Відсортований масив:", counting_sort(numbers))
