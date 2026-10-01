print("Hello World!")


kakao = ["가나", "다라", "마바", "사아", "자차"]
print(kakao)
print(kakao[0])
print(kakao[4])
kakao.append(None)
print(kakao)
kakao.append("카타")
print(kakao)
kakao[5] = "카타"
print(kakao)




#데이터 삽입
# index    0       1       2      3       4
katok = ["가나", "다라", "마바", "사아", "자차"]
print(katok)
katok.append(None)
print(katok)
katok[5] = katok[4]
katok[4] = None
print(katok)
katok[4] = katok[3]
katok[3] = None
print(katok)
katok[3] = "삽입"
print(katok)




#데이터 삭제
ktalk = ["가나", "다라", "마바", "사아", "자차"]
print(ktalk)
#step 1
ktalk[2] = None
print(ktalk)
#step 2
ktalk[2] = ktalk[3]
ktalk[3] = None
print(ktalk)
#step 3
ktalk[3] = ktalk[4]
ktalk[4] = None
print(ktalk)






