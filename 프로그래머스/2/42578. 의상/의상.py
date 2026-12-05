def solution(clothes):
    # 종류별 의상 개수 세기
    count = {}
    for name, kind in clothes:
        count[kind] = count.get(kind, 0) + 1

    # 종류마다 (개수 + 1)을 곱하기. +1은 그 종류를 안 입는 경우
    answer = 1
    for c in count.values():
        answer *= (c + 1)

    # 아무것도 안 입는 경우 1가지 빼기
    return answer - 1