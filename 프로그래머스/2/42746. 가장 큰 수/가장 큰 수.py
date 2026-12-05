def solution(numbers):
    nums = [str(n) for n in numbers] # 숫자를 문자열로 바꾸기
    
    nums.sort(key=lambda x: x * 3, reverse=True) # 이어 붙였을 때 큰 순서로 정렬
    answer = ''.join(nums)
    if answer[0] == '0':
        return '0'
    return answer