def linear_search(arr, target):
    position = -1
    size = len(arr)
    for i in range(size):
         if arr[i] == target:
             position = i
             break
    print()
    return position

data = [10, 20, 30, 40, 50]
target_value = 0

target_value = input("Enter the target value to search: ")
position = linear_search(data, target_value)
if position == -1:
    print(target_value, "not found in the array.")
else:
    print(target_value, "found at index", position)

######################################################

start = 0
end = 100 - 1
center = (start + end) // 2
print("Start:", start, "End", end, "Center", center)

########################################################

def binary_search(arr, target):
    pos = -1
    start = 0
    end = len(arr) -1
    while start <= end:
        mid = (start + end) // 2
        if target == arr[mid]:
            return mid
        elif target > arr[mid]:
            start = mid + 1
        else:
            end = mid - 1
    return pos

# line 11 data
target1 = 0
target1 = int(input("Enter the target value to serach: "))
position = binary_search(data, target1)
if position == -1:
    print(target1, "not found in the array.")
else:
    print(target1, "found at index.", position)



