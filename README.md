# 전윤기 202430126



### 2026.12.8(화) 강의 내용


## 검색 : 정렬된 상태에서 빠르게 원하는 것을 찾을 수 있음

## 검색 알고리즘의 종류 : 순차 검색, 이진 검색, 트리 검색

# 순차 검색 : 검색할 집합이 정렬되어 있지 않을 때, 처음부터 차례대로 찾아보는것(비효율), 집합의데이터가정렬되어있지 않다면 이 검색 외에 특별한 방법없음

# 이진 검색 : 데이터가 정렬되어 있다면 이진 사용 가능, 순차 검색에 비해 월등히 효율적(몇 천만 데이터 이상도 빠르게 검색 가능)

# 트리 검색 : 데이터 검색에는 상당히 효율적 단, 삽입 삭제 등은 부담

# 이진검색의 원리 : 50%(중간을 지정 후) 덜어냄

# 버블정렬 개념 : 처음부터 시작해 앞뒤를 비교해 큰것을 뒤로 보내는것

# 퀵 정렬 : 기준을 하나 뽑은 후 기준보다 작은 그룹과 큰 그룹으로 나누어 다시 각 그루으로 정렬하는 방법(일반적으로 중간 데이터를 기준으로 선정)

```python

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
################################################################

def bubble_sort(arr):
    n = len(arr)
    for end in range(n-1, 0, -1):
        for cur in range(0, end):
            if arr[cur] > arr[cur + 1]:
                arr[cur], arr[cur + 1] = arr[cur + 1], arr[cur]
    return arr

data = [5, 3, 8, 1, 4]
sorted_data = bubble_sort(data)
print("Sorted array", sorted_data)

############################################################

def quick_sort(arr):
    n = len(arr)
    if n <= 1:
        return arr
    pivot = arr[n // 2]
    left, right= [], []
    for num in arr:
        if num < pivot:
            left.append(num)
        elif num > pivot:
            right.append(num)
    return quick_sort(left) + [pivot] + quick_sort(right)

data = [145, 105, 177, 50, 168, 74]

data1 = quick_sort(data)
print("원 데이터: ", data)
print("정렬 후: ", data1)

#################################################################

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

####################################################################

```




### 2026.12.3(목) 강의 내용

## 정렬 : 학교 출석부 또는 종류에 따라 가지런히 놓여 잇는 칼들 처럼 순서대로 데이터가 나열되어있는것

## 정렬 알고리즘의 종류 : 선택 정렬, 삽입 정렬, 버블 정렬, 퀵 정렬 (오름차순 정렬이든 내림차순 정렬이든 형태만 다를 뿐 같은 방식)

# 선택정렬 : 여러 데이터 중에서 가장 작은 값을 뽑는 작동을 반복하여 값을 정렬
    최솟값을 찾는 방법 : 배열의 첫 번째 값을 가장 작은 값으로 지정

# 삽입정렬 : 기존데이터 중에서 자신의 위치를 찾아 데이터를 삽입하는 정렬
    삽입 위치 찾는법 : 빈 배열일때는 첫 번째 자리에 삽입, 배열에 삽입할 값보다 큰 값이 있을 경우 처음부터 비교해가면서 큰값만나면 그 앞에 삽입, 큰 값이 없을 경우 맨 뒤에 삽입

# 버블정렬 : 첫 번째 값부터 시작해서 바로 앞뒤 데이터를 비교해 큰 것은 뒤로 보내는 방법을 사용하는 정렬
#            정렬을 위해 비교하는 모양이 거품(bubble) 처럼 생긴 것에서 이름이 유래함

# 퀵 정렬 : 기준을 하나 뽑은 후 기준보다 작은 그룹과 큰 그룹을 나누어 다시 각 그룹으로 정렬하는 방법

        
``` python
#선택정렬
def find_min(arr):
    min_idx = 0
    for i in range(1, len(arr)):
        if arr[min_idx] > arr[i]:
            min_idx = i
    return min_idx

test_arr = [5, 3, 8, 1, 4]
min_index = find_min(test_arr)

print("The index of the minimum value is:", test_arr[min_index])

########################################################################

def find_min(arr):
    min_idx = 0
    for i in range(1, len(arr)):
        if arr[min_idx] > arr[i]:
            min_idx = i
    return min_idx

test_arr = [5, 3, 8, 1, 4]
after_arr = []



for i in range(len(test_arr)):
    foo_index = find_min(test_arr)
    after_arr.append(test_arr[foo_index])
    test_arr.pop(foo_index)
foo_index = find_min(test_arr)



print("Sorted array", after_arr)

#########################################################

# 삽입 정렬
def insertion_sort(arr, data):
    find_index = -1
    for i in range(0, len(arr)):
        if arr[i] > data:
            find_index = i
            break
    if find_index == -1:
        return len(arr)
    else:
        return find_index


before_arr = [101, 202, 10, 604, 90]
after_arr = []
print("Before sorting:", before_arr)
for i in range(len(before_arr)):
    index = insertion_sort(after_arr, before_arr[i])
    after_arr.insert(index, before_arr[i])
print("After sorting:", after_arr)

######################################################

# 효율적인 삽입 정렬
def efficient_insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        for j in range(i, 0, -1):
            if arr[i] < arr[j - 1]:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
        return arr

test_arr = [101, 202, 10, 74, 155]
sorted_arr = efficient_insertion_sort(test_arr)
print("adfs", sorted_arr)

```







