#Node클래스 정의
class Node():     
    def __init__(self):
        self.data = None
        self. link = None


# 첫 번째 노드 생성 -링크는 필요없음 
node1 = Node()
node1.data = "다현0"

# 두 번재 노드 생성 -첫 번째 노드와 연결
node2 = Node()
node2.data = "다현1"
node1.link = node2

node3 = Node()
node3.data = "다현2"
node2.link = node3

node4 = Node()
node4.data = "다현3"
node3.link = node4

node5 = Node()
node5.data = "다현4"
node4.link = node5

# print(node1.data, end=" ") #node1 데이터 출력
# print(node1.link.data, end=" ") #node1 다음 출력
# print(node1.link.link.data, end=" ") #node1 다음다음 출력
# print(node1.link.link.link.data, end=" ") #node1 다음다음다음 출력
# print(node1.link.link.link.link.data, end=" ") #node1 다음다음다음다음 출력
#위의 코드를 while 문으로 바꾸면 아래와 같음

#데이터 삽입
newNode = Node()
newNode.data = "솔라"
newNode.link = node2.link
node2.link = newNode

#데이터 삭제
node4.link = node5.link
del(node5)

current = node1
print(current.data, end=" ")
while current.link != None:
    current = current.link
    print(current.data, end=" ")

