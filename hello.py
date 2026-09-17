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



