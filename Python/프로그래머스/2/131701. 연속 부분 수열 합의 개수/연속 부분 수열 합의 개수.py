def solution(elements):
    n = len(elements)
    arr = elements * 2
    result = set()

    for i in range(n):
        total = 0

        for j in range(i, i + n):
            total += arr[j]
            result.add(total)

    return len(result)