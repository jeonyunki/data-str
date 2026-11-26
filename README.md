# 전윤기 202430126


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