### 2026.11.26(목) 강의 내용

## 재귀 호출

# 재귀 알고리즘 : 양쪽의 거울에 비친 자신이나 마트료시카 인형처럼 동일한 작동을 무한적으로 반복하는 알고리즘
# 재귀호출 : 자신을 다시 호출

```python
# 무한반복
def open_box():
    print("The box is now open.")
    open_box()


open_box()


# 횟수 제한
def open_box():
    global count
    print("The box is now open.")
    count -= 1
    if count == 0:
        print("The box is now close")
        return
    open_box()


count = 10
open_box()
################################################

def open_box(num):
    global count
    count = num
    count -= 1
    if count == 0:
        # print("The box is now close")
        return
    open_box(count)
    print("The box is now open., count:", count)


open_box(10)

###########################################

def sum_number(n, m):
    if n > m:
        max = n
        min = m
    else:
        max = m
        min = n
    foo = min + max
    bar = foo * max
    woo = bar/2
    print(woo)

sum_number(100, 1)

###############################

def count_down(n):
    if n <= 0:
        print("Countdown finished!")
        return
    print(n)
    count_down(n - 1)

count_down(5)
###########################################
def print_start(num):
    if num > 0:
        print_start(num - 1)
        print("*" * num)
        


print_start(5)
#########################################
def gugu(dan):
    if dan > 9:
        return
    for i in range(1, 10):
        print(f"{dan} * {i} = {dan * i}")

for i in range(2, 10):
    gugu(i)
############################################
def gugu(dan, num = 1):

    print("%d X %d = %d" % (dan, num, dan * num))
    if num < 9:
        gugu(dan, num + 1)


for i in range(2, 10):
    gugu(i)

####################################
def pow(base, exponent):
    if exponent == 0:
        return 1
    else:
        print("base:", base, "exponent:", exponent)
        return base * pow(base, exponent - 1)

print(pow(2, 4))

#####################################
def arr_sum(arr, n):
    if n <= 0:
        return 0
    else:
        return arr[n - 1] + arr_sum(arr, n - 1)

foo = [1, 2, 3, 4, 5]
arr_sum(foo, len(foo))
###################################

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(8))

#####################################

```



### 2026.11.19(목) 강의 내용

## 그래프구조

# 그래프 : 여러 노드가 서로 연결된 자료구조
# 그래프의 종류: 무방향 그래프

무방향 그래프 : 간선에 방향성이 없는 그래프

방향 그래프 : 화살표로 간선 방향을 표기하고, 그래프의 정점 집합이 무방향 그래프와 같음

가중치 그래프 : 간선마다 가중치가 다르게 부여된 그래프, 무방향 그래프와 방향 그래프에 가중치(값)을 부여한 경우

깊이 우선 탐색 : 그래프의 모든 정점(노드)를 한 번씩 방문하는 것을 그래프 '순회' 라고함
순회 방식에는 깊이 우선 탐색, 너비 우선 탐색이 대표적 

깊이 우선 탐색 : 시작 노드(맨 위)에서 가장 밑 노드까지 내려간 뒤 다시 위로 올라옴

그래프의 인접 행렬 표현 : 그래프를 코드로 표현할 때 인접 행렬을 사용
정방향그래프 4방향일때 4x4로 표현



무방향
  A B C D  1은 서로 간선으로 이어져있음(첫 번째 줄을 보면 A는 B, C, D와 간선으로 이어져있음)
A 0 1 1 1
B 1 0 1 0
C 1 1 0 1
D 1 0 1 0 


방향
  A B C D  1은 출발점에서 도착한 칸(첫 번째 줄을 보면 A에서 출발해서 B, C에 도착함)
A 0 1 1 0
B 0 0 0 0
C 0 0 0 0
D 1 0 1 0 


```python
class graph():
    def __init__(self, size):
        self.SIZE = size
        self.graph = [[0 for _ in range(size)] for _ in range(size)]

G1, G3 = None, None

G1 = graph(4)

G1.graph[0][1] = 1
G1.graph[0][2] = 1
G1.graph[0][3] = 1

G1.graph[1][0] = 1
G1.graph[1][2] = 1

G1.graph[2][0] = 1
G1.graph[2][1] = 1
G1.graph[2][2] = 1

G1.graph[3][0] = 1
G1.graph[3][2] = 1

print("G1 무방향 그래프")
for row in range(G1.SIZE):
    for col in range(G1.SIZE):
        print(G1.graph[row][col], end=" ")
    print()

```

신장 트리(Spanning Tree) : 최소 간선으로 그래프의 모든 정점(노드)이 연결되는 그래프(가중치 최소)












## 2026/09/10 강의 내용

# html의 h1 ~ h6 크기
# h1 크기
## h2 크기
### h3 크기
###### h6 크기

*이탤릭체*

**볼드체**

***볼드 + 이탤릭체***

~~취소선~~

---

***

1. 사과
2. 배
3. 감

1. 사과
1. 배
1. 감

* 사과
    - 깎은 사과
    * 맛있는 사과
    * 3번째
- 배
* 감

## 코드 블럭
```python
print("안녕하세요, 파이썬!")
```

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
    }
}
```

문자 중에 `ctrl`키가 나오면....

## 링크

[구글 바로가기](https://google.com "alt 옵션")

[내부 링크](#전윤기-202430126)

## 이미지 삽입 
![나무 사진?](image.png "tree image")






