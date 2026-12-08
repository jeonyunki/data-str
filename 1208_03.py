# 중복 값 고려

def quick_sort(arr):
    n = len(arr)
    if n <= 1:
        return arr
    pivot = arr[n // 2]
    left, middle, right= [], [], []
    for num in arr:
        if num < pivot:
            left.append(num)
        elif num > pivot:
            right.append(num)
        else:
            middle.append(num)
    return quick_sort(left) + middle + quick_sort(right)

data = [145, 105, 177, 50, 168, 105, 55, 67, 105, 74]

data1 = quick_sort(data)
print("원 데이터: ", data)
print("정렬 후: ", data1)
