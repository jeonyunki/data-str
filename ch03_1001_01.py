kakao = []
kakao_len = len(kakao)
print(kakao_len)

#데이터 추가
kakao.append("다현0")
kakao.append("다현1")
kakao.append("다현2")
print(kakao)

#데이터 길이
kakao_len = len(kakao)
print(kakao_len)

print(kakao[0])
print(kakao[kakao_len - 1]) #kakao_len 보다 1작은 데이터 출력 즉 인덱스 2번 출력

#배열 끝에 다현3 추가
#kakao.append("다현3")

#배열 끝에 None 추가
kakao.append(None)
print(kakao)

#인덱스 3번(None)에 다현3 삽입
#kakao[3] = "다현3"

#kakao 인덱스 길이(3) 에 1 뺀 값의 인덱스 자리(2)에 다현3 삽입
kakao_len = len(kakao)
kakao[kakao_len - 1] = "다현3"
print(kakao)



